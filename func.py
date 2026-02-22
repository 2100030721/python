#function
#block of code
def pali(a):
    if(a==a[::-1]):
        return True
    else:
        return False
if(pali("Amma")):
    print("its palindrome")
else:
    print("not")
