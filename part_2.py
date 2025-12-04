class Array:
    """
    Simple wrapper around Python list to illustrate array operations:
    - access O(1)
    - insertion/deletion O(n) in general (because of shifting)
    """
    def __init__(self, capacity):
        self._data = [None] * capacity  # fixed capacity
        self.size = 0                   # current number of elements

    def is_full(self):
        return self.size == len(self._data)

    def is_empty(self):
        return self.size == 0

    def access(self, index):
        """Return element at index. O(1)."""
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")
        return self._data[index]

    def insert(self, index, value):
        """
        Insert value at index (0 <= index <= size).
        Elements to the right are shifted. O(n) in worst case.
        """
        if self.is_full():
            raise OverflowError("Array is full")
        if index < 0 or index > self.size:
            raise IndexError("Index out of bounds")

        # shift elements to the right
        for i in range(self.size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self.size += 1

    def delete(self, index):
        """
        Delete element at index. Elements to the right are shifted left.
        O(n) in worst case.
        """
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")

        deleted_value = self._data[index]
        for i in range(index, self.size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self.size - 1] = None
        self.size -= 1
        return deleted_value

    def __str__(self):
        return str(self._data[:self.size])


class Matrix:
    """
    Simple 2D matrix implemented as a list of lists.
    Supports basic access and update operations.
    """
    def __init__(self, rows, cols, default=0):
        self.rows = rows
        self.cols = cols
        self._data = [[default for _ in range(cols)] for _ in range(rows)]

    def access(self, row, col):
        """Access element at (row, col). O(1)."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise IndexError("Index out of bounds")
        return self._data[row][col]

    def update(self, row, col, value):
        """Update element at (row, col). O(1)."""
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise IndexError("Index out of bounds")
        self._data[row][col] = value

    def __str__(self):
        return "\n".join(str(row) for row in self._data)


class StackArray:
    """
    Stack implemented using a Python list as underlying storage.
    Operations:
    - push: O(1) amortized
    - pop:  O(1)
    - peek: O(1)
    """
    def __init__(self, capacity):
        self._data = [None] * capacity
        self.top = -1
        self.capacity = capacity

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def push(self, value):
        if self.is_full():
            raise OverflowError("Stack overflow")
        self.top += 1
        self._data[self.top] = value

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow")
        value = self._data[self.top]
        self._data[self.top] = None
        self.top -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._data[self.top]

    def __str__(self):
        return str(self._data[:self.top + 1])


class QueueArray:
    """
    Queue implemented as a circular array.
    Operations:
    - enqueue: O(1)
    - dequeue: O(1)
    - front:   O(1)
    """
    def __init__(self, capacity):
        self._data = [None] * capacity
        self.capacity = capacity
        self.front_index = 0
        self.rear_index = 0
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, value):
        if self.is_full():
            raise OverflowError("Queue overflow")
        self._data[self.rear_index] = value
        self.rear_index = (self.rear_index + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue underflow")
        value = self._data[self.front_index]
        self._data[self.front_index] = None
        self.front_index = (self.front_index + 1) % self.capacity
        self.size -= 1
        return value

    def front(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._data[self.front_index]

    def __str__(self):
        elements = []
        idx = self.front_index
        for _ in range(self.size):
            elements.append(self._data[idx])
            idx = (idx + 1) % self.capacity
        return str(elements)


class Node:
    """Node for singly linked list."""
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class SinglyLinkedList:
    """
    Singly linked list with insertion, deletion, and traversal.
    Common operations:
    - insert_at_head: O(1)
    - insert_at_tail: O(n) without tail pointer, O(1) with tail pointer
    - delete_value:   O(n)
    - traverse:       O(n)
    """
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def insert_at_head(self, value):
        new_node = Node(value, self.head)
        self.head = new_node

    def insert_at_tail(self, value):
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def delete_value(self, value):
        """
        Delete the first node with the given value.
        Returns True if a node was deleted, False otherwise.
        """
        if self.is_empty():
            return False

        # if the node to delete is the head
        if self.head.value == value:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next
        while current is not None and current.value != value:
            prev = current
            current = current.next

        if current is None:
            return False  # value not found

        prev.next = current.next
        return True

    def traverse(self):
        """Return list of values by traversing the linked list. O(n)."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __str__(self):
        return " -> ".join(str(v) for v in self.traverse())
