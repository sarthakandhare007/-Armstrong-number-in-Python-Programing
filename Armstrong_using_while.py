x = int(input("Enter a Number: "))

y = x  # copy for processing
s = 0  # initialize sum

while y != 0:
    t = y % 10
    s = s + (t * t * t)
    y = y // 10  # integer division

if x == s:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")