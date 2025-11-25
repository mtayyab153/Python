try:
    str = "hello"
    num = 10
    print(num / 0)
    print(str[5])
except ZeroDivisionError:
    print("Can't divide by zero")
except IndexError:
    print("Index out of range")
finally:
    print("Code Executed")