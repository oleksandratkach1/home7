from math import gcd

class RationalError(ZeroDivisionError):
    pass

class Rational:
    def __init__(self, n=0, d=1):
        if isinstance(n, str):
            n, d = (int(x) for x in n.split('/')) if '/' in n else (int(n), 1)
        if d == 0:
            raise RationalError("Знаменник не може бути нулем")
        if d < 0:
            n, d = -n, -d
        g = gcd(abs(n), abs(d))
        self.n, self.d = n // g, d // g

    def __repr__(self): return str(self.n) if self.d == 1 else f"{self.n}/{self.d}"

try:
    r = Rational(1, 0)
except RationalError as e:
    print(f"RationalError: {e}")

r = Rational(3, 6)
print(f"Rational(3,6) = {r}")