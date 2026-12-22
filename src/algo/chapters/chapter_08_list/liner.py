from dataclasses import dataclass


@dataclass(slots=True)
class Node[T]:
    """Elements of a lined list."""

    data: T
    next: Node[T] | None


class LinkedList[T]:
    """Implementation of a lined list."""

    def __init__(self) -> None:
        self.size = 0
        self.head: Node[T] | None = None
        self.current: Node[T] | None = None

    def __len__(self) -> int:
        return self.size

    def __contains__(self, data: T) -> bool:
        temp = self.search(data)
        if not temp:
            return False
        return temp >= 0

    def search(self, data: T) -> int | None:
        count = 0

        while self.head is not None:
            if self.head.data == data:
                self.current = self.head
                return count

            count += 1
            self.head = self.head.next

        return None

    def push(self, data: T) -> None:
        self.head = self.current = Node(data, self.head)
        self.size += 1

    def push_back(self, data: T) -> None:
        if self.head is None:
            self.push(data)
            return

        while self.head.next is not None:
            self.head = self.head.next
        self.head.next = self.current = Node(data, None)
        self.size += 1

    def pop(self) -> T:
        if self.head is None:
            raise IndexError("pop from empty linked list")

        data = self.head.data
        self.head = self.current = self.head.next
        self.size -= 1
        return data

    def pop_back(self):
        pass
