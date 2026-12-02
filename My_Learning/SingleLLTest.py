class Node :
    def __init__(self,data):
        self.data = data
        self.next = None
        self.pre = None

class Single :
    def __init__(self):
        self.head =None
        
    def add(self,data):
        new_node = Node(data)

        if self.head is None :
            self.head = new_node

            return
        
        last =self.head

        while last.next :
            last = last.next

        last.next = new_node

    def Insert(self,data,index):

        if index < 0 :
            print("NO")

            return
        
        new_node = Node(data)


        if index == 0 :

            new_node.next = self.head 
            self.head = new_node

            return
        
        current = self.head
        count = 0

        while current is not None and count < index -1 :

            current = current.next 
            count += 1

        if current is None :
            print("NO")
            return
        
        new_node.next = current.next
        current.next = new_node

    def length(self):
        current = self.head
        count = 0
        while current :
            count += 1 
            current = current.next 
        return count 

        print(f"จำนวนในList:{count}")

    def search(self,key):

        current = self.head


        while current :
            if current.data == key :
                return True
            
            current = current.next

           
        return False
    

    def find(self,index):
        

        if index < 0 :
            print("no")
            return
        
        current = self.head
        count = 0
        
        while current is not None and count < index  :
            current = current.next 
            count += 1

        if current is None :
            return "None"
        
        return current.data
    

    def delete_last(self):

        if self.head is None :
            return
        
        if self.head.next is None :
            self.head = None
            return
        

        last = self.head 
        prev = None

        while last.next :
            prev = last
            last = last.next

        prev.next = None

    def delete_frist(self):

        if self.head is None :
            return
        
        if self.head.next is None :
            self.head = None
            return
        
        self.head = self.head.next

    def Insert_frist(self,key,data):

        current = self.head 

        while current is not None :
            if current.data == key :
                new_node = Node(data)

                new_node.next = current.next 
                current.next = new_node

                return
            
            current = current.next

        print("ไม่พบข้อมูล")

    def replace(self,old,new):

        current = self.head
        while current :

            if current.data == old :
                current = new

                return True
                
            current = current.next

        return False
    
    def max_vale(self):
        if self.head is None :
            return None
        
        current = self.head
        max_va = current.data

        while current :
            if current.data > max_va :
                max_va = current.data

            current = current.next

        return max_va
    
    def min_vale(self):
        if self.head is None:
            return None
        
        current = self.head
        min_val = current.data

        while current :

            if current.data < min_val :
                min_val = current.data

            current = current.next

        return min_val
    
    def sum_vale(self):
        if self.head is None:
            return None

        current = self.head 
        sum = 0
        

        while current :

            sum += current.data
            current = current.next

        return sum
    

    def revers(self):

        if self.head is None :
            return 
        
        prev = None 
        current = self.head

        while current :

            new_node = current.next
            current.next = prev 

            prev = current.next
            current = new_node

        self.head = prev


    def im_empty(self):

        if self.head is None :
            return True
        
        return False
    
    def clean(self):

        self.head = None


    def middle(self):
        if self.im_empty():
            print("Listว่าง")
            return
        
        slow = self.head
        fast = self.head 

        while fast is not None and fast.next is not None :
            slow = slow.next
            fast = fast.next.next


        return slow.data
    

    def has_cycle(self):
        if self.im_empty():
            print("Listว่าง")
            return
        
        slow = self.head
        fast = self.head 

        while fast is not None and fast.next is not None :
            slow = slow.next
            fast = fast.next.next

            if slow == fast :
                return True
            
        return False
    
    def remove_duplicates(self):

        if self.head is None :
            return 
        
        seen = set()

        current = self.head
        prev = None

        while current :

            if current.data not in seen :
                seen.add(current.data)
                prev = current
                current = current.next

            else :
                prev.next = current.next 
                current = prev.next


















            





        


        

    

    





        









         


    





            


