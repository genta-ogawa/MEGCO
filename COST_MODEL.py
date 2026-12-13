"""MEGCO cost model v0.1.0. Python 3.10+, standard library only.

All costs must use the same currency and scope. Defaults are hypothetical,
not measured results. See THEORY.md for assumptions and limitations.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass
from fractions import Fraction
from math import isfinite
from typing import Sequence


def _cost(value: float, name: str, positive: bool = False) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    if not isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError(f"Invalid cost: {name}")
    return Fraction(str(value))


def _count(value: int, name: str) -> int:
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


@dataclass(frozen=True)
class Result:
    n: int
    m: int
    independent: float
    shared: float
    cost_ratio: float
    savings_rate: float


@dataclass(frozen=True)
class CostModel:
    """Constant-coefficient model; A and B defaults are illustrative."""
    F: float = 1790
    A: float = 1000
    B: float = 400
    D: float = 2275

    def __post_init__(self) -> None:
        self._coefficients()

    def _coefficients(self):
        return tuple(_cost(getattr(self, k), k, k == "D") for k in "FABD")

    def evaluate(self, n: int, m: int) -> Result:
        n, m = _count(n, "n"), _count(m, "m")
        F, A, B, D = self._coefficients()
        independent = n * m * D
        shared = F + n * (A + m * B)
        ratio = shared / independent
        return Result(n, m, float(independent), float(shared),
                      float(ratio), float(1 - ratio))

    def fixed_m_limit(self, m: int) -> float:
        m = _count(m, "m")
        _, A, B, D = self._coefficients()
        return float((A + m * B) / (m * D))

    def joint_limit(self) -> float:
        _, _, B, D = self._coefficients()
        return float(B / D)

    def break_even(self, m: int) -> int | None:
        """First positive integer n with strictly lower shared cost.

        None means no strict savings under the constant coefficients.
        Exact rational arithmetic avoids floating-point boundary errors.
        """
        m = _count(m, "m")
        F, A, B, D = self._coefficients()
        delta = m * (D - B) - A
        return F // delta + 1 if delta > 0 else None


def heterogeneous(F: float, A: Sequence[float],
                  B: Sequence[Sequence[float]],
                  D: Sequence[Sequence[float]]) -> Result:
    """Evaluate rectangular per-deliverable, per-target cost matrices."""
    n = _count(len(A), "n")
    if len(B) != n or len(D) != n:
        raise ValueError("A, B and D must have the same row count")
    m = _count(len(B[0]), "m")
    if any(len(row) != m for row in (*B, *D)):
        raise ValueError("B and D must be rectangular with equal dimensions")
    independent = sum(_cost(v, "D") for row in D for v in row)
    if independent <= 0:
        raise ValueError("Total independent cost must be positive")
    shared = (_cost(F, "F") + sum(_cost(v, "A") for v in A)
              + sum(_cost(v, "B") for row in B for v in row))
    ratio = shared / independent
    return Result(n, m, float(independent), float(shared),
                  float(ratio), float(1 - ratio))


def self_test() -> None:
    import unittest

    class Tests(unittest.TestCase):
        def test_example(self):
            model = CostModel()
            self.assertEqual(model.evaluate(1, 2).shared, 3590)
            self.assertEqual(model.evaluate(10, 2).independent, 45500)
            self.assertEqual(model.evaluate(10, 2).shared, 19790)
            self.assertAlmostEqual(model.fixed_m_limit(2), 1800 / 4550)
            self.assertAlmostEqual(model.joint_limit(), 400 / 2275)
            self.assertEqual(model.break_even(2), 1)

        def test_strict_boundary(self):
            model = CostModel(F=10, A=0, B=0, D=5)
            self.assertEqual(model.break_even(1), 3)
            self.assertEqual(model.evaluate(2, 1).savings_rate, 0)
            self.assertIsNone(CostModel(F=0, A=0, B=5, D=5).break_even(1))
            self.assertEqual(CostModel(F=0.3, A=0, B=0, D=0.1).break_even(1), 4)

        def test_heterogeneous(self):
            r = heterogeneous(1790, [1000], [[400, 400]], [[1650, 2900]])
            self.assertEqual((r.independent, r.shared), (4550, 3590))
            with self.assertRaises(ValueError):
                heterogeneous(0, [1], [[1]], [[1, 2]])

        def test_invalid(self):
            for kwargs in ({"D": 0}, {"F": -1}, {"B": float("nan")}):
                with self.assertRaises(ValueError):
                    CostModel(**kwargs)
            with self.assertRaises(ValueError):
                CostModel().evaluate(0, 2)

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=10)
    parser.add_argument("--m", type=int, default=2)
    for key, default in zip("FABD", (1790, 1000, 400, 2275)):
        parser.add_argument("--" + key, type=float, default=default)
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--series", action="store_true",
                        help="Output every n from 1 to --n")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    try:
        model = CostModel(args.F, args.A, args.B, args.D)
        _count(args.n, "n")
        _count(args.m, "m")
        counts = range(1, args.n + 1) if args.series else (args.n,)
        rows = [asdict(model.evaluate(n, args.m)) for n in counts]
        if args.format == "csv":
            writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        else:
            print(json.dumps({
                "parameters": asdict(model),
                "fixed_m_limit": model.fixed_m_limit(args.m),
                "joint_limit": model.joint_limit(),
                "first_strictly_cheaper_n": model.break_even(args.m),
                "results": rows,
            }, indent=2, allow_nan=False))
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
