from math import gcd
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

class RationalError(ZeroDivisionError):
    pass

class RationalValueError(ValueError):
    pass

class Rational:
    def __init__(self, n=0, d=1):
        if isinstance(n, str):
            n, d = (int(x) for x in n.split('/')) if '/' in n else (int(n), 1)
        if d == 0:
            raise RationalError("Denominator cannot be zero")
        if d < 0:
            n, d = -n, -d
        g = gcd(abs(n), abs(d))
        self.n, self.d = n // g, d // g

    def _to_r(self, other):
        if isinstance(other, Rational): return other
        if isinstance(other, int): return Rational(other)
        raise RationalValueError(f"Invalid type: {type(other)}")

    def __add__(self, other):
        o = self._to_r(other)
        return Rational(self.n * o.d + o.n * self.d, self.d * o.d)

    def __radd__(self, other): return self.__add__(other)

    def __repr__(self): return str(self.n) if self.d == 1 else f"{self.n}/{self.d}"

    def value(self): return self.n / self.d


class RationalList:
    def __init__(self, data=None):
        self._data = []
        if data:
            for x in data:
                self._check_and_add(x)

    def _check_and_add(self, x):
        if isinstance(x, Rational):
            self._data.append(x)
        elif isinstance(x, int):
            self._data.append(Rational(x))
        else:
            raise RationalValueError(f"Invalid type: {type(x)}")

    def __getitem__(self, i): return self._data[i]

    def __setitem__(self, i, val):
        if isinstance(val, Rational):
            self._data[i] = val
        elif isinstance(val, int):
            self._data[i] = Rational(val)
        else:
            raise RationalValueError(f"Invalid type: {type(val)}")

    def __len__(self): return len(self._data)

    def __add__(self, other):
        result = RationalList(self._data[:])
        if isinstance(other, RationalList):
            for x in other._data: result._check_and_add(x)
        else:
            result._check_and_add(other)
        return result

    def __iadd__(self, other):
        if isinstance(other, RationalList):
            for x in other._data: self._check_and_add(x)
        else:
            self._check_and_add(other)
        return self

    def sum(self):
        result = Rational(0)
        for x in self._data:
            result = result + x
        return result

    def __repr__(self): return str(self._data)


def parse_file(filename):
    rl = RationalList()
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                for token in line.split():
                    try:
                        rl += Rational(token)
                    except RationalError as e:
                        print(f"Error: {e}")
    except FileNotFoundError:
        print(f"File {filename} not found")
    return rl


try:
    rl = RationalList()
    rl += "рядок"
except RationalValueError as e:
    print(f"RationalValueError: {e}")

for fname in ["input01.txt", "input02.txt", "input03.txt"]:
    rl = parse_file(fname)
    s = rl.sum()
    print(f"{fname}: sum = {s} ~ {s.value():.4f}, count = {len(rl)}")