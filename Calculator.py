while True:
    a = int(input("First number: "))
    b = int(input("Second number: "))

    choice = input("Choose one (+, -, *, /, ^, %): ")

    if choice == '+':
        print("Answer =", a + b)

    elif choice == '-':
        print("Answer =", a - b)

    elif choice == '*':
        print("Answer =", a * b)

    elif choice == '/':
        if b == 0:
            print("Cannot divide by zero")
        else:
            print("Answer =", a / b)

    elif choice == '^':
        print("Answer =", a ** b)

    elif choice == '%':
        print("Answer =", a % b)

    else:
        print("Invalid option")
    while True: 
        cont = input("Close Calculator(y/n): ").lower()

        if cont == 'y':
             exit("Thanks for using : ")

        elif cont == 'n':
            break
           
        else:
            print("Please choose valid option")