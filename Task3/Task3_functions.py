#1. Factorial Using Function
def factorial(num):
  if num<=0:
    return "Factorial is not defined for negative number"
  fact=1
  for i in range(1,num+1):
    fact=fact*i
  return fact
print(factorial(5))

#2. Prime Number Using Function
def prime(num):
  if num==1:
    return "Not prime"
  for i in range(2,num):
      if num%i==0:
        return "Not Prime"
  return "Prime"
print(prime(7))

#3. GCD of Two Numbers
def gcd(num1,num2):
  while num2!=0:
    num1,num2=num2,num1%num2
  return abs(num1)
print(gcd(12,18))

#4. Function Overloading for Addition
def add(*num):
  sum=0
  for i in num:
    sum=sum+i
  return sum
print("Sum1=",add(2,3))
print("Sum2=",add(2,3,4))

#5. Recursive Fibonacci Function
def fibonacci(n):
  if n<=1:
    return 0
  if n==2:
    return 1
  return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(6))
