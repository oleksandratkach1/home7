from math import gcd

class RationalError(ZeroDivisionError):
    pass

class RationalValueError(ValueError):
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

    def _to_r(self, other):
        if isinstance(other, Rational): return other
        if isinstance(other, int): return Rational(other)
        raise RationalValueError(f"Неприпустимий тип: {type(other)}")

    def __add__(self, other):
        o = self._to_r(other)
        return Rational(self.n * o.d + o.n * self.d, self.d * o.d)

    def __sub__(self, other):
        o = self._to_r(other)
        return Rational(self.n * o.d - o.n * self.d, self.d * o.d)

    def __mul__(self, other):
        o = self._to_r(other)
        return Rational(self.n * o.n, self.d * o.d)

    def __truediv__(self, other):
        o = self._to_r(other)
        if o.n == 0: raise RationalError("Ділення на нуль")
        return Rational(self.n * o.d, self.d * o.n)

    def __repr__(self): return str(self.n) if self.d == 1 else f"{self.n}/{self.d}"

try:
    r = Rational(1, 2)
    print(r + "abc")
except RationalValueError as e:
    print(f"RationalValueError: {e}")

try:
    r = Rational(1, 2)
    print(r / Rational(0))
except RationalError as e:
    print(f"RationalError: {e}")