Student = []
group_grad={
        "A":{"Total":0,"Count":0},
        "B":{"Total":0,"Count":0},
        "C":{"Total":0,"Count":0},
        "D":{"Total":0,"Count":0},
        "F":{"Total":0,"Count":0}
            }

def Student_Grade(Score):
    if Score >= 80 :
        return "A"
    elif Score >= 70 :
        return "B"
    elif Score >= 60 :
        return "C"
    elif Score >= 50:
        return "D"
    else :
        return "F"
    
    


for i in range(3) :
    name = input(f"Enter name {i+1} : ")
    Score = int(input(f"Enter score {name}:"))
    Grad = Student_Grade(Score)
    Student.append({"name":name,"Score":Score,"Grad":Grad})
    group_grad[Grad]["Total"] += Score
    group_grad[Grad]["Count"] += 1

print("\nคนที่ได้ F \n")
for j in Student :
    if j["Score"] < 50 :
        print(f"{j["name"]} : {j["Score"]}คะแนน")

for grad,data in group_grad.items() :
    if data["Count"] > 0 :
        avg = data["Total"]/data["Count"]
        print(f"เกรด{grad} : เฉลี่ย={avg:.2f}จาก{data["Count"]}คน") 









