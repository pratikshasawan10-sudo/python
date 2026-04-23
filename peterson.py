num = int(input("Enter number: "))
temp = num
sum = 0

# function to find factorial
def fact(n):
    f = 1
    for i in range(1, n + 1):
        f *= i
    return f

while temp > 0:
    digit = temp % 10
    sum += fact(digit)
    temp //= 10

if sum == num:
    print("Peterson number")
else:
    print("Not Peterson number")
#sum of factorials of its digits is equal to the number itself.
