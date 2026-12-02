class Queue :

    def __init__(self):
        self.item = []


    def IsEmpyt(self):
        return len(self.item) == 0
    
    def pushQ(self):

        self.item.append()

    def popQ(self):
        if not self.IsEmpyt():
            return None
        
        return self.item.pop()
    
    def peekQ(self):
        if not self.IsEmpyt():
            return None
        
        return self.item[0]
    
    def Qdisplay(self):
        if not self.IsEmpyt():
            return None
        
        print(self.item)

    
class Node :

    def __init__(self,data):
        self.next = None
        self.data = data
        self.prev = None

class LinkListQueue :

    def __init__(self):
        self.head = None
        self.tail = None

    def PushQ(self,data):
        new_node = Node(data)

        if self.head is None :
            self.head = self.tail =new_node

        self.tail.next = new_node
        self.tail = new_node

    def IsEmpt(self):
        return self.head is None
    
    def PopQ(self):

        if self.IsEmpt():
            return None
        
        temp = self.head

        self.head.next = self.head

        if self.head is None :
            self.tail = None

        return temp.data
    
    def Qdisplay(self):
        current = self.head 
        while current :

            print(current.data,end="--->")

            current = current.next

        print("None")

class PriorityQueue :
    def __init__(self):
        pass



Q = LinkListQueue()

Q.PushQ(10)
Q.PushQ(20)
Q.PushQ(30)
Q.PushQ(40)
Q.PushQ(50)

print("After")
Q.Qdisplay()

Q.PopQ()
print("Befor")
Q.Qdisplay()
