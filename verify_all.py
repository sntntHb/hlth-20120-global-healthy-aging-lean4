import random
from fractions import Fraction
rng = random.Random(20120)
for _ in range(5000):
    E = Fraction(rng.randint(10, 80), 1); W = Fraction(rng.randint(50, 200), 1); dW = Fraction(rng.randint(1, 40), 1)
    assert E / W - E / (W + dW) == (E * dW) / (W * (W + dW)) > 0
    C = Fraction(rng.randint(10, 70), 100); dC = Fraction(rng.randint(1, 20), 100)
    Env = Fraction(rng.randint(10, 70), 100); dEnv = Fraction(rng.randint(1, 20), 100)
    assert (C + dC) * (Env + dEnv) - C * Env == C * dEnv + Env * dC + dC * dEnv > C * dEnv + Env * dC
assert Fraction(30, 100) - Fraction(30, 120) == Fraction(1, 20)
print("HLTH-20120 VERIFY_ALL_PASS (5000 trials)")
