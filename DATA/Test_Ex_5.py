maxtrix_1 = []
for i in range(2):
    Max_1_1 = int(input(f"Num1_1_{i+1} : "))
    maxtrix_1.append(Max_1_1)
for i in range(3):
    Max_1_2 = int(input(f"Num1_2_{i+1} : "))
    maxtrix_1.append(Max_1_2)

maxtrix_2 = []
for i in range(3):
    Max_2_1 = int(input(f"Num2_1_{i+1} : "))
    maxtrix_2.append(Max_2_1)
for i in range(2):
    Max_2_2 = int(input(f"Num2_2_{i+1} : "))
    maxtrix_2.append(Max_2_2)


result = []
for i in maxtrix_1 :
    row = []
    for j in maxtrix_2 :
        row.append(i*j)
    result.append(row)
print(result)

Sum_maxtrix = sum([num for sublist in result for num in sublist])
print(Sum_maxtrix)

    