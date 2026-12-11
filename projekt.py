class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
        self._size += 1

    def add_at_end(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        self.head = self.head.next_node
        self._size -= 1
        if self.head is None:
            self.tail = None
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next_node != self.tail:
                current = current.next_node
            current.next_node = None
            self.tail = current
        self._size -=1
        return removed_value

    def remove_value(self, value: int):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        prev = self.head
        current = self.head.next_node
        while current is not None:
            if current.value == value:
                prev.next_node = current.next_node

                if current == self.tail:
                    self.tail = prev
                self._size -=1
                return current.value
            prev = current
            current = current.next_node
        return None

    def find(self,value: int):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next_node
        return result

    def count_elements(self):
        return self._size

class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self,value:int):
        old_head = self.head
        super().add_at_beginning(value)
        if old_head is not None:
            old_head.previous_node = self.head

    def add_at_end(self,value:int):
        old_tail = self.tail
        super().add_at_end(value)
        if old_tail is not None:
            self.tail.previous_node = old_tail

    def remove_from_beginning(self):
        removed_value = super().remove_from_beginning()
        if self.head is not None:
            self.head.previous_node = None
        return removed_value

    def remove_from_end(self): #Działa znacznie wolniej, ponieważ pętla while przechodzi przez całą liste zamiast odrazu się cofać
        return super().remove_from_end()

    def remove_value(self, value: int):
        if self.head is None:
            return None

        if self.head.value == value:
            return self.remove_from_beginning() #wartosc szukana na poczatku

        current = self.head.next_node
        while current is not None:
            if current.value == value:
                if current == self.tail:
                    return self.remove_from_end() #wartosc szukana to ostatni element

                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node #w srodku(spinanie sąsiadujących węzłów)

                self._size -= 1
                return current.value
            current = current.next_node
        return None

    def to_list_reverse(self):
        result = []
        current = self.tail
        while current is not None:
            result.append(current.value)
            current = current.previous_node
        return result

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self,value:int):
        super().add_at_beginning(value)
        self.tail.next_node = self.head

    def add_at_end(self,value):
        super().add_at_end(value)
        self.tail.next_node = self.head

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None

        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            while current.next_node != self.tail:
                current = current.next_node
            self.tail = current
            self.tail.next_node = self.head

        self._size -= 1
        return removed_value
    def remove_value(self, value: int):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        prev = self.head
        current = self.head.next_node

        for i in range(self._size - 1):
            if current.value == value:
                prev.next_node = current.next_node

                if current == self.tail:
                    self.tail = prev
                self._size -= 1
                return current.value
            prev = current
            current = current.next_node

        return None
    def find(self,value: int):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        for i in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result

class CircularDoubleLinkedList(DoublyLinkedList):
    def add_at_beginning(self,value:int):
        super().add_at_beginning(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
    def add_at_end(self,value:int):
        super().add_at_end(value)
        self.tail.next_node = self.head
        self.head.previous_node = self.tail
    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail

        self._size -= 1
        return removed_value
    def remove_from_end(self):
        if self.head is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail

        self ._size -= 1
        return removed_value

    def remove_value(self, value: int):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()

        current = self.head.next_node

        for i in range(self._size - 1):
            if current.value == value:
                if current == self.tail:
                    return self.remove_from_end()

                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node
                self._size -= 1
                return current.value
            current = current.next_node
        return None
    def find(self,value: int):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        for i in range(self._size):
            result.append(current.value)
            current = current.next_node
        return result
    def to_list_reverse(self):
        result = []
        current = self.tail
        for i in range(self._size):
            result.append(current.value)
            current = current.previous_node
        return result

class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()
    def enqueue(self, value: int):
        self._list.add_at_end(value)
    def dequeue(self):
        return self._list.remove_from_beginning()
    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value
    def is_empty(self):
        return self._list.count_elements() == 0
    def size(self):
        return self._list.count_elements()
    def to_list(self):
        return self._list.to_list()

class StackLIFO:
    def __init__(self):
        self._list = SinglyLinkedList()
    def push(self,value:int):
        self._list.add_at_beginning(value)
    def pop(self):
        return self._list.remove_from_beginning()
    def peek(self):
        if self._list.head is None:
            return None
        return self._list.head.value
    def is_empty(self):
        return self._list.count_elements() == 0
    def size(self):
        return self._list.count_elements()
    def to_list(self):
        return self._list.to_list()
















