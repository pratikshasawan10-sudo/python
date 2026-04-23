num = int(input("Enter number: "))

square = num * num

if str(square).endswith(str(num)):
    print("Automorphic number")
else:
    print("Not Automorphic number")

    #25×25=625 - automorphic
    # 7x7=49 - no
