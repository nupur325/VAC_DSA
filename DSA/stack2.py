class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,newNode):
        if self.top==None:
            self.top=newNode
            return
        else:
            newNode.next=self.top
            self.top=newNode
            return

    def pop(self):
        if self.top==None:
            print('Empty stack')
        else:
            temp=self.top
            self.top=temp.next
        return
  
    def print(self):
        if self.top==None:
            print('Stack underflow')
        else:
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
            return

st=Stack()
st.push(Node(10))
st.push(Node(20))
st.push(Node(35))
st.push(Node(25))
st.print()   
st.pop()
print()
st.print() 
    