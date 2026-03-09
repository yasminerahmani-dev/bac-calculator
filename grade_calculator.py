# ==================================
# File: grade_calculator.py
# Author: yasmine
# Description: Simple calculator for algerian bac students
# ==================================
print("grade calculator for free")
print("_________________________")
print("choose your branche:")
print ("01-MATH")
print("02-SCIENCE")
print("03-TECHNICAL_MATH")
print("04-Literature")
print("05-Languages")
print("06-managment")

stream= int(input("choose the number of your stream:"))
if stream == 1:
    print("math")
elif stream==2:
    print("arabic")
elif stream==3:
    print("technical math")
elif stream==4:
    print("literature")
elif stream==5:
    print("languages")
elif stream==6:
    print("management")
else:    print("invalid choice")

math=int(input("insert your math grade:"))
physics=int(input("insert your physics grade:"))
arabic=int(input("insert your arabic grade:"))
french=int(input("insert your french grade:"))
english=int(input("insert your english grade:"))
science=int(input("insert your science grade:"))
history_geography=int(input("insert your history and geography grade:"))
islamic_education=int(input("insert your islamic education grade:"))
philosophy=int(input("insert your philosophy grade:"))
sports=int(input("insert your sports grade:"))

if stream == 1:
    grade= (math*7 + arabic*3 + french*2 + english*2 + physics*6 + science*2 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/29
elif stream==2:
    grade= (math*5 + arabic*3 + french*2 + english*2 + physics*5 + science*6 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/30
elif stream==3:
    tech_math=int(input("insert your technical math grade:"))
    grade= (math*6 +tech_math*7 + arabic*3 + french*2 + english*2 + physics*6 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/33
elif stream==4:
    grade= (math*2  + arabic*6 + french*3 + english*3 + history_geography*4 + islamic_education*2 + philosophy*6 + sports*1)/27
elif stream==5:
    second_language=int(input("insert your second language grade:"))
    grade= (arabic*5 +math*2 + second_language*4 + french*5 + english*5 + history_geography*2 + islamic_education*2 + philosophy*2 + sports*1)/28
elif stream==6:
    managment=int(input("insert your managment grade:"))
    law=int(input("insert your law grade:"))
    acounting=int(input("insert your acoounting grade:"))
    grade= (math*5 + arabic*3 + french*2 + english*2 + history_geography*4 + islamic_education*2 + philosophy*2 + sports*1 + managment*5 + law*2 + acounting*6)/34

if grade >= 10:
        print("congratulations! you passed the bac with a grade of", grade)
elif grade <= 10:
        print("you failed the bac but you can try again next year with a grade of", grade)