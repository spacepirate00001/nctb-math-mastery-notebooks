"""Fetch legitimately downloadable guide PDFs from Telegram channels.

Usage (from repository root):
  python3 scripts/telegram_fetch.py public --channel EDUCATIONBLOG24_OFFICIAL --query "class 6 math" --out DIR
  python3 scripts/telegram_fetch.py client login
  python3 scripts/telegram_fetch.py client fetch --channel @ABSWERCHAT --query "class 6 math" --out DIR

Rules: only downloads Drive files whose `canDownload` capability is true, or direct public
.pdf URLs. Never follows ad-redirect domains, never bypasses logins/CAPTCHAs/viewer limits.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESSION_DIR = ROOT / ".telegram"
UA = "Mozilla/5.0 (compatible; nctb-math-mastery/2.2)"
AD_DOMAINS = ("balethoughamen.com",)
DRIVE_RE = re.compile(
    r"drive\.google\.com/(?:open\?id=|file/d/|uc\?(?:export=download&(?:amp;)?)?id=)([A-Za-z0-9_-]{20,})"
)
PDF_RE = re.compile(r"https?://[^\s\"'<>]+?\.pdf(?:\?[^\s\"'<>]*)?", re.I)
MIN_BYTES = 100 * 1024


def _get(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _is_ad(url: str) -> bool:
    return any(d in url for d in AD_DOMAINS)


def extract_links(text: str) -> dict:
    """Return {'drive': [ids], 'pdf': [urls]} found in text (HTML or plain)."""
    text = html.unescape(text)
    drive = list(dict.fromkeys(DRIVE_RE.findall(text)))
    pdfs = [u for u in dict.fromkeys(PDF_RE.findall(text)) if not _is_ad(u)]
    return {"drive": drive, "pdf": pdfs}


def _gdrive(*args: str) -> str:
    p = subprocess.run(
        ["gdrive", "readonly", *args], capture_output=True, text=True,
        encoding="utf-8", errors="replace", shell=(os.name == "nt"),
    )
    return (p.stdout or "") + (p.stderr or "")


def drive_info(file_id: str) -> dict:
    cap = _gdrive("capabilities", file_id, "--filter", "canDownload,canCopy")
    info = _gdrive("info", file_id)
    dl = re.search(r"canDownload\s+(\w+)", cap)
    name = re.search(r"Name:\s*(.+)", info)
    size = re.search(r"Size:\s*(.+)", info)
    return {
        "id": file_id,
        "canDownload": (dl.group(1) == "true") if dl else None,
        "name": name.group(1).strip() if name else "",
        "size": size.group(1).strip() if size else "",
        "error": None if dl else (cap.strip() or info.strip())[:200],
    }


def verify_pdf(path: Path) -> tuple[bool, str]:
    if not path.exists():
        return False, "missing"
    size = path.stat().st_size
    with open(path, "rb") as f:
        head = f.read(5)
    if not head.startswith(b"%PDF"):
        return False, f"not a PDF (first bytes {head!r})"
    if size < MIN_BYTES:
        return False, f"too small ({size} bytes)"
    return True, f"ok {size} bytes"


def _safe_name(name: str) -> str:
    name = re.sub(r'[<>:"/\\|?*\s]+', "_", name).strip("_")
    return name or "file.pdf"


def handle_links(links: dict, out: Path, report: list) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for fid in links["drive"]:
        info = drive_info(fid)
        rec = {"kind": "drive", **info, "downloaded": None}
        if info["canDownload"] is True:
            name = _safe_name(info["name"] or f"{fid}.pdf")
            if not name.lower().endswith(".pdf"):
                name += ".pdf"
            dest = out / name
            _gdrive("download", fid, "--out", str(dest))
            ok, msg = verify_pdf(dest)
            rec["downloaded"] = str(dest) if ok else None
            rec["verify"] = msg
            if not ok and dest.exists():
                dest.unlink()
        else:
            rec["verify"] = "skipped: canDownload is not true (owner disabled / unknown)"
        report.append(rec)
        print(json.dumps(rec, ensure_ascii=False))
    for url in links["pdf"]:
        name = _safe_name(Path(urllib.parse.urlparse(url).path).name)
        dest = out / name
        rec = {"kind": "pdf", "url": url, "downloaded": None}
        try:
            dest.write_bytes(_get(url, 120))
            ok, msg = verify_pdf(dest)
            rec["verify"] = msg
            if ok:
                rec["downloaded"] = str(dest)
            else:
                dest.unlink()
        except Exception as e:  # noqa: BLE001
            rec["verify"] = f"error: {e}"
        report.append(rec)
        print(json.dumps(rec, ensure_ascii=False))


def cmd_public(a: argparse.Namespace) -> int:
    ch = a.channel.lstrip("@")
    url = f"https://t.me/s/{ch}?q={urllib.parse.quote(a.query)}"
    page = _get(url).decode("utf-8", "replace")
    msgs = re.findall(r'tgme_widget_message_text[^>]*>(.*?)</div>', page, re.S)
    print(f"[public] {url} -> {len(msgs)} message(s) with text")
    if not msgs:
        print("[public] no public messages (channel preview disabled or no match)")
    links = {"drive": [], "pdf": []}
    skipped_other = []
    for m in msgs:
        l = extract_links(m)
        links["drive"] += [x for x in l["drive"] if x not in links["drive"]]
        links["pdf"] += [x for x in l["pdf"] if x not in links["pdf"]]
        for h in re.findall(r'href="(https?://[^"]+)"', html.unescape(m)):
            if "t.me/" in h or DRIVE_RE.search(h) or h.lower().split("?")[0].endswith(".pdf"):
                continue
            if h not in skipped_other:
                skipped_other.append(h)
    report: list = []
    handle_links(links, Path(a.out), report)
    if skipped_other:
        print("[public] non-PDF/non-Drive links NOT followed (often ad-gated blog pages; open manually):")
        for h in skipped_other:
            print("   ", h, "(AD DOMAIN)" if _is_ad(h) else "")
    ok = sum(1 for r in report if r.get("downloaded"))
    print(f"[public] downloaded {ok}/{len(report)}")
    return 0


def _load_telethon():
    try:
        import telethon  # noqa: F401
        from telethon import TelegramClient
        return TelegramClient
    except ImportError:
        print("telethon is not installed. Run: uv pip install telethon", file=sys.stderr)
        sys.exit(2)


def _client():
    TelegramClient = _load_telethon()
    api_id, api_hash = os.environ.get("TELEGRAM_API_ID"), os.environ.get("TELEGRAM_API_HASH")
    if not api_id or not api_hash:
        cfg_path = SESSION_DIR / "config.json"
        if cfg_path.exists():
            try:
                cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
                api_id = api_id or cfg.get("api_id")
                api_hash = api_hash or cfg.get("api_hash")
            except (OSError, ValueError):
                pass
    if not api_id or not api_hash:
        print("Set TELEGRAM_API_ID and TELEGRAM_API_HASH, or put them in .telegram/config.json (from https://my.telegram.org).", file=sys.stderr)
        sys.exit(2)
    SESSION_DIR.mkdir(exist_ok=True)
    return TelegramClient(str(SESSION_DIR / "session"), int(api_id), api_hash)


def cmd_client_login(a: argparse.Namespace) -> int:
    client = _client()
    # interactive: asks for phone number + code (+2FA password) in the terminal
    client.start()
    me = client.loop.run_until_complete(client.get_me())
    print(f"Logged in as {me.first_name} (session saved in {SESSION_DIR})")
    client.disconnect()
    return 0


def cmd_client_fetch(a: argparse.Namespace) -> int:
    if not a.list_only and not a.out:
        print("--out is required unless --list-only is set.", file=sys.stderr)
        return 2
    if not a.query and not a.msg_ids and not a.recent:
        print("Provide one of --query, --recent, or --msg-ids.", file=sys.stderr)
        return 2
    client = _client()
    out = Path(a.out) if a.out else None
    if not a.list_only and out is not None:
        out.mkdir(parents=True, exist_ok=True)

    async def _iter_selected():
        if a.msg_ids:
            ids = [int(x.strip()) for x in a.msg_ids.split(",") if x.strip()]
            msgs = await client.get_messages(a.channel, ids=ids)
            if not isinstance(msgs, list):
                msgs = [msgs]
            for m in msgs:
                if m is not None:
                    yield m
            return
        if a.recent:
            from telethon.tl.types import InputMessagesFilterDocument
            async for m in client.iter_messages(
                a.channel, limit=a.recent, filter=InputMessagesFilterDocument
            ):
                yield m
            return
        async for m in client.iter_messages(a.channel, search=a.query, limit=a.limit):
            yield m

    async def run():
        await client.connect()
        if not await client.is_user_authorized():
            print("Not logged in. Run: python3 scripts/telegram_fetch.py client login", file=sys.stderr)
            return 2
        n = 0
        link_msgs = 0
        report: list = []
        async for msg in _iter_selected():
            caption = " ".join((msg.message or "").split())[:160]
            date_s = msg.date.isoformat() if getattr(msg, "date", None) else None
            doc = getattr(msg, "document", None)
            if doc and (getattr(doc, "mime_type", "") == "application/pdf"):
                fname = None
                for attr in doc.attributes:
                    fname = getattr(attr, "file_name", None) or fname
                if a.list_only:
                    print(json.dumps({
                        "kind": "tg_file",
                        "msg": msg.id,
                        "date": date_s,
                        "name": fname or f"msg{msg.id}.pdf",
                        "size": getattr(doc, "size", None),
                        "caption": caption,
                    }, ensure_ascii=False))
                    n += 1
                else:
                    dest = out / _safe_name(fname or f"msg{msg.id}.pdf")
                    await client.download_media(msg, file=str(dest))
                    ok, m = verify_pdf(dest)
                    print(json.dumps({"kind": "tg_file", "msg": msg.id, "path": str(dest), "verify": m}, ensure_ascii=False))
                    if not ok and dest.exists():
                        dest.unlink()
                    n += ok
            if msg.message:
                l = extract_links(msg.message)
                if l["drive"] or l["pdf"]:
                    if a.list_only:
                        print(json.dumps({
                            "kind": "links",
                            "msg": msg.id,
                            "date": date_s,
                            "caption": caption,
                            **l,
                        }, ensure_ascii=False))
                        link_msgs += 1
                    else:
                        handle_links(l, out, report)
        if a.list_only:
            print(f"[client] list-only: matched PDFs: {n}, messages with links: {link_msgs}")
        else:
            print(f"[client] files downloaded from Telegram: {n}, link results: {len(report)}")
        return 0

    try:
        rc = client.loop.run_until_complete(run())
    finally:
        client.disconnect()
    return rc or 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="python3 scripts/telegram_fetch.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    pp = sub.add_parser("public", help="scrape public t.me/s preview (no login)")
    pp.add_argument("--channel", required=True)
    pp.add_argument("--query", required=True)
    pp.add_argument("--out", required=True)
    pp.set_defaults(func=cmd_public)
    cp = sub.add_parser("client", help="Telethon user-client (own API id/hash)")
    cs = cp.add_subparsers(dest="action", required=True)
    cl = cs.add_parser("login", help="interactive login; session stored in .telegram/")
    cl.set_defaults(func=cmd_client_login)
    cf = cs.add_parser("fetch", help="search channel and download PDFs / allowed Drive links")
    cf.add_argument("--channel", required=True)
    cf.add_argument("--query", default=None, help="search query (optional if --recent or --msg-ids is set)")
    cf.add_argument("--recent", type=int, default=None, help="inspect at most N recent document messages")
    cf.add_argument("--msg-ids", default=None, help="comma-separated message IDs to inspect or download")
    cf.add_argument("--out", default=None, help="output directory (required unless --list-only)")
    cf.add_argument("--limit", type=int, default=50)
    cf.add_argument("--list-only", action="store_true",
                    help="print matching PDF names/sizes and links as JSON lines; no downloads")
    cf.set_defaults(func=cmd_client_fetch)
    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
