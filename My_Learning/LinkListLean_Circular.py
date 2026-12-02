class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None 


class Circularlinklist :
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)

        if self.head is None :
            self.head = new_node
            new_node.next = self.head

            return
        
        current = self.head 

        while current.next != self.head :
            current = current.next

        current.next = new_node
        new_node.next = self.head

    def display(self):

        if self.head is None :
            return
        
        current = self.head

        while True :

            print(current.data)
            current = current.next

            if current == self.head :
                return
            
    def search(self,data):

        if self.head is None :
            return False
        
        current = self.head 

        while True :

            if current.data == data :
                return True
            
            current = current.next 

            if current == self.head :
                break

        return False
    

    def size(self):

        if self.head is None :
            return 0
        
        count = 0

        current = self.head 

        while True :
            count += 1
            current = current.next 

            if current == self.head :
                break

        return count


    def Delete(self,key):
        if self.head is None:
            print("NO")
            return
        
        if self.head.next == self.head :
            if self.head.data == key :
                self.head = None

            else:
                print("NO")
            return
        
        current = self.head
        prev = None

        while True :

            if current.data == key :
                break

            prev = current
            current = current.next

            if current == self.head :
                print("no")
                return
            
        if current == self.head :

            last = self.head 
            while last.next != self.head :
                last = self.head 

            self.head = self.head.next
            last.next = self.head 

        else :
            prev.next = current.next

            

            






