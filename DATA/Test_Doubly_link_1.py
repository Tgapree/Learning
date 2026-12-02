class Node :
    def __init__(self,data):
        self.data = data
        self.prev = None
        self.next = None 

class Doubly_linklist :
    def __init__(self):
        self.head = None

    def append(self,data) :
        New_node = Node(data)
        if not self.head :
            self.head = New_node
            return
        
        temp = self.head 
        while temp.next :
            temp = temp.next
        temp.next = New_node
        New_node.prev = temp
        