Array_1 = []
Array_2 = []

for i in range(3) :
    Num_1 = int(input(f"Num1_{i+1} : "))
    Array_1.append(Num_1)

for i in range(4) :
    Num_2 = int(input(f"Num2_{i+1} : "))
    Array_2.append(Num_2)

result = []
for i in Array_1 :
    row = []
    for j in Array_2:
        row.append(i*j)
    result.append(row)

for row in result :
    print(row)

Sum_Array = sum([num for sublist in result for num in sublist ])
print(Sum_Array)