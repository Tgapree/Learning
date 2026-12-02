class Node :
    def __init__(self,data):
        self.data = data
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None

    def append(self,data) :
        new_node = Node(data)
        if self.head is None :
            self.head = new_node
        else :
            now = self.head
            while now.next :
                now = now.next
            now.next = new_node

    def count_node(self):
        count = 0
        now = self.head
        while now:
            count += 1
            now = now.next
        print(f"จำนวนโหนด {count}")
        return count
    
    def display(self):
        now = self.head
        while now :
            print(now.data,end="-->")
            now = now.next


# ทดสอบการทำงาน
ll = Linklist()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)

ll.display()         # 10 -> 20 -> 30 -> 40 -> None
ll.count_node()     # จำนวนโหนดทั้งหมด: 4