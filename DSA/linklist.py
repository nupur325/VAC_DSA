class Node:
    def __init__(self,data):
        self.data=data
        self.next= None
class LinkedList:
    def __init__(self):
        self.head=None
    def insert(self,newNode,pos):
        temp=self.head
        if pos==1:
            newNode.next=self.head
            self.head=newNode
            return
        else:
            p=1
            while p!=pos-1 and temp.next!=None:
                temp=temp.next
                p+=1
            newNode.next=temp.next
            temp.next=newNode
            return
    def delete(self,val):
        temp=self.head
        while temp.next!=None and val!=temp.data:
            prev=temp
            temp=temp.next
        prev.next=temp.next
        temp=None
        return

    def display(self):
        temp=self.head
        print('\nList data:')
        while temp:
            print(temp.data,end=' ')
            temp=temp.next
        return
ll=LinkedList()
ll.insert(Node(20),1)
ll.insert(Node(30),2)
ll.insert(Node(40),3)
ll.display()
ll.insert(Node(10),3)
ll.insert(Node(55),5)
ll.insert(Node(35),4)
ll.display()
ll.delete(30)
ll.display()