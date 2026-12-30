#!/usr/bin/env python3
"""
verify_math.py
Generalized dual-pass exact mathematical & schema verification using SymPy & fractions.Fraction.
Enforces:
  - 0 failed math checks
  - 0 Bengali digits (0-9 only)
  - 0 hints in mixed_challenge
  - Factual [source] tag on every MCQ, Short Q, and CQ
  - Valid 4 options (ক, খ, গ, ঘ), correct_option, teacher_solution_bn, elimination_trick_bn

Usage:
  python3 scripts/verify_math.py --chapter-dir chapters/class-06/ch-01-natural-numbers-fractions
"""
import argparse
import json
import math
import sys
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sympy as sp

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
BN_DIGITS = set("০১২৩৪৫৬৭৮৯")

def parse_repeating(s: str) -> Fraction:
    neg = s.startswith("-")
    if neg:
        s = s[1:]
    if "(" not in s:
        val = Fraction(Decimal(s))
        return -val if neg else val
    int_part, frac_part = s.split(".")
    non_rep, rest = frac_part.split("(")
    rep = rest.rstrip(")")
    full_num = int(int_part + non_rep + rep)
    sub_num = int(int_part + non_rep)
    denom = (10 ** (len(non_rep) + len(rep))) - (10 ** len(non_rep))
    val = Fraction(full_num - sub_num, denom)
    return -val if neg else val

def check_spec(spec: dict) -> tuple[bool, str, str]:
    kind = spec["kind"]
    if kind == "repeating_to_fraction":
        got = parse_repeating(spec["input"])
        exp = Fraction(spec["expected_num"], spec["expected_den"])
        return got == exp, str(got), str(exp)
    elif kind == "repeating_op":
        vals = [parse_repeating(x) for x in spec["operands"]]
        op = spec["op"]
        if op == "+":
            got = sum(vals, Fraction(0))
        elif op == "-":
            got = vals[0] - vals[1]
        elif op == "*":
            got = Fraction(1)
            for v in vals:
                got *= v
        elif op == "/":
            got = vals[0] / vals[1]
        else:
            raise ValueError(f"Unknown op: {op}")
        exp = Fraction(spec["expected_num"], spec["expected_den"])
        return got == exp, str(got), str(exp)
    elif kind == "fraction_op":
        vals = [Fraction(x) for x in spec["operands"]]
        op = spec["op"]
        if op == "+":
            got = sum(vals, Fraction(0))
        elif op == "-":
            got = vals[0] - vals[1]
        elif op == "*":
            got = Fraction(1)
            for v in vals:
                got *= v
        elif op == "/":
            got = vals[0] / vals[1]
        else:
            raise ValueError(f"Unknown fraction_op: {op}")
        exp = Fraction(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "gcd_lcm":
        nums = [int(x) for x in spec["numbers"]]
        if spec["mode"] == "gcd":
            got = math.gcd(*nums)
        elif spec["mode"] == "lcm":
            got = math.lcm(*nums)
        else:
            raise ValueError(f"Unknown gcd_lcm mode: {spec['mode']}")
        exp = int(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "is_perfect_square":
        n = int(spec["number"])
        r = math.isqrt(n) if n >= 0 else -1
        got = (n >= 0 and r * r == n)
        exp = bool(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "perfect_square_factor":
        n = int(spec["number"])
        # Smallest positive integer to multiply OR divide to make n a perfect square
        factors = sp.factorint(n)
        got = 1
        for p, e in factors.items():
            if e % 2 == 1:
                got *= p
        exp = int(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "series_sum":
        n_sym = sp.Symbol("n")
        term = sp.sympify(spec["term_expr"])
        start = int(spec.get("start", 1))
        end = int(spec["end"])
        got = int(sum(term.subs(n_sym, k) for k in range(start, end + 1)))
        exp = int(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "magic_constant":
        order = int(spec["order"])
        got = order * (order * order + 1) // 2
        exp = int(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "sqrt_round":
        expr = sp.sympify(spec["expr"])
        places = int(spec["places"])
        val_dec = Decimal(str(sp.N(expr, 30)))
        q = Decimal("10") ** (-places)
        got = str(val_dec.quantize(q, rounding=ROUND_HALF_UP))
        exp = spec["expected"]
        return got == exp, got, exp
    elif kind == "is_irrational":
        expr = sp.sympify(spec["expr"])
        got = bool(expr.is_irrational)
        if got is None:
            got = not sp.simplify(expr).is_rational
        exp = bool(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "is_terminating_fraction":
        f = Fraction(spec["num"], spec["den"])
        d = f.denominator
        for p in (2, 5):
            while d % p == 0:
                d //= p
        got = (d == 1)
        exp = bool(spec["expected"])
        return got == exp, str(got), str(exp)
    elif kind == "between_check":
        low = sp.sympify(spec["low"])
        high = sp.sympify(spec["high"])
        cand = sp.sympify(spec["candidate"])
        in_range = bool(sp.simplify(cand > low) and sp.simplify(cand < high))
        want_rat = spec.get("rational")
        if want_rat is None:
            ok = in_range
        elif want_rat:
            ok = in_range and bool(cand.is_rational)
        else:
            ok = in_range and (not bool(cand.is_rational))
        return ok, f"in_range={in_range}, rational={cand.is_rational}", f"expected_rational={want_rat}"
    elif kind == "sympy_eval":
        got = sp.simplify(sp.sympify(spec["expr"]) - sp.sympify(spec["expected"]))
        return got == 0, str(sp.simplify(sp.sympify(spec["expr"]))), str(spec["expected"])
    elif kind == "odd_sq_mod8":
        ok = all(((2 * n + 1) ** 2) % 8 == 1 for n in range(-50, 51))
        return ok, "all mod 8 == 1 for n in [-50..50]", "1"
    elif kind == "consec_prod_div":
        k = int(spec["k"])
        div = int(spec["divisor"])
        ok = all(math.prod(range(n, n + k)) % div == 0 for n in range(-30, 51))
        return ok, f"all divisible by {div}", "0 mod divisor"
    elif kind == "consec_even_prod_div8":
        ok = all(((2 * n) * (2 * n + 2)) % 8 == 0 for n in range(-40, 41))
        return ok, "all divisible by 8", "0 mod 8"
    elif kind == "repeating_compare":
        a = parse_repeating(spec["a"])
        b = parse_repeating(spec["b"])
        rel = spec["relation"]
        if rel == "==":
            ok = a == b
        elif rel == "<":
            ok = a < b
        elif rel == ">":
            ok = a > b
        else:
            raise ValueError(rel)
        return ok, f"{a} vs {b}", rel
    elif kind == "repeating_decimal_digits":
        f = Fraction(spec["num"], spec["den"])
        exp = parse_repeating(spec["expected"])
        return f == exp, str(exp), str(f)
    elif kind == "ratio_simplify":
        vals = [Fraction(str(x)) for x in spec["values"]]
        # Clear denominators
        den_lcm = math.lcm(*(v.denominator for v in vals))
        ints = [int(v * den_lcm) for v in vals]
        g = math.gcd(*ints)
        got = [x // g for x in ints]
        exp = [int(x) for x in spec["expected"]]
        return got == exp, str(got), str(exp)
    elif kind == "interest_calc":
        P = Fraction(str(spec["P"]))
        r = Fraction(str(spec["r"]))
        n = int(spec["n"])
        mode = spec["mode"]
        if mode == "simple_I":
            got_f = P * r * n
        elif mode == "simple_A":
            got_f = P * (1 + r * n)
        elif mode == "compound_C":
            got_f = P * ((1 + r) ** n)
        elif mode == "compound_CI":
            got_f = P * ((1 + r) ** n - 1)
        elif mode == "ci_minus_si":
            got_f = P * ((1 + r) ** n - 1) - (P * r * n)
        else:
            raise ValueError(f"Unknown interest_calc mode: {mode}")
        if "places" in spec:
            q = Decimal("10") ** (-int(spec["places"]))
            got_s = str((Decimal(got_f.numerator) / Decimal(got_f.denominator)).quantize(q, rounding=ROUND_HALF_UP))
            exp_s = str(spec["expected"])
            return got_s == exp_s, got_s, exp_s
        exp_f = Fraction(str(spec["expected"]))
        return got_f == exp_f, str(got_f), str(exp_f)
    elif kind == "set_op":
        A = set(spec.get("A", []))
        B = set(spec.get("B", []))
        U = set(spec.get("U", []))
        op = spec["op"]
        if op == "union":
            got = sorted(A | B)
        elif op == "intersection":
            got = sorted(A & B)
        elif op == "diff":
            got = sorted(A - B)
        elif op == "complement":
            got = sorted(U - A)
        elif op == "power_count":
            got = 2 ** len(A)
        elif op == "proper_subset_count":
            got = 2 ** len(A) - 1
        elif op == "cartesian_count":
            got = len(A) * len(B)
        else:
            raise ValueError(f"Unknown set_op: {op}")
        exp = spec["expected"]
        if isinstance(exp, list):
            exp = sorted(exp)
        return got == exp, str(got), str(exp)
    elif kind == "relation_check":
        A = list(spec.get("A", []))
        B = list(spec.get("B", []))
        rule = spec["rule"]
        pairs = []
        for x in A:
            for y in B:
                if eval(rule, {"__builtins__": {}}, {"x": x, "y": y, "abs": abs}):
                    pairs.append([x, y])
        exp_pairs = spec.get("expected_pairs")
        exp_dom = spec.get("expected_domain")
        exp_rng = spec.get("expected_range")
        dom = sorted({p[0] for p in pairs})
        rng = sorted({p[1] for p in pairs})
        ok = True
        if exp_pairs is not None:
            ok = ok and (sorted(pairs) == sorted(exp_pairs))
        if exp_dom is not None:
            ok = ok and (dom == sorted(exp_dom))
        if exp_rng is not None:
            ok = ok and (rng == sorted(exp_rng))
        return ok, f"pairs={pairs}, dom={dom}, rng={rng}", f"pairs={exp_pairs}, dom={exp_dom}, rng={exp_rng}"
    else:
        raise ValueError(f"Unknown verify kind: {kind}")

def main():
    import re
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--chapter-dir",
        default="chapters/class-09/ch-01-real-numbers",
        help="Relative or absolute path to chapter directory",
    )
    args = parser.parse_args()

    ch_dir = Path(args.chapter_dir)
    if not ch_dir.is_absolute():
        ch_dir = REPO / ch_dir

    m_ch = re.search(r"ch-(\d{2})", ch_dir.name)
    ch_tag = f"ch{m_ch.group(1)}" if m_ch else "ch01"
    content_path = ch_dir / f"verified/{ch_tag}_content.json"
    if not content_path.exists():
        content_path = ch_dir / "verified/ch01_content.json"
    report_path = ch_dir / "verified/sympy_report.json"

    if not content_path.exists():
        print(f"Missing content file: {content_path}", file=sys.stderr)
        sys.exit(1)

    raw_text = content_path.read_text(encoding="utf-8")
    data = json.loads(raw_text)
    results = []
    passed = 0
    failed = 0

    for item in data.get("verification_suite", []):
        vid = item["id"]
        desc = item.get("desc", "")
        ok, got, exp = check_spec(item)
        if ok:
            passed += 1
        else:
            failed += 1
            print(f"[FAIL] {vid}: {desc} | got={got} expected={exp}")
        results.append({"id": vid, "desc": desc, "kind": item["kind"], "passed": ok, "got": got, "expected": exp})

    schema_errors = []

    # Rule 1: Zero Bengali digits anywhere in content JSON
    bn_found = sorted({ch for ch in raw_text if ch in BN_DIGITS})
    if bn_found:
        schema_errors.append(f"Bengali digits found in content: {''.join(bn_found)}")

    # Rule 2: Type items validation + factual source tags
    for t in data.get("types", []):
        for q in t.get("mcqs", []):
            if q.get("correct_option") not in ("ক", "খ", "গ", "ঘ"):
                schema_errors.append(f"{q.get('id')}: invalid correct_option")
            if len(q.get("options", {})) != 4:
                schema_errors.append(f"{q.get('id')}: must have 4 options")
            if not q.get("elimination_trick_bn"):
                schema_errors.append(f"{q.get('id')}: missing elimination_trick_bn")
            if "[" not in q.get("stem_bn", ""):
                schema_errors.append(f"{q.get('id')}: missing [source] tag")
        for q in t.get("short_questions", []):
            if not q.get("teacher_solution_bn"):
                schema_errors.append(f"{q.get('id')}: missing teacher_solution_bn")
            if "[" not in q.get("question_bn", ""):
                schema_errors.append(f"{q.get('id')}: missing [source] tag")
        for q in t.get("cqs", []):
            if len(q.get("parts", [])) != 3:
                schema_errors.append(f"{q.get('id')}: CQ must have 3 parts (ক, খ, গ)")
            if "[" not in q.get("stem_bn", ""):
                schema_errors.append(f"{q.get('id')}: missing [source] tag")

        # Topic-jump QR enforcement: no playlists, require ?t= on long One-Shot videos
        qr_url = t.get("tutor_qr_url", "")
        if "youtube.com/playlist?list=" in qr_url:
            schema_errors.append(f"{t.get('type_id')}: playlist URL forbidden in tutor_qr_url ({qr_url})")
        long_vids = (
            "ufCizoFpCZs", "92AoXvTET6w", "QgxwYO7YNXQ", "I8Z9252rN38", "YpX87BmgtC0", "xwWF2OIV7CI", "4OlgX3-iMrQ",
            "DRLzm6KLASs", "nfwZ7derrr4", "gNmbEF_Lsdw", "p37CKNpljYY", "TH7mbFWQznY", "xwXIqnmDOoE",
            "kci75cIyOow", "m1hKLqTiNuE", "6JiBrMNZXkY", "Z8zTS9ZvEk8",
        )
        if any(vid in qr_url for vid in long_vids) and ("?t=" not in qr_url and "&t=" not in qr_url):
            schema_errors.append(f"{t.get('type_id')}: long One-Shot tutor_qr_url missing ?t= timestamp ({qr_url})")

    # Rule 3: Mixed challenge NO hints + [source] tags
    mixed = data.get("mixed_challenge", {})
    for q in mixed.get("mcqs", []):
        if "hint_bn" in q and q["hint_bn"]:
            schema_errors.append(f"mixed {q.get('id')}: hint_bn forbidden in mixed_challenge")
        if "[" not in q.get("stem_bn", ""):
            schema_errors.append(f"mixed {q.get('id')}: missing [source] tag")
    for q in mixed.get("cqs", []):
        if "hint_bn" in q and q["hint_bn"]:
            schema_errors.append(f"mixed {q.get('id')}: hint_bn forbidden in mixed_challenge")
        if "[" not in q.get("stem_bn", ""):
            schema_errors.append(f"mixed {q.get('id')}: missing [source] tag")

    report = {
        "chapter": data.get("chapter_id"),
        "total_math_checks": len(results),
        "passed_checks": passed,
        "failed_checks": failed,
        "schema_errors": schema_errors,
        "status": "PASS" if (failed == 0 and not schema_errors) else "FAIL",
        "details": results,
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{data.get('chapter_id')}] SymPy: {passed}/{len(results)} PASSED, {failed} FAILED, {len(schema_errors)} schema errors.")
    if failed > 0 or schema_errors:
        for e in schema_errors:
            print(f"[SCHEMA ERR] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
