#while loop
#print number 
i=1
num=int(input("enter the number: "))
while i<=num:
print(i)
i+=1
#print even numbers from 1 to 10
i=2
num=int(input("enter the number: "))
while i<=num:
    print(i)
    i+=2
#sum of natural numbers
N = int(input("Enter the no:"))
i = 1
sum= 0
while  i<=N:
 sum+=i
 i+=1
print("the sum is:",sum)
#swap
a=int(input("enter the a value:"))
b=int(input("enter the b value:"))
c=int(input("enter the c value:"))
temp = a
a=b
b=c
c=temp
print("a=",a)
print("b=",b)
print("c=",c)
#reverse
n=int(input("value:"))
rev=0
while(n>0):
 digit=n%10
 rev= rev * 10+ digit
 n//10
print("reverse:",rev)
#count the number of digits
n=int(input("enter the no:"))
count=0
for i in str(n):
    count+=1
print("the count value is:",count)

