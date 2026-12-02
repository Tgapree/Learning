s = 1
while s == 1 :
    try :
        row = 2
        cal = 3
        array = [[0 for i in range(row)]for j in range(cal)]

        for i in range(row):
            for j in range(cal):
                x = int(input("รับค่าตัวแปร  ที่ตำแหน่ง[{i}][{j}] X :"))
                y = int(input("รับค่าตัวแปร ที่ตำแหน่ง[{i}][{j}]  Y :"))
                sum_xy = x + y 
                final = pow(sum_xy,2)
                array[{i}][{j}] = final
                print(final)
    except : 
        s = 0
     



        