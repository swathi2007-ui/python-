#calculate average and total
S1=int(input("enter the S1 mark: "))
S2=int(input("enter the S2 mark: "))
S3=int(input("enter the S3 mark: "))
S4=int(input("enter the S4 mark: "))
S5=int(input("enter the S5 mark: "))
total = S1+S2+S3+S4+S5
print("total : ", total)
average=total/5
print("average : ",average)
#calculate simple interest
P=float(input("enter the principal amount: "))
R=float(input("enter the interest rate: "))
T=float(input("enter the time period: "))
Simpleinterest=(P*R*T/100)
print("Simpleinterest :" ,Simpleinterest)
#update the bank balance
balance =int(input("balance amount: "))
deposit=int(input("deposit amount: "))
withdraw=int(input("withdrawal amount: "))
balance+=deposit
balance-=withdraw
print("final balance:",balance)
#conditional statements
age=int(input("enter the age: "))
if age >=18:
        print("Eligible to vote")
else:
        print("not eligible to vote")
#even or odd
num=int(input("enter the number: "))
if num %2==0:
        print("The number is even")
else:
        print("The number is odd")
#if-elif-else statement
num=int(input("mark ah enter pannu : "))
if num>=90:
    print("nalla padikara man nee")
elif num>=80:
    print("nalla padi ")
elif num>=70:
    print("innum padika vendum")
elif num>=60:
    print("indha mark ellam thookitu varadha")
else:
    print("padi parama padi")
#ternary operator
s=22
r=33
maximum=s if s>r else r
print("Maximum: ",maximum)
#problem (loan condition)
age = int(input("enter the age: "))
salary= int(input("enter the salary: "))
if age>=18:
  if salary>=25000:
        print("Loan Approved")
  else:
        print("Invalid salary")
else:
            print("invalid age")
#shibaani
amt=float(input("enter the amt: "))
if amt>10000:
    dis=amt*(20/100)
    print("discount amount is: ", dis)
elif 10000<amt>5000:
    dis =amt*(10/100)
    print("discount amount is: ",dis)
elif 5000<amt>2000:
    dis=amt*(5/100)
    print("discount amount is: ",dis)
else:
    dis=0
    print("no discount")
final=amt-dis
print("the final bill is: ",final)
#sunday or saturday
day="sunday"
if day=="saturday" or day=="sunday":
    print("holiday")
else:
    print("working day")
#leap year
year=int(input("Enter the year: "))
if year%400==0:
    print("the year is a leap year")
elif year%4==0 and year%100!=0:
            print("the year is a leap year")
else:
                print("the year is not a leap year")
            




    
        




































    

