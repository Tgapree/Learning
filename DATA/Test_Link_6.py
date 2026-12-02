class Node :
    def __init__(self,data):
        self.data = data
        self.head = None
class Linklist :
    def __init__(self):
        self.head = None
    def append(self,data):
        new_node = Node(data)
        if self.head is None :
            self.head = new_node
        else :
            now = self.head
            while now.next :
                now = now.next
            now.next = new_node
    def delete(self,target) :
        now = self.head
        

