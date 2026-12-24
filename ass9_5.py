#write a program which accept one number and checks whether it is divisible by 3 and 5

def Chkdivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        print("Number is Divisible by 3 and 5")

    else:
        print("Number is not Divisible by 3 and 5")

Chkdivisible(30)