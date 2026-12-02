class Node :
    def __init__(self,data):
        self.next = None
        self.data = data
        self.prev = None


class DoublyLinkList :
    def __init__(self):
        self.head = None
        self.tail = None


    def app(self,data) :
        
        new_node = Node(data)

        if self.head is None :
            self.head = new_node
            self.tail = new_node    

        new_node.prev = self.tail 
        self.tail.next = new_node
        self.tail = new_node

    def prepend(self,data):

        new_node = Node(data)

        if self.head is None :
            self.head = new_node
            self.tail = new_node

        new_node.prev = self.head
        self.head.prev = new_node
        self.head = new_node

    def Display_forward(self):

        if self.head is None :
            return
        
        current = self.head 

        while current :
            print(current.data,end="----->")
            current = current.next

        print("None")


    def Display_backward(self):

        if self.head is None :
            return
        
        current = self.tail 

        while current :
            print(current.data,end="----->")
            current = current.prev

        print("None")


    def Count(self):

        if self.head is None :
            return 0
        
        current = self.head
        count = 0 

        while current :
            current = current.next
            count += 1


        return count 
    
    def Search(self,key):

        if self.head is None:
            return False
        
        current = self.head

        while current is not None :

            if current.data == key :
                return True
            
            current = current.next

        return False
    
    def Insert(self,data,index):

       if index < 0 :
           print("NO")
           return
       
       new_node = Node(data)

       if self.head is None :
           if self.head is None :
               self.head = new_node
               self.tail = new_node

           else : 
               print("NO")

           return
       
       if index == 0 :
           
           new_node.next = self.head 
           self.head.prev = new_node
           self.head = new_node

           return
       
       current = self.head 
       count = 0

       while current is not None and count < index :
           current = current.next
           count += 1

       if count != index :
           
           print("NO")

           return
       
       if current is None :
           new_node.prev = self.tail
           self.tail.next = new_node
           self.tail = new_node

           return
       
       new_node = current.next
       new_node = current.prev

       current.prev.next = new_node
       current.prev = new_node

    def Delete_head(self):

        if self.head is None :
            return 
        
        current = self.head

        if self.head == self.tail :
            self.head = None
            self.tail = None

            return
        
        self.head = self.head.next
        self.head.prev = None




        
    def Delete_tail(self):
        if self.head is None :
            return 
        
        current = self.tail 

        if self.head == self.tail :
            self.head = None
            self.tail = None

            return
        

        self.tail = self.tail.prev
        self.tail.next = None

    
    def Delete_Index(self,index):

        if self.head is None :
            print("ไม่มี")
            return
        
        if index < 0 :
            print("NO")
            return
        
        if index == 0 :
            self.Delete_head()
            return
        
        current = self.head 
        count = 0

        while current is not None and count < index :
            current = current.next
            count += 1

        if current is None :
            print("NO")
            return
        
        if current == self.tail :
            self.Delete_tail()
            return
        
        current.prev.next = current.next
        current.next.prev = current.prev

    def reverse(self):

        if self.head is None :
            return
        
        current = self.head 

        while current is not None:

            current.next,current.prev = current.prev,current.next

            current = current.next

        self.head,self.tail = self.tail,self.head

    def remove(self,key):
        if self.head is None :
            return
        
        current = self.head 

        if self.head.data == key :
            self.Delete_head()

            return

        if self.tail.data == key :
            self.Delete_tail()

            return
        

        while current is not None :

            if current.data == key :

                current.prev.next = current.next
                current.next.prev = current.prev

                return

            current = current.next
        
    def remove_alldata(self,key):

        if self.head is None :
            return
        
        current = self.head 

        while current is not None :

            next_node = current.next

            if current.data == key :

                if self.head == self.tail :
                    self.head = None
                    self.tail = None
                    
                elif current == self.head :
                    self.head = self.head.next
                    self.head.prev = None 

                elif current == self.tail :
                    self.tail = self.tail.prev
                    self.tail.next = None

                else :
                    current.prev.next = current.next
                    current.next.prev = current.prev

            current = next_node


        def Insert_sorted(self,data):
            new_node = Node(data)

            if self.head is None :
                self.haed = new_node
                self.tail = new_node
                return
            
            if data <= self.head.data :
                new_node.next = self.head
                self.head.prev = new_node
                self.head = new_node

                return
            
            if data >= self.tail.data :

                new_node.prev = self.tail
                self.tail.next = new_node
                self.tail = new_node

                return
            
            current = self.head


            while current is not None :

                if current.data >= data :
                    new_node.next = current
                    new_node.prev = current.prev

                    current.prev.next = new_node
                    current.prev = new_node

                    return
                
            current = current.next
            


                     


                





            


            

    



         
        


        
                
                
        

    
        








        


           
           

               




        


    

    
    



    






         

        
       


