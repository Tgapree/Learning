Final_Football = {}
Team_name = input("Name Team : ")
Final_Football["Team"] = Team_name
Final_Football["Score"] = []

for i in range(10) :
    score = int(input(f"Score Game {i+1} : "))
    Final_Football["Score"].append(score)

print(f"\nTeam : {Final_Football["Team"]}")
print("Score Game")
for i,score in enumerate(Final_Football["Score"],start=1):
    print(f"เกม {i}:{score}")

Sum_Team = sum(Final_Football["Score"])
print(f"ผลรวมคะแนน {Sum_Team}")
    