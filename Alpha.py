age = 34
def display():
    age = 20 #local variable declaration before global usage
    print(age)# throws Syntax Error
    global age
    print(age)
display()