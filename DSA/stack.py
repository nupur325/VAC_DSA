class Node:
    def __init__(self,ticket_id):
        self.ticket_id = ticket_id
        self.next = None
class Stack:
    def __init__(self):
        self.top = None
        self.count = 0
    def push(self,newNode):
       if self.top is None:
           self.top = newNode
           self.count += 1
           return
       else:
           newNode.next = self.top
           self.top = newNode 
           self.count +=1

    def print(self):
        temp = self.top
        if temp is None:
            print("Stack underflow")
            return
        while temp is not None:
            print(temp.ticket_id)
            temp = temp.next

    def pop(self):
        if self.top is None:
            print("Stack underflow")
            return
        else:
            cancel = self.top.ticket_id
            self.top = self.top.next
            self.count-=1
        print("Cancelled:",cancel)

    def search(self,id):
        temp = self.top
        while temp is not None:
            if id == temp.ticket_id:
                print("Found")
                return
            temp = temp.next
            
        print("Not found")

    def total(self):
        print(self.count)

st = Stack()
st.push(Node(20))
st.push(Node(10))
st.push(Node(50))
st.print()
st.pop()
st.print()
st.search(230)
st.total()