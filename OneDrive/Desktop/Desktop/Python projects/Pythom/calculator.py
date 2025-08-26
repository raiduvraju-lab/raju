num1=int(input("Give 1st number:"))
num2=int(input("Give 2nd number:"))
operator=input("Give operator:")

if operator=="+":
    print(f"Addition is:{num1+num2}")
elif operator=="-":
    print(f"Subtraction is:{num1-num2}")
elif operator=="*":
    print(f"Multiplication is:{num1*num2}")
elif operator=="/":
    print(f"Division is:{num1/num2}")
else:
    print("Error")
    
    