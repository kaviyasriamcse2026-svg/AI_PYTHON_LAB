#program to calculate the grade  of the students
name=input("enter the name of the students:")
sub=int(input("enter no of subjects:"))
total=0
for i in range(1,sub+1):
    marks=float(input("enter the mark:"))
    total+=marks
percentage=total/sub
if percentage>=90:
    grade="A+"
    performance="outstanding"
elif percentage>=80:
    grade="A"
    performance="excellent"
elif percentage>=70:
    grade="B"
    performance="very good"
elif percentage>=60:
    grade="C"
    performance="good"
elif percentage>=50:
    grade="d"
    performance="average"
else:
    grade="E"
    performance="need improvement"
print("\n----academic performance------")
print("studen anme:",name)
print("Total marks:",total)
print("percentage:",round(percentage,2),"%")
print("grade:",grade)
print("performance:",performance)
