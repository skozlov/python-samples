from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable


class Option[T](ABC):
    @abstractmethod
    def is_empty(self) -> bool:
        pass

    @abstractmethod
    def flat_map[U](self, f: Callable[[T], Option[U]]) -> Option[U]:
        pass

    @abstractmethod
    def get_or_else(self, f: Callable[[], T]) -> T:
        pass

    def map[U](self, f: Callable[[T], U]) -> Option[U]:
        return self.flat_map(lambda value: Some(f(value)))

    def filter(self, f: Callable[[T], bool]) -> Option[T]:
        return self.flat_map(lambda value: self if f(value) else empty_option)

class EmptyOption[T](Option[T]):
    def is_empty(self) -> bool:
        return True

    def get_or_else(self, f: Callable[[], T]) -> T:
        return f()

    def flat_map(self, f):
        return self

empty_option = EmptyOption()

@dataclass(frozen=True)
class Some[T](Option[T]):
    value: T

    def is_empty(self) -> bool:
        return False

    def get_or_else(self, f: Callable[[], T]) -> T:
        return self.value

    def flat_map[U](self, f: Callable[[T], Option[U]]) -> Option[U]:
        return f(self.value)
