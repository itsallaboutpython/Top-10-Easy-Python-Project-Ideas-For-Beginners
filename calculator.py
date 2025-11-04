def fact(num):
    if num ==1 :
        return num
    return num * fact(num-1)
print("===== Welcome to Calculator App =====\n")
while 1:
    print("What would you like to do:-")
    print("1. Addition")
    print("2. Subtraction")
    print("3  Multiplication")
    print("4. Division")
    print("5. Factorial")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    num1 = int(input("Enter first number: "))
    if choice == 5 :
        print(fact(num1))
        break
    num2 = int(input("Enter second number: "))
    if choice == 1:    
        print("Output: ", num1+num2)
    elif choice == 2:
        print("Output: ", num1-num2)
    elif choice == 3:
        print("Output: ", num1*num2)
    elif choice == 4:
        print("Output: ", num1/num2)
    elif choice == 5:
        print("Exiting...")
        break
    print()
    

