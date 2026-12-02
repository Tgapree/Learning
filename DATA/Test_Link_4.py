class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None
    def append(self,data):
        new_node = Node(data)
        if self.head is None :
            self.head = new_node
        else :
            now  = self.head
            while now.next :
                now = now.next
            now.next = new_node
    def search(self,tagaet):
        now = self.head
        index = 0 
        while now :
            if now.data == tagaet :
                print(f"{tagaet}ที่ตำแหน่ง{index}")
                return
            now = now.next
            index += 1
        print(f"ไม่พบข้อมูล{tagaet}")
    def display(self):
        now = self.head
        while now :
            print(now.data,end="-->")
            now = now.next
        print("None")

ll = Linklist()
ll.append(40)
ll.append(20)
ll.append(60)


ll.display()         
ll.search(20)       
ll.search(50)