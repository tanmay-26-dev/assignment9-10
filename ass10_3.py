# write a program 
Num = int(input("Enter a number: "))
Fact = 1

for i in range(1, Num + 1):
    Fact = Fact * i

print("Factorial is:", Fact)