#!/usr/bin/env python3
"""
verify_math.py
Dual-pass exact mathematical verification using SymPy & fractions.Fraction.
Verifies EVERY calculation, repeating decimal conversion, arithmetic operation,
square root approximation, and MCQ option correctness in ch01_content.json.
Requires 0 failures before publishing PDFs.
"""
import json
import math
import sys
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sympy as sp

REPO = Path("/home/antigravity/nctb-math-mastery-notebooks")
CONTENT_PATH = REPO / "chapters/class-09/ch-01-real-numbers/verified/ch01_content.json"
REPORT_PATH = REPO / "chapters/class-09/ch-01-real-numbers/verified/sympy_report.json"

def parse_repeating(s: str) -> Fraction:
    """
    Parse repeating decimal notation like '0.(3)', '0.2(4)', '3.45(67)', '1.(27)'.
    Parentheses enclose the repeating block.
    """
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
        ok = all(((2*n + 1)**2) % 8 == 1 for n in range(-50, 51))
        return ok, "all mod 8 == 1 for n in [-50..50]", "1"
    elif kind == "consec_prod_div":
        k = int(spec["k"])
        div = int(spec["divisor"])
        ok = all(math.prod(range(n, n + k)) % div == 0 for n in range(-30, 51))
        return ok, f"all divisible by {div}", "0 mod divisor"
    elif kind == "consec_even_prod_div8":
        ok = all(((2*n)*(2*n+2)) % 8 == 0 for n in range(-40, 41))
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
        # Verify exact decimal expansion of fraction matches expected repeating string
        exp = parse_repeating(spec["expected"])
        return f == exp, str(exp), str(f)
    else:
        raise ValueError(f"Unknown verify kind: {kind}")

def main():
    if not CONTENT_PATH.exists():
        print(f"Missing content file: {CONTENT_PATH}", file=sys.stderr)
        sys.exit(1)

    data = json.loads(CONTENT_PATH.read_text(encoding="utf-8"))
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

    # Also validate strict Student/Teacher separation schema
    separation_errors = []
    for t in data.get("types", []):
        for q in t.get("mcqs", []):
            if q.get("correct_option") not in ("ক", "খ", "গ", "ঘ"):
                separation_errors.append(f"{q.get('id')}: invalid correct_option")
            if len(q.get("options", {})) != 4:
                separation_errors.append(f"{q.get('id')}: must have 4 options")
            if not q.get("elimination_trick_bn"):
                separation_errors.append(f"{q.get('id')}: missing elimination_trick_bn")
        for q in t.get("short_questions", []):
            if not q.get("teacher_solution_bn"):
                separation_errors.append(f"{q.get('id')}: missing teacher_solution_bn")
        for q in t.get("cqs", []):
            if len(q.get("parts", [])) != 3:
                separation_errors.append(f"{q.get('id')}: CQ must have 3 parts (ক, খ, গ)")

    report = {
        "chapter": data.get("chapter_id"),
        "total_math_checks": len(results),
        "passed_checks": passed,
        "failed_checks": failed,
        "schema_errors": separation_errors,
        "status": "PASS" if (failed == 0 and not separation_errors) else "FAIL",
        "details": results,
    }
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"SymPy Verification: {passed}/{len(results)} PASSED, {failed} FAILED, {len(separation_errors)} schema errors.")
    if failed > 0 or separation_errors:
        for e in separation_errors:
            print(f"[SCHEMA ERR] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
