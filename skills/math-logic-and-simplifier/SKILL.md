---
name: math-logic-and-simplifier
description: Verify mathematical correctness with Python SymPy and fractions.Fraction, audit logical step validity and edge cases, and check for the simplest board-valid solution method.
---
# Math Logic & Simplifier

Use this skill to enforce near-zero calculation and logic error before finalizing any chapter.

## 3 Verification Pillars
1. **SymPy Exact Verification (0% math error):** Run `scripts/verify_math.py` using `sympy` and `fractions.Fraction` to verify:
   - Repeating decimal to rational fraction conversions.
   - Arithmetic operations (+, -, ×, ÷) on repeating decimals and fractions.
   - Square roots, rounding approximations, and irrationality conditions.
   - MCQ answer key uniqueness (confirm exactly 1 option matches the computed truth).
2. **Logical & Edge-Case Validity:** Inspect every proof and algebraic step for hidden traps:
   - Division by zero.
   - Taking square roots without checking sign/domain ($\sqrt{x^2} = |x|$).
   - Coprime assumption in irrationality proofs.
   - Proper decimal bar/dot (পৌনঃপুনিক) placement and carry/borrow handling.
3. **Simplest Valid Solution Check:** Confirm each Model Problem and Teacher Solution uses the fewest, clearest, board-marks-safe steps from the selected tutors' methods.
4. **Output:** Save `sympy_report.json` with `failed_checks == 0` required before publishing.