from  collections import Counter
from  math import *

arry = [1, 2, 3, 4, 5, 6]

sum_arry = sum(arry)
print(sum_arry)

Max_arry = max(arry)
Min_arry = min(arry)
print(Max_arry,Min_arry)

Twin = []
One = []

for num in arry :
    if num % 2 == 0 :
        Twin.append(num)
    else :
        One.append(num)

print(Twin,len(Twin))
print(One,len(One))

arry.reverse()
print(arry)

len_arry = len(arry)

avrage = sum_arry/len_arry
print(avrage)



arry_2 = [1, 2, 3, 2, 4, 1, 5, 2, 1, 1]
check_arry2 = []
duplicates = []
for i in arry_2 :
    if i in check_arry2 :
        if i not in duplicates :
            duplicates.append(i)

    else :
        check_arry2.append(i)

print(duplicates)



count_arry_2 = Counter(arry_2)
for key,value in count_arry_2.items():
    if value > 1 :
        print(f"{key}มากกว่า{value}")


arry_3_1 = [1,2,3]
arry_3_2 = [4,5,6]
arry_3_sum = [arry_3_1 + arry_3_2]
print(arry_3_sum) 

arry_4 = [1, 2, 3, 4]
arry_4_call_sum = 1 
for i in arry_4 :
    arry_4_call_sum *= i

print(arry_4_call_sum)
