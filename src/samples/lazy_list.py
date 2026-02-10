from abc import ABC, abstractmethod
from typing import Callable

from src.samples.option import Option, Some, EmptyOption, empty_option


class LazyList[T](ABC):
    @abstractmethod
    def head_opt(self) -> Option[T]:
        pass

    @abstractmethod
    def tail_opt(self) -> Option[LazyList[T]]:
        pass

    def head(self) -> T:
        match self.head_opt():
            case Some(value):
                return value
            case _:
                raise ValueError("No head in empty list")

    def tail(self) -> LazyList[T]:
        match self.tail_opt():
            case Some(value):
                return value
            case _:
                raise ValueError("No tail in empty list")

    def is_empty(self) -> bool:
        return self.head_opt().is_empty()

    def reduce[R](self, seed: R, f: Callable[[R, T], Option[R]]) -> R:
        result = seed
        current_list = self
        while not current_list.is_empty():
            match f(result, current_list.head()):
                case Some(next_result):
                    result = next_result
                    current_list = current_list.tail()
                case _:
                    break
        return result

class EmptyLazyList[T](LazyList[T]):
    def head_opt(self) -> EmptyOption[T]:
        return empty_option

    def tail_opt(self) -> EmptyOption[LazyList[T]]:
        return empty_option

class MemoLazyList[T](LazyList[T]):
    def __init__(self, calc_head: Callable[[], Option[T]], calc_tail: Callable[[], Option[LazyList[T]]]):
        self.calc_head = calc_head
        self.calc_tail = calc_tail
        self.is_head_calculated = False
        self.is_tail_calculated = False
        self.head_memo: Option[T] = empty_option
        self.tail_memo: Option[LazyList[T]] = empty_option

    def head_opt(self) -> Option[T]:
        if not self.is_head_calculated:
            self.head_memo = self.calc_head()
            self.is_head_calculated = True
        return self.head_memo

    def tail_opt(self) -> Option[LazyList[T]]:
        if not self.is_tail_calculated:
            self.tail_memo = self.calc_tail()
            self.is_tail_calculated = True
        return self.tail_memo


class RangeLazyList(LazyList[int]):
    def __init__(self, rng: range):
        self.rng = rng

    def head_opt(self) -> Option[int]:
        return empty_option if len(self.rng) == 0 else Some(self.rng.start)

    def tail_opt(self) -> Option[LazyList[int]]:
        rng = self.rng
        return empty_option if len(rng) == 0 else Some(RangeLazyList(range(rng.start + rng.step, rng.stop, rng.step)))

class GenLazyList[T](LazyList[T]):
    def __init__(self, head: T, calc_next: Callable[[T], Option[T]]):
        self.head = head
        self.calc_next = calc_next

    def head_opt(self) -> Some[T]:
        return Some(self.head)

    def tail_opt(self) -> Option[LazyList[T]]:
        return self.calc_next(self.head).map(lambda next_element: GenLazyList(next_element, self.calc_next))
