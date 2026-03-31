#Program for demonstratingg decorator
#DecoratorEx5.py
def reversewords(clow):
    def reverseword():
        line,UL,LL=clow()
        rlst=[]
        for word in line.split():
            rlst.append(word[::-1])
        return line,UL,LL," ".join(rlst)
    return reverseword

def convertlower(cup):
    def convertlow():
        line,UL=cup()
        return line,UL,line.lower()
    return convertlow

def convertupper(gl):
    def convertup():
        line=gl()
        return line,line.upper()
    return convertup
@reversewords
@convertlower
@convertupper
def getLine():
    return input("Enter a line of text:")

#Main program
NL,UL,LL,rwd=getLine()
print("\t Given line of text:{}".format(NL))
print("\t Upper case tex:{}".format(UL))
print("\t Lower case text :{}".format(LL))
print("\t Reversed text:{}".format(rwd.upper()))
print("\t Reversed text:{}".format(rwd.lower()))