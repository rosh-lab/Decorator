#Program for demonstrating decorator
#DecoratorEx4.py
def cube(opr):
    def cal():
        n,sqv,sqrtv=opr()
        cb=n**3
        return n,sqv,sqrtv ,cb
    return cal
def squareroot(calc):
    def operation():
        n,sqrv=calc()
        sqrtval=n**0.5
        return n,sqrv,sqrtval
    return operation
def square(gv):
    def calculate():
        n=gv()
        res=n**2
        return n,res
    return calculate
@cube
@squareroot
@square #Another model of capturing the function
def getval():
    return float(input("Enter any numerical value:"))
#Main program
n,sqv,sqrtv,cb=getval() #Normal function call
print("Square({})==>>{}".format(n,sqv))
print("SquareRoot({})==>>{}".format(n,sqrtv))
print("Cube({})==>>{}".format(n,cb))
