name = input("Enter Student Name:")
tamil = int(input("Enter Tamil Mark:"))
english = int(input("Enter English Mark:"))
maths = int(input("Enter Maths Mark:"))
science = int(input("Enter Science Mark:"))
social = int(input("Enter Social Mark:"))
total = tamil+english+maths+science+social
average = total/5
print("/n-----STUDENT RESULT-----")
print("Student Name:",name)
print("Total Marks:",total)
print("Average:",average)
if average>=90:
    print("Grade:A")
elif average>=75:
    print("Grade:B")
elif average>=60:
    print("Grade:C") 
elif average>=40:
    print("Grade:D")
else:
    print("Grade:Fail")               