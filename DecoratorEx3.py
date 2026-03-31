#Program for demonstrating decorator
#DecoratorEx3.py
def square(gv):
    def calculate():
        n=gv()
        res=n**2
        return n,res
    return calculate
@square #Another model of capturing the function
#@square===>>Programmer defined decorator
#square(getval)
def getval():
    return float(input("Enter any numerical value:"))
#Main program
num,result=getval() #Normal function call
print("Square({})==>>{}".format(num,result))
