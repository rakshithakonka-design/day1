num = int(input("Enter number: "))
t = num
sum = 0

while t > 0:
    digit = t % 10
    fact = 1

    for i in range(1, digit + 1):
        fact = fact * i

    sum = sum + fact
    t = t // 10

if sum == num:
    print("It is a Strong Number")
else:
    print("It is not a Strong Number")