num = int(input("Enter number: "))
temp = num
sum = 0
n = len(str(num))

while temp > 0:
    digit = temp % 10
    sum += digit ** n
    temp //= 10

if num == sum:
    print("Armstrong number")
else:
    print("Not Armstrong number")

    # 153 = 1+ 125+27= 153

# without user input code
num = 153
sum_val =0
ori = num
while num > 0:
    rem = num % 10
    sum_val += rem ** 3 # power of 3 
    num //=10
    if ori == sum_val:
        print("armstrong")
    else:
        print("not")
    