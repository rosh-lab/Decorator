#Program for demonstrating decorator....===>It is one of the function which provides additional processing capability to the normal function.
#Non-DecoratorEx1.py
def getval(): #Normal function defined by KVR
    return 5
def square(): # Give 5**2 as an answer to me..
    n=getval()
    print("Square ({})={}".format(n,n**2))
def squareroot(): #Gives 5**0.5 as an answer to me
    n=getval()
    print("SquareRoot ({})={}".format(n,n**0.5))
def cube(): #give 5**3 as an answer to me
    n=getval()
    print("Cube ({})={}".format(n,n**3))
#Main program...
square()
squareroot()
cube()