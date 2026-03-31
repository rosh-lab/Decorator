#Program for demonstrating decorator..
#DecoratorEx2.py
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
res=square(getval)() #Decorator function call and it calls its Inner function..
print("Square=",res)