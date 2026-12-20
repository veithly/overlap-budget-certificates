from dataclasses import replace
from itertools import combinations, product
import random
import unittest

from overlap_budget_certificates import certify, verify, overlap_weights


class Certificates(unittest.TestCase):
    def test_exhaustive_tiny_inputs(self):
        for length in range(6):
            for values in product(range(3), repeat=length):
                for q in range(length + 1):
                    c = certify(values, q)
                    self.assertTrue(verify(values,c))
                    self.assertEqual(c.optimum,max(sum(values[i] for i in s)
                                                    for s in combinations(range(length),q)))

    def test_differential_arbitrary_precision(self):
        r = random.Random(8316)
        for _ in range(1000):
            w = [r.randrange(2**257) for _ in range(r.randrange(31))]
            q = r.randrange(len(w)+1)
            z = certify(iter(w),q)
            self.assertTrue(verify(w,z))
            self.assertEqual(z.optimum,sum(sorted(w,reverse=True)[:q]))

    def test_ties_and_strict(self):
        z = certify([1,1,1,1],2)
        self.assertEqual(z.indices,(0,1))
        self.assertFalse(z.strict_minority)
        self.assertTrue(certify([1,1,1,1],1).strict_minority)
        self.assertFalse(certify([],0).strict_minority)

    def test_bad_certificates(self):
        c = certify([5,3,4],2)
        for bad in (replace(c,indices=(0,0)), replace(c,indices=(0,3)),
                    replace(c,total=12.0), replace(c,excess=0), replace(c,threshold=-1)):
            self.assertFalse(verify([5,3,4],bad))

    def test_overlap_and_input_validation(self):
        self.assertEqual(overlap_weights(([1,1,2],[],[2,3]),[1,2,2]),(2,0,1))
        for bad in ([0,-1],[1.5],[True]):
            with self.assertRaises(ValueError):
                certify(bad,1)
        with self.assertRaises(ValueError):
            certify([1],2)


if __name__ == "__main__":
    unittest.main()
