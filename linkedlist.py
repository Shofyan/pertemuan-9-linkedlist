from __future__ import annotations
from typing import Generic, Iterator, TypeVar


T = TypeVar("T")

class Node(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
        self.next: Node[T] | None = None


class LinkedList(Generic[T]):
    def __init__(self) -> None:
        self.head: Node[T] | None = None
        self.tail: Node[T] | None = None
        self._size = 0

    def prepend(self, value: T) -> None:
        node = Node(value)
        node.next = self.head
        self.head = node

        if self.tail is None:
            self.tail = node

        self._size += 1

    def append(self, value: T) -> None:
        node = Node(value)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self._size += 1

    def contains(self, value: T) -> bool:
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def remove(self, value: T) -> bool:
        previous: Node[T] | None = None
        current = self.head

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                self._size -= 1
                return True

            previous = current
            current = current.next

        return False

    def __iter__(self) -> Iterator[T]:
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self) -> int:
        return self._size

    def __str__(self) -> str:
        return " -> ".join(str(value) for value in self)


if __name__ == "__main__":
    daftar = LinkedList[int]()
    daftar.append(10)
    daftar.append(20)
    daftar.prepend(5)

    print(daftar)  # 5 -> 10 -> 20
    daftar.remove(10)
    print(daftar)  # 5 -> 20