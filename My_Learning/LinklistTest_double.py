class Node :
    def __init__(self,data):
        self.next = None
        self.data = data
        self.pre = None

class db_linklist :
    def __init__(self):
        self.head = None
        self.tail = None

    def add_db(self,data):
        new_node = Node(data)

        if self.head is None :
            self.head = new_node
            self.tail = new_node

            return
        
        new_node.pre = self.tail
        self.tail.next = new_node
        self.tail = new_node


    def Print_Forward(self):
        current = self.head

        while current :
            print(current.data,end="---->")
            current = current.next
        print("None")

    def Print_Backward(self):
        currenr = self.tail

        while currenr :
            print(currenr.pre,end="---->")
            currenr = currenr.pre
        print("None")

    def prepend(self,data):

        new_node = Node(data)
        if self.head is None :
            self.head = new_node
            self.tail = new_node

            return
        
        new_node.pre = self.head
        self.head.pre = new_node
        self.head = new_node

    def preback(self,data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.pre = new_node

            return
        
        new_node.pre = self.tail
        self.tail.next = new_node
        self.tail = new_node


    def Insert(self,data,index):

        if index < 0 :
            print("NO")
            return
        
        new_node = Node(data)

        if index == 0 :
            
            if self.head is None :
                self.head = new_node
                self.tail = new_node

            else :
                new_node.next = self.head
                self.head.pre = new_node
                self.head = new_node

                return
            
        current = self.head
        count = 0

        while current is not None and count < index - 1 :

            current = current.next 
            count += 1

        if count == index :

            if current is None :
                new_node.pre = self.tail
                self.tail.next = new_node
                self.tail = new_node

            else :
                print("NO")

                return
            
        new_node.next = current
        new_node.pre = current.pre

        current.pre.next = new_node
        current.pre = new_node


    def Delete(self,key):

        if self.head is None :
            print("NO")
            return
        
        current = self.head
        while current is not None and current.data != key :
            current = current.next

        if current is None :
            print("No")
            return
        
        if self.head == self.tail :
            self.head = None
            self.tail = None
            return
        
        if current == self.head :
            self.head = self.head.next 
            self.head.pre = None
            return
        
        if current == self.tail :
            self.tail = self.tail.pre
            self.tail.next = None
            return
        
        current.pre.next = current.next
        current.next.pre = current.pre

        


    
        

    







            


