# factorial
def factorial_iterative(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
def factorial_recursive(n):
    if n==0 or n==1:
        return 1
    return n*factorial_recursive(n-1)
num=int(input("enter a number:"))
if num<0:
    print("factorial is not defined for negative numbers")
else:
    print("factorial using itetration:",
    factorial_iterative(num))
    print("factorial using recursion:",factorial_recursive(num))
