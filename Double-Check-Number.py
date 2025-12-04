num = int(input("Enter a number: "))

if num > 50:
    print("The number is negative.")
    if num % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
else:
    print("Number is less than 50")