class Node:
    def __init__(self,pid,pname,prio):
        self.pid = pid
        self.pname = pname
        self.prio = prio
        self.next = None
class Queue:
    def __init__(self):
        self.front = None
        
    def enqueue(self,newNode):
        if self.front is None:
            self.front=newNode
            return
        
        if newNode.prio<self.front.prio: #first position insert
            newNode.next = self.front
            self.front = newNode
            return
        temp = self.front
        while temp is not None and newNode.prio>=temp.prio:
            temp = temp.next
        newNode.next = temp.next
        temp.next = newNode

    def display_next(self):
        if self.front is None:
            print("Queue empty")
            return
        temp =self.front
        print(temp.pid)
        print(temp.pname)
        print(temp.prio)
        temp = temp.next
    def dequeue(self):
        if self.front is None:
            print("Empty")
            return
        print("Treated patient:",self.front.pname)

        self.front = self.front.next
    def display_all(self):
        if self.front is None:
            print("Queue empty")
            return
        temp = self.front
        while temp:
            print(temp.pid,temp.pname,temp.prio)
            temp = temp.next

q1=Queue()
q1.enqueue(Node(1,'a',2))
q1.enqueue(Node(2,'b',1))
print("Next patient to treat:")
q1.display_next()
q1.dequeue()
print("dequeu")
q1.display_next()
q1.display_all()
        