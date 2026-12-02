AGE_PP = []
s = "nope"
Num_Age = []
while (s != "Q") :
   age = input("อายุ(เมื่ออยากจะออกจากคำสั่งนี้ให้ป้อนตัวอักษร):")
   if age.isdigit():
      AGE_PP.append(age)
   else :
      print(AGE_PP)
      for i in AGE_PP :
         num = eval(i)
         Num_Age.append(num)
      Sum_AGE = sum(Num_Age)
      print(Sum_AGE)
      Avg = Sum_AGE / len(AGE_PP)
      print(Avg)
      print(f"จำนวนคนที่ลงทะเบียนอายุ : {len(AGE_PP)}")
      break



    


