#Program for demonstrating decorator..
#DecoratorEx1.py
def getval():
    return float(input("Enter any numerical value: "))
def square(gv): # Decorator (Parameter)
    print("Decorator called")
    def calculate():#Inner function
        print("Inner function calling")
        n=gv()
        res=n**2
        return res
    return calculate
#main program
kvr=square(getval) #Decorator call (argument) # here kvr is an refrence of calculate and kvr() is giving the result
print("Type of kvr",type(kvr))
res=kvr()# type of kvr is function...
print("Square=",res)  