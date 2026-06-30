try:
    try:
        num = int(input("Enter number: "))
        result = 100 / num
        print(result)

    except ValueError:
        print("Invalid Integer")

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Execution Completed")