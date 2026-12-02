class Node :
    def __init__(self,data):
        self.next = None
        self.data = data
        self.pre = None

class db_linklist:
    def __init__(self):
        self.head = None
        self.tail = None

    def Add_dbLinklist(self,data):
        New_Node = Node(data)

        if self.head is None :
            self.head = New_Node
            self.tail = New_Node
            return
        
        New_Node.pre = self.tail
        self.tail.next = New_Node
        self.tail = New_Node

    def Print_Forward_dbLinklist(self):
        current = self.head 

        while current :
            print(current.data,end="--->")
            current = current.next
        print("None")


    def Print_Blackward_dbLinklist(self):
        current = self.tail

        while current :
            print(current.data,end="--->")
            current = current.pre
        print("None")

    def prepend(self,data):
        new_node = Node(data)
        if self is None :
            self.head = new_node
            self.tail = new_node
            return
        
        new_node.pre = self.head
        self.head.pre = new_node
        self.head = new_node

    def preback(self,data):
        new_node = Node(data)

        if self.tail is None :
            self.head = new_node
            self.tail = new_node
            return
        
        new_node.pre = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def Insert_dbLinklist(self,data,index):
        if index < 0 :
            print(f"ตำแหน่งไม่ถูกต้อง")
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

        while current is not None and count < index :
            current = current.next 
            count += 1

        if current is None :

            if count == index :
                new_node.pre = self.tail
                self.tail.next = new_node
                self.tail = new_node

            else :
                print("Index เกินขนาดของ LinkList")

            return
            
        new_node.next = current
        new_node.pre = current.pre

        current.pre.next = new_node
        current.pre = new_node


    def delete_bdlinklist(self,key):

        if self.head is None :
            print("LinkList ว่าง")
            return
        
        current = self.head
        while current is not None and current.data != key :
            current = current.next

        #โหนดที่ต้องการลบไม่พบ    
        if current is None :
            print("ไม่พบข้อมูล")
            return
        
        #โหนดที่ต้องการลบคือโหนดเดียวในลิสต์
        if self.head == self.tail :
            self.head = None
            self.tail = None
            return
        
        #โหนดที่ต้องการลบคือโหนดแรก
        if current == self.head :
            self.head = self.head.next
            self.head.pre = None
            return
        
        #โหนดที่ต้องการลบคือโหนดสุดท้าย
        if current == self.tail :
            self.tail = self.tail.pre
            self.tail.next = None
            return
        
        current.pre.next = current.next
        current.next.pre = current.pre





    



link = db_linklist()
link.Add_dbLinklist(60)
link.Add_dbLinklist(50)
link.Add_dbLinklist(40)
link.Add_dbLinklist(30)
link.Add_dbLinklist(20)

link.preback(999)

link.Insert_dbLinklist(23,4)

link.Print_Forward_dbLinklist()
link.Print_Blackward_dbLinklist()


        




