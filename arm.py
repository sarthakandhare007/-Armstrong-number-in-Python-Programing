x=int(input("Enter a number: "))
a=x%10
y=x//10
b=y%10
c=y//10

r=(a*a*a)+(b*b*b)+(c*c*c)
if r==x:
    print("It is Armstrong number...!")
else:
    print("It is not Armstrong number...!")
    
