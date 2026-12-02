from collections import deque
class TreeNode :
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

class BTS :
    def __init__(self):
        self.root = None

    def insert(self,data):

        self.root = self._insert(self.root,data)

    def _insert(self,node,data):

        if node is None:
            return TreeNode(data)

        if data < node.data :
            node.left = self._insert(node.left,data)

        elif data > node.data :
            node.right = self._insert(node.right,data)

        return node


    def inorder(self,node):

        if node is None:
            return

        self.inorder(node.left)
        print(node.data,end=" ")
        self.inorder(node.right)


    def Preorder(self,node):

        if node is None :
            return

        self.Preorder(node.left)
        self.Preorder(node.right)
        print(node.data,end=" ")

    def Postorder(self,node):

        if node is None :
            return

        print(node.data,end="")
        self.Postorder(node.left)
        self.Postorder(node.right)


    def  LevelOrder(self,node):

        if node is None :
            return

        queue = deque()
        queue.append(node)

        while queue :
            current = queue.popleft()

            print(current.data,end=" ")

            if current.left is not None :
                queue.append(current.left)

            if current.right is not None :
                queue.append(current.right)

                

        


    
