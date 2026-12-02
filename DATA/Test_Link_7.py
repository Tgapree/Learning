class Node :
    def __init__(self,student_id):
        self.data = student_id
        self.next = None
class Linklist :
    def __init__(self):
        self.head = None
    def append(self,student_id):
        new_node = Node(student_id)
        if self.head is None :
            self.head = new_node
        else : 
            now = self.head
            while now.next :
                now = now.next
            now.next = new_node
    def delete_student_id(self,student_id):
        now = self.head
        prew = None
        while now :
            if now.data == student_id :
                if prew is None :
                    self.head = now.next
                else :
                    prew.next = now.next
                return True 
            prew = now
            now = now.next
        return False 
    def print_list (self) :
        now = self.head
        print("รายชื่อนักเรียน",end=" ")
        while now :
            print(now.data,end=" ")
            now = now.next
        print()


student = Linklist()

while True :
    try :
        s_id = int(input("ใส่ตัวเลข : "))
    except ValueError :
        print("ใส่ตัวเลขเท่านั้น")
        continue 
    if s_id == -1 :
        break 
    student.append(s_id)

student.print_list()

del_id = int(input("ใส่รหัสนักศึกษาที่จะลบออก"))
print(f"ลบ{del_id}ออก")
student.delete_student_id(del_id)

student.print_list()

