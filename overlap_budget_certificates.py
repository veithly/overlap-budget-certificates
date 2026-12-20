"""Check worst-case concentration in nonnegative integer-weighted rows."""
from collections.abc import Iterable
from dataclasses import dataclass
from heapq import nlargest
from typing import TypeVar

T = TypeVar("T")

@dataclass(frozen=True)
class BudgetCertificate:
    """Threshold upper bound and an equally valuable explicit subset."""
    capacity: int
    threshold: int
    excess: int
    total: int
    indices: tuple[int, ...]

    @property
    def optimum(self) -> int:
        return self.capacity * self.threshold + self.excess

    @property
    def strict_minority(self) -> bool:
        return 2 * self.optimum < self.total


def _weights(values: Iterable[int]) -> tuple[int, ...]:
    w = tuple(values)
    if any(type(x) is not int or x < 0 for x in w):
        raise ValueError("weights must be nonnegative integers")
    return w


def certify(values: Iterable[int], capacity: int) -> BudgetCertificate:
    """Return an exact certificate for selecting at most capacity indices.

    Construction uses O(n log(max(2, capacity))) comparisons; verification is
    linear. Python integers are used throughout, without overflow or rounding.
    """
    w = _weights(values)
    if type(capacity) is not int or not 0 <= capacity <= len(w):
        raise ValueError("capacity must lie between zero and the number of weights")
    chosen = tuple(nlargest(capacity, range(len(w)), key=lambda i: (w[i], -i)))
    threshold = w[chosen[-1]] if chosen else max(w, default=0)
    excess = sum(max(0, a - threshold) for a in w)
    return BudgetCertificate(capacity, threshold, excess, sum(w), chosen)


def verify(values: Iterable[int], cert: BudgetCertificate) -> bool:
    """Verify an upper bound and saturating subset without sorting."""
    w = _weights(values)
    q,b = cert.capacity,cert.threshold
    if any(type(x) is not int or x < 0 for x in (q,b,cert.excess,cert.total)):
        return False
    if q > len(w) or q != len(cert.indices):
        return False
    if any(type(i) is not int or not 0 <= i < len(w) for i in cert.indices):
        return False
    if len(set(cert.indices)) != q:
        return False
    return (cert.total == sum(w)
            and cert.excess == sum(max(0, a - b) for a in w)
            and sum(w[i] for i in cert.indices) == cert.optimum)


def overlap_weights(rows: Iterable[Iterable[T]], anchor: Iterable[T]) -> tuple[int, ...]:
    """Convert a family of sets to intersection cardinalities with one anchor."""
    selected = set(anchor)
    return tuple(len(selected.intersection(row)) for row in rows)
