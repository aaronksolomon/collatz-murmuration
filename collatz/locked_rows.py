"""Exact canonical-completion tests on determinant-one minimum-locked rows."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LockedRow:
    n: int
    u: int
    lower_n: int
    lower_u: int

    def validate(self) -> None:
        if not (self.n > self.u > 0 and self.lower_n > self.lower_u > 0):
            raise ValueError("Positive contracting-row and lower-neighbor counts required.")
        if self.lower_u * self.n - self.lower_n * self.u != 1:
            raise ValueError("Minimum-locking determinant is not one.")
        if not (2**self.lower_n < 3**self.lower_u and 3**self.u < 2**self.n):
            raise ValueError("Exact critical bracket failed.")

    @property
    def minimum_cap(self) -> int:
        a = 2 * self.u * 3 ** (6 * self.u)
        b = 2 ** (6 * self.n) - 3 ** (6 * self.u)
        return (a + b - 1) // b

    def carrier(self):
        for m in range(7, self.minimum_cap + 1, 4):
            if m % 3:
                yield m


class CompletionBounds:
    def __init__(self, row: LockedRow):
        row.validate()
        self.row = row
        self.caps = [row.n * t // row.u for t in range(row.u)]
        self.threes = [3**k for k in range(row.u + 1)]
        self.tails = [0] * (row.u + 1)
        for t in range(row.u - 1, -1, -1):
            self.tails[t] = self.tails[t + 1] + self.threes[row.u - 1 - t] * (1 << self.caps[t])

    def check(self, minimum: int, step: int, odds: int, state: int, observed_ok: bool = True) -> dict:
        row = self.row
        remaining, length = row.u - odds, row.n - step
        feasible = observed_ok and 0 <= remaining <= length and (remaining == 0 or step <= self.caps[odds])
        if not feasible:
            return dict(reason="geometry", feasible=False)
        lower = self.threes[remaining] - (1 << remaining)
        upper = self.tails[odds] >> step
        residual = (minimum << length) - self.threes[remaining] * state
        reason = "lower" if residual < lower else "upper" if residual > upper else "pass"
        return dict(reason=reason, feasible=True, lower=lower, upper=upper, residual=residual)

    def trace(self, minimum: int, horizon: int = 512) -> dict:
        if minimum < 3 or horizon < 0:
            raise ValueError("Require a nontrivial minimum and nonnegative horizon.")
        state, odds, observed_ok = minimum, 0, True
        word = ""
        for step in range(min(horizon, self.row.n) + 1):
            check = self.check(minimum, step, odds, state, observed_ok)
            if check["reason"] != "pass":
                return dict(
                    m=minimum, j=step, s=odds, x=state, word=word, reason=check["reason"], descent=state < minimum
                )
            if step == min(horizon, self.row.n):
                return dict(m=minimum, j=step, s=odds, x=state, word=word, reason="survivor", descent=state < minimum)
            odd = state & 1
            if odd:
                observed_ok = observed_ok and odds < self.row.u and step <= self.caps[odds]
                odds += 1
            word += str(odd)
            state = (3 * state + 1) // 2 if odd else state // 2
        raise ArithmeticError("Unreachable trace boundary.")
