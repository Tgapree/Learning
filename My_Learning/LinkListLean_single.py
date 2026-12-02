class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None
        self.prev = None
        


class Linlist:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if  self.head is None :
            self.head = new_node
            return
        

        last = self.head
        while last.next:
            last = last.next 

        last.next = new_node

    def Print_list(self):
        current = self.head
        while current :
            print(current.data,end= "---->")
            current = current.next
        print("None")
    
    def delete(self,key):
        current = self.head 

        if current and current.data == key :
            self.head = current.next
            return 
        
        prev = None
        while current and current.data != key :
            prev = current
            current = current.next

        if current is None :
            print(f"ไม่พบข้อมูล{key}")
            return
        
        prev.next = current.next



#revers 
        # prev = ตัวก่อนหน้า
        # current = ตัวปัจจุบัน
        # next_Node = ตัวถัดไป
    def reverse(self):
        prev = None   #ตัวก่อนหน้าตอนนี้ตั้งให้ว่างไว้ก่อน
        current = self.head #ตัวปัจจุบันให้่ตั้งเป็นหัวแถว

        while current is not None : #วนในCurrent
            next_node = current.next #สร้างตัวแปรเชื่อมไปที่โนดถัดไป
            current.next = prev #เปลี่ยนทิศ BC: ตั้งค่าให้่ตัวแรกชี้ไปที่ None
            prev = current #ขยัยprevมาเป็นcurrent
            current = next_node #ขยับไปที่โหนดต่อไป

        self.head = prev #หัวยังชี้ไปที่ตัวเก่าเลยต้องเปลี่ยนไปที่ None

    def insert_at_indec(self,index,data):
        if index < 0 :
            print("ตำแหน่งไม่ถูก")
            return
        new_node = Node(data)

        if index == 0 :
            new_node.next = self.head
            self.head = new_node 
            return
        
        current = self.head
        count = 0 
        while current is not None and count < index - 1 :
            current = current.next 
            count += 1 

        if current is None:
            print("ตำแหน่งเกินขนาดของลิสต์")
            return
        
        new_node.next = current.next
        current.next = new_node


my_list = Linlist()
my_list.append(10)
my_list.append(20)
my_list.append(30)
print("After:")
my_list.Print_list()

my_list.insert_at_indec(1,15)

print("Befor")
my_list.Print_list()





