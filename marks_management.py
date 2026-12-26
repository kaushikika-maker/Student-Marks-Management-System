# Student Marks Management System

print("Welcome to Student Marks Management System")
name=input("Enter name of student: ")

s1=int(input("Enter marks of English:"))
s2=int(input("Enter marks of Maths:"))
s3=int(input("Enter marks of Science:"))
s4=int(input("Enter marks of Social:"))
s5=int(input("Enter marks of Hindi:"))

if(s1<0 or s1>100 or s2<0 or s2>100 or s3<0 or s3>100 or s4<0 or s4>100 or s5<0 or s5>100):
    print("Invalid marks! Enter marks between 0 and 100")
    exit()

total=s1+s2+s3+s4+s5
avg=total/5

print("--------------------Student Report--------------------------")
print("Name of Student: ",name)
print("Total Marks obtained: ",total)
print("Average: ",avg)

if(avg>=90):
    print("Grade A+")
elif(avg>=80):
    print("grade A")
elif(avg>=70):
    print("Grade B")
elif(avg>=60):
    print("grade C")
elif(avg>=40):
    print("Grade D")
else:
    print("Fail")