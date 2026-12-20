# Overlap Budget Certificates

Find and certify the maximum total weight an adversary can select under an
integer cardinality limit. Supply integer weights directly or convert rows of
labels to weights by counting overlaps with one anchor.

```python
from overlap_budget_certificates import certify, verify, overlap_weights
w = overlap_weights([{"a", "b"}, {"b"}, {"c"}, {"a", "b", "d"}], {"a", "b"})
cert = certify(w, 1)
assert verify(w, cert)
assert cert.optimum == 2
assert cert.strict_minority          # twice the maximum is strictly below total
```

Why verification is exact: for any threshold `b >= 0`, any subset of at
most `q` entries has total at most `q*b + sum(max(0, w-b))`, with the sum
over all entries. The certificate records that upper bound and a size-`q`
subset achieving equality. The verifier checks both in linear time with
arbitrary-precision integers and no sorting. Ties are resolved by original
index. The strict check treats a tie and an all-zero input as failures.

Python 3.10+, no dependencies. Run `python -m unittest` from this directory.
License: MIT.
