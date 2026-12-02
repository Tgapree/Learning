class Node :
    def __init__(self,data):
        self.prev = None
        self.next = None

class LinkList :
    def __init__(self):
        self.head = None

    def add_LinkList(self,data):
        New_node = Node(data)

        if self.head is None :
            self.head = New_node
            return
        
        Last = self.head 

        while Last.next :
            Last = Last.next

        Last.next = New_node

    def print_LinkList(self):
        current = self.head 
        while current :
            print(current.data,end="---->")
            current = current.next
        print("None")

    def delete_LinkList(self,key):
        current = self.head 
        prev = None

        if current and current.data == key :
            self.head = current.next 
            return
        
        while current and current.data != key :
            prev = current
            current = current.next

        if self.head is None :
            print(f"ไม่พบข้อมูล{key}")
            return
        
        prev.next = current.next


    def revers_LinkLint(self):
        current = self.head
        prev = None

        while current is not None :
            new_node = current.next
            current.next = prev
            prev = current
            current = new_node

        self.head = prev

    def insert_LinkLint(self,data,index):
        if index < 0 :
            print(f"ไม่พบข้อมูล{index}")
            return
        
        new_node = Node(data)
        if index == 0 :
            new_node.next = self.head
            self.head = new_node
            return
        
        current = self.head
        count += 1 
        while current is not None and count < index - 1 :
            current = current.next
            count += 1 

        if current is None :
            print("indexเกินขนาด")
            return
        
        new_node.next = current.next
        current.next = new_node



