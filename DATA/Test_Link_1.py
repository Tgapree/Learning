class node :
    def __init__(self,data):
        self.data = data
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None
    def appedn(self,data):
        new_node = node(data)
        if self.head is None :
            self.head = new_node
        else :
            now = self.head
            while now.next :
                now = now.next
            now.next = new_node
    def display(self):
        now = self.head
        print("\nกรอกรายชื่อเพื่อน")
        while now :
            print("-",now.data)
            now = now.next

friends = Linklist()

while True :
    name = input("ป้อนชื่อเพื่อน (พิมพ์ 'exit' เพื่อจบ): ")
    if name.lower() == "exit" :
        break

    friends.appedn(name)

friends.display()