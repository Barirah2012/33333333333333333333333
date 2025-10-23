def swap(a,b):
    a= a^b
    b=a^b
    a=a^b
    print("swapin num a=",a, " b=",b)

def swa(a,b):
    a=(a&b)+(a|b)
    b=a+(~b)+1
    a=a+(~b)+1
    print("swapin num a=",a, " b=",b)
swap(1,2)
swa(1,2)