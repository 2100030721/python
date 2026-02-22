for row in range(6): #,2,3,4
    for col in range(7):#2+1=3
        if((row==0 and col%3!=0) or (row==1 and col%3==0) or (row-col==2) or (row+col==8)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
