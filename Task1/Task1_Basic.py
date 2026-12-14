#1. Hello, Python!
print("Hello, Python!")

#2. Add Two Numbers
num1=5
num2=7
sum=num1+num2
print("Sum = ",sum)

#3. Rectangle Area and Perimeter
length=5
breadth=3
area=length*breadth
perimeter=2*(length+breadth)
print("Area = ",area)
print("Perimeter = ",perimeter)

#4. Swap Two Numbers
a=10
b=20
a,b=b,a
print(f"After swapping: a = {a}, b = {b}")

#5. Simple and Compound Interest
Principal = 1000
Rate = 5
Time = 2
sim_int=(Principal*Time*Rate)/100
amt=Principal*(1+(Rate/100))**Time
comp_int=amt-Principal
print("Simple Interest = ",sim_int)
print("Compound Interest = ",comp_int)