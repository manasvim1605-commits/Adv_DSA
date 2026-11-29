#Singly Linear Linked List
class Node:
    def __init__(self, value):
        self.data=value #stores the actual value.
        self.next=None #initially, the node is not connected to another node.
class LinkedList:
    def __init__(self):
        self.head=None
    def append(self, new_node):
        if self.head==None: #checks whether the list is empty
            self.head=new_node #if empty, make new node as the 1st node
        else:
            temp=self.head #start traversing from 1st node
            while(temp.next): #continue till last node
                temp=temp.next #move to next node
            temp.next=new_node #connect new node at the end
    
          
    def insert(self, new_node, pos):
        if pos==1: #insert node at first position
            new_node.next=self.head
            self.head=new_node
        else: #insert node from 2nd to last position
            p=1 #keeps the track of ghe current position while traversing thru linked list
            temp=self.head #temp points to the first node (head).
            while(p!=pos-1): #we need to reach the node just before the position where we want to insert.
                temp=temp.next 
                p+=1
            new_node.next=temp.next #new node poiints to the node after it
            temp.next=new_node #previous node pointer is linked with this new node
    def delete(self, value):
        temp=self.head
        prev=None
        if temp.data==value: #first node to delete
            self.head=self.head.next
        else:
            while(temp and temp.data != value): # temp.data != value Is the data in the current node NOT equal to the value we want to delete and temp simply checks whether temp exists or not.

                prev=temp
                temp=temp.next
                if temp==None:
                    print("Value is not present in the list")
                    return
            prev.next=temp.next
            temp=None

           
    def print(self):
        print("List elements: ")
        temp=self.head
        while(temp):
            print(temp.data, end=" ")
            temp=temp.next

list1=LinkedList()
n1=Node(10)
n2=Node(20)
list1.append(n1)
list1.append(n2)
list1.append(Node(30))
list1.append(Node(40))
list1.append(Node(55))
list1.append(Node(65))
list1.print()
list1.insert(Node(34),7)
list1.print()
list1.delete(65)
list1.print()