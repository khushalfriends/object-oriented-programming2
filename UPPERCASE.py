class IOString:
    def __init__(self):
        self.str1 = ""

    def getString(self):
        self.str1 = input("Enter a string: ")

    def printString(self):
        print(self.str1.upper())

ob1 = IOString()
ob1.getString()
ob1.printString()
    
