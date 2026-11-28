import math
from cmath import sqrt
from fileinput import filename
from math import floor
from operator import contains
from os import read


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def __repr__(self):
        i = 0
        current = self.head
        string = ""
        while current is not None:
            string = string + "Index of: " + str(i) + " value: " + str(current.value) + " \n"
            current = current.next
            i += 1
        return string

    def __contains__(self, value):
        current = self.head
        for i in range(len(lista)):
            if current.value == value:
                return True
            else:
                current = current.next
        return False

    def __len__(self):
        return self.size

    def append(self, value):
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = Node(value)
        self.size += 1

    def prepend(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert(self, value, index):
        if index == 0:
            self.prepend(value)
        else:
            current = self.head
            while current.next is not None:
                for i in range(index-1):
                    current = current.next
            new_node = Node(value)
            new_node.next = current.next
            current.next = new_node

    def delete(self, value):
        current = self.head
        if current is None:
            return "Empty List"
        while current.next is not None and current.value == value:
            self.head = current.next
            current = self.head
            self.size -= 1

        while current is not None and current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self.size -= 1

            else:
                current = current.next
        return None

    def pop(self, index):
        current = self.head
        if current is None:
            print("Empty List")
            return
        elif index < 0:
            print("Index out of range")
            return
        elif index == 0:
            old = self.head
            self.head = current.next
            self.size -= 1
            return old.value
        else:
            for i in range(index-1):
                if current.next.next is not None:
                    current = current.next
                else:
                    poped = current.next
                    current.next = None
                    self.size -= 1
                    return poped.value
            poped = current.next
            current.next = current.next.next
            self.size -= 1
            return poped.value

    def get(self, index):
        current = self.head

        if index < 0:
            print("Index out of range")
            return None
        elif self.head is None:
            print("Empty List")
            return None

        for i in range(index):
            if current.next is not None:
                current = current.next
            else:
                print(f"Last Node is {current.value}")
                return None
        return current.value

    def print(self):
        current = self.head
        while current:
            print(current.value)
            current = current.next



if __name__ == "__main__":
    lista = LinkedList()

    lista.prepend(2)
    lista.prepend(2)
    lista.prepend(3)
    lista.prepend(4)



    lista.append(5)
    lista.prepend(6)

    print(lista)
















