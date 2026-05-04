# CodSoft task-2 calculator
a=int(input("Enter A value:"))
b=int(input("Enter B value:"))
op=int(input("Select one operator in between 1-Sum,2-Subtraction,3-Division and 4-Multiplication:"))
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
