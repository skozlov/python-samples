from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, Never


class Option[T](ABC):
    @abstractmethod
    def flat_map[U](self, f: Callable[[T], Option[U]]) -> Option[U]:
        pass

    def map[U](self, f: Callable[[T], U]) -> Option[U]:
        return self.flat_map(lambda value: Some(f(value)))

    def filter(self, f: Callable[[T], bool]) -> Option[T]:
        return self.flat_map(lambda value: self if f(value) else empty_option)

class EmptyOption(Option[Never]):
    def flat_map(self, f):
        return self

empty_option = EmptyOption()

@dataclass(frozen=True)
class Some[T](Option[T]):
    value: T

    def flat_map[U](self, f: Callable[[T], Option[U]]) -> Option[U]:
        return f(self.value)
