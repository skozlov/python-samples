from abc import ABC, abstractmethod
from typing import Callable, Never


class Option[T](ABC):
    @abstractmethod
    def flat_map(self, f: Callable[[T], Option[T]]):
        pass

class EmptyOption(Option[Never]):
    def flat_map(self, f):
        return self

empty_option = EmptyOption()

class Some[T](Option[T]):
    __match_args__ = ("value",)
    def __init__(self, value: T):
        self.value = value

    def flat_map(self, f: Callable[[T], Option[T]]):
        return f(self.value)
