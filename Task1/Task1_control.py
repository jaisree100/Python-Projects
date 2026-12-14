#1. Number Sign Checker
num=-8
if num>0:
  print("Number is Positive")
elif num<0:
  print("Number is Negative")
else:
  print("Number is zero")

#2. Largest Among Three Numbers
num1=10
num2=25
num3=15
if num1>num2 and num1>num3:
  print("Largest = ",num1)
elif num2>num3:
  print("Largest = ",num2)
else:
  print("Largest = ",num3)

#3. Leap Year Checker
year=2024
if year%4==0:
  print("Leap Year")
else:
  print("Not a Leap Year")

#4. Fibonacci Series Generator
n=6
a=0
b=1
for i in range(n):
  print(a)
  a,b=b,a+b