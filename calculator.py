# simple calcuator
a=int(input("Enter A value:"))
b=int(input("Enter B value:"))
op=int(input("select one number in between 1 to 4:"))
if op==1:
    print("Sum of two values is:",a+b)
elif op==2:
    print("Subtraction of two value is:",a-b)
elif op==3:
    print("Divion of two value is:",a/b)
elif op==4:
    print("Multiplication of two number is:",a*b)
else:
    print("Enter correct operator.")
