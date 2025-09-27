def factorial(x):
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)

userint=int(input("Please enter the number you want factorised."))

if userint<0:
    print("We cannot find the factorial of negative numbers.")
else:
    print("The factorial of the number is",factorial(userint))


