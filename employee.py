class Employee:
    def __init__(self):
        print("Employee hired")

    def __del__(self):
        print("Employee fired")

ob1 = Employee()
del ob1
