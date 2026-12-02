class Node :
    def __init__(self,data):
        self.data = data 
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None
    def insert_head(self,data) :
        New_node = Node(data)
        New_node.next = self.head
        self.head = New_node
    def display(self):
        now = self.head
        print("\nข้อมูลในลิส")
        while now :
            print("-->",now.data)
            now = now.next
num_link = Linklist()

while True :
    num = input("\nNum (Exit:X) : ")
    if num.lower() == "x" :
        print("Thank")
        break
    elif num.isdigit() :
        num_link.insert_head(int(num))
    else :
        print("ER")
        break
num_link.display()
        

