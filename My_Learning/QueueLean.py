class Queue :
    def __init__(self):
        self.item = []

    def IsEmpty(self):
        return len(self.item) == 0
    
    def Qpush(self,data):
        self.item.append(data)

    def Qpop(self):
        if self.IsEmpty():
            return None
        
        self.item.pop()

    def QPeek(self):
        if self.IsEmpty():
            return None
        
        self.item[0]

    def Qsize(self):
        if self.IsEmpty():
            return None
        
        len(self.item)

    def QDisplay(self):
        if self.IsEmpty():
            return None
        
        print(self.item)

class CircularQueue :
    def __init__(self,size):
        self.size = size
        self.queue = [None]*size
        self.front = 0
        self.rear = -1
        self.count = 0

    def IsFull(self):
        return self.count == self.size
    
    def Enqueue(self,data):

        if self.IsFull():
            print("Queue Full")
            return None
        
        if self.count == 0 :
            self.front = 0
        
        self.rear =(self.rear+1)%self.size
        self.queue[self.rear] = data
        self.count += 1

        return data 
    
    def CQdisplay(self):
        print(self.queue)

class PriorityQueue:
    def __init__(self):
        self.queu = []

    def Enqueue(self,data,priority):

        item = (priority,data)

        if len(self.queu) == 0 :
            self.queu.append(item)
            return
        
        index = 0 

        while index < len(self.queu):

            if priority < self.queu[index][0]:
                break

            index += 1

        self.queu.insert(index,item)

    def Dequeue(self):

        if len(self.queu) == 0 :
            return None
        
        return self.queu.pop(0)
    
    def peek(self):
        if len(self.queu) == 0 :
            return None
        
    def Display(self):
        print(self.queu)

class node :
    def __init__(self,data):
        self.next = None
        self.data = data
        self.prev = None


class LinkListQueue :
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def IsEmpty(self):
        return self.head is None
    
    def Qpush(self,data):

        new_node = node(data)

        if self.head is None :
            self.head = new_node
            self.tail = new_node

        self.tail.next = new_node
        self.tail = new_node

        self._size += 1

    def Qpop(self):

        if self.IsEmpty():
            return None
        
        tepm = self.head

        self.head.next = self.head

        if self.head is None :
            self.tail = None

        return tepm.data
    
    def QPeek(self):

        if self.IsEmpty():
            return None
        
        return self.head.data
    

    def Qdisplay(self):
        current = self.head

        while current :
            print(current.data,end=",")
            current = current.next

        print("none")

    




    



q = Queue()
Q = CircularQueue(2)

Q.Enqueue(19)
Q.Enqueue(50)
Q.CQdisplay()

