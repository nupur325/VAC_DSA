class Node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
class BST:
    def __init__(self):
        self.root = None
        self.cnt = 0
    def insert(self,newNode):
        if self.root is None:
            self.root = newNode
            return
        else:
            temp = self.root
            while True:
                if newNode.data<temp.data: #left subtree
                    if temp.left is None:
                        temp.left = newNode
                        return
                    temp = temp.left
                if newNode.data>temp.data:
                    if temp.right is None:
                        temp.right = newNode
                        return
                    temp = temp.right
    def lowest(self):
        if self.root is None:
            return
        temp = self.root
        while temp.left is not None:
            temp = temp.left
        print("\nLowest:",temp.data)

    def highest(self):
        if self.root is None:
            return
        temp = self.root
        while temp.right is not None:
            temp = temp.right
        print("Highest:",temp.data)

    def search(self,data):
        if self.root is None:
            return
        temp = self.root
        while temp is not None:
            if temp.data == data:
                print("Score found")
                return
            elif data<temp.data:
                temp = temp.left
            else:
                temp = temp.right

    def delete(self,data):
        if self.root is None:
            return
        

    def inorder(self,temp):
        if temp is None:
            return
        self.inorder(temp.left)
        print(temp.data,end=" ")
        self.cnt +=1
        self.inorder(temp.right)

    def preorder(self,temp):
        if temp is None:
            return
        print(temp.data,end=' ')
        self.preorder(temp.left)
        self.preorder(temp.right)

    def postorder(self,temp):
        if temp is None:
            return
        self.postorder(temp.left)
        self.postorder(temp.right)
        print(temp.data,end=' ')

btree = BST()
btree.insert(Node(50))
btree.insert(Node(45))
btree.insert(Node(30))
btree.insert(Node(55))
btree.insert(Node(67))
btree.inorder(btree.root)
print()
btree.preorder(btree.root)
print()
btree.postorder(btree.root)
btree.lowest()
btree.highest()
print("Total number of nodes:",btree.cnt)
btree.search(30)