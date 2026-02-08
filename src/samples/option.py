from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, Never


class Option[T](ABC):
    @abstractmethod
    def flat_map(self, f: Callable[[T], Option[T]]):
        pass

class EmptyOption(Option[Never]):
    def flat_map(self, f):
        return self

empty_option = EmptyOption()

@dataclass(frozen=True)
class Some[T](Option[T]):
    value: T

    def flat_map(self, f: Callable[[T], Option[T]]):
        return f(self.value)
