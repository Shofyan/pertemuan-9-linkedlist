from __future__ import annotations


class Node:
    def __init__(self, value: int) -> None:
        self.value: int = value
        self.next: Node | None = None


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def prepend(self, value: int) -> None:
        node = Node(value)
        node.next = self.head
        self.head = node

        if self.tail is None:
            self.tail = node

        self._size += 1

    def append(self, value: int) -> None:
        node = Node(value)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self._size += 1

    def contains(self, value: int) -> bool:
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def remove(self, value: int) -> bool:
        previous: Node | None = None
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

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self) -> int:
        return self._size

    def __str__(self) -> str:
        return " -> ".join(str(value) for value in self)


if __name__ == "__main__":
    daftar = LinkedList()
    daftar.append(10)
    daftar.append(20)
    daftar.append(30)
    daftar.append(40)
    daftar.append(50)
    daftar.prepend(5)
    daftar.prepend(4)
    daftar.prepend(3)

    print(daftar)  # 3 -> 4 -> 5 -> 10 -> 20 -> 30 -> 40 -> 50
    daftar.remove(10)
    print(daftar)  # 3 -> 4 -> 5 -> 20 -> 30 -> 40 -> 50