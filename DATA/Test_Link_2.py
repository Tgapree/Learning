class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None
    def appden(self,data):
        New_node = Node(data)
        if self.head is None :
            self.head = New_node
        else :
            now = self.head
            while now.next :
                now = now.next
            now.next = New_node
    def display(self):
        now = self.head
        print("\nป้อนตัวเลข")
        while now :
            print("-->",now.data)
            now = now.next
num_link = Linklist()


while True :
    num = input("ป้อนเลข(ถ้าจะออกกด X)")
    if num.lower() == "X" :
        break
    elif num.isdigit() :
        num_link.appden(num)
    else :
        print("ER")
        break
num_link.display()
