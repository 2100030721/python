num=int(input())
sq=num*num
sum=0
while(sq!=0):
    r=sq%10
    sum=sum+r
    sq=sq//10
if(sq==sum):
    print("neon")
else:
    print("not neon")
