a = int(input(""))
b = int(input(""))

def add(a, b):
    return a + b

def diff(a, b):
    return a - b

while(True):
    ch = int(input(""))
    if(ch==1):
        print(add(a, b))
    elif(ch==2):
        print(diff(a, b))
    elif(ch==3):
        break
    else:
        print("INVALID")
