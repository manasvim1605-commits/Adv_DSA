
# Simple Queue using Linked List

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def isempty(self):
        return self.front == None

    def enqueue(self, new_node):
        if self.isempty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
        else:
            temp = self.front
            print("Deleted element:", temp.data)
            self.front = self.front.next

            if self.front == None:
                self.rear = None

    def count(self):
        c = 0
        temp = self.front

        while temp:
            c += 1
            temp = temp.next

        print("Total elements:", c)

    def reverse(self):
        prev = None
        temp = self.front
        self.rear = self.front

        while temp:
            next_node = temp.next
            temp.next = prev
            prev = temp
            temp = next_node

        self.front = prev

    def display(self):
        if self.isempty():
            print("Queue is empty")
        else:
            temp = self.front
            print("Queue elements:")
            while temp:
                print(temp.data, end=" ")
                temp = temp.next
            print()


q = Queue()

q.enqueue(Node(10))
q.enqueue(Node(20))
q.enqueue(Node(30))
q.enqueue(Node(40))
q.enqueue(Node(50))

q.display()
q.count()

q.dequeue()
q.display()
q.count()

q.reverse()
print("Reversed Queue:")
q.display()
