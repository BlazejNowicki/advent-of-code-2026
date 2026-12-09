import re
from abc import ABC, abstractmethod

class Operator(ABC):
    @abstractmethod
    def use(self, x: int) -> int:
        pass

    @abstractmethod
    def __str__(self):
        pass

    def __repr__(self):
        return self.__str__()

class Append(Operator):
    def __init__(self, v: int):
        self._v = v

    def use(self, x) -> int:
        return 10*x + self._v

    def __str__(self):
        return f"[{self._v}]"

class Multiply(Operator):
    def __init__(self, v: int):
        self._v = v

    def use(self, x) -> int:
        return x * self._v

    def __str__(self):
        return f"[*{self._v}]"

class Divide(Operator):
    def __init__(self, v: int):
        self._v = v

    def use(self, x) -> int:
        return x // self._v

    def __str__(self):
        return f"[/{self._v}]"

class Replace(Operator):
    def __init__(self, a: int, b: int):
        self._a = a
        self._b = b

    def use(self, x) -> int:
        return int(str(x).replace(str(self._a), str(self._b)))

    def __str__(self):
        return f"[{self._a}->{self._b}]"

class Oct(Operator):
    def use(self, x) -> int:
        return int(oct(x)[2:])

    def __str__(self):
        return "[oct]"

class Backspace(Operator):
    def use(self, x) -> int:
        return x // 10

    def __str__(self):
        return "[bksp]"

class Max4Digits(Operator):
    def __init__(self, operator: Operator):
        self._o = operator

    def use(self, x: int) -> int:
        v = self._o.use(x)
        if v <= 9999:
            return v
        return x

    def __str__(self):
        return str(self._o)

class OperatorFactory:
    @staticmethod
    def get_operator(raw: str) -> Operator:
        if match := re.search(r'\[(\d)]', raw):
            return Append(int(match.group(1)))
        if match := re.search(r'\[\*(\d)]', raw):
            return Multiply(int(match.group(1)))
        if match := re.search(r'\[/(\d)]', raw):
            return Divide(int(match.group(1)))
        if match := re.search(r'\[(\d)->(\d)]', raw):
            return Replace(int(match.group(1)), int(match.group(2)))
        if re.search(r'\[oct]', raw):
            return Oct()
        if re.search(r'\[bksp]', raw):
            return Backspace()

        raise ValueError(f"Unrecognized option {raw}")
