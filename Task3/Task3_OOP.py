#Rectangle class
class Rectangle:
	def __init__(self,width,height):
		self.width=width
		self.height=height
	def area(self):
		return self.width*self.height
	def perimeter(self):
		return 2*(self.width+self.height)
r1=Rectangle(6,4)
print("Area :",r1.area())
print("Perimeter :",r1.perimeter())

#2. BankAccount Class
class BankAccount:
  def __init__(self,deposit,withdraw):
    self.deposit=deposit
    self.withdraw=withdraw
  def __str__(self):
    return f"Balance = {self.deposit-self.withdraw}"
b1=BankAccount(1000,200)
print(b1)

#3. Student Class
class Student:
  def __init__(self,marks):
    self.marks=marks
  def grades(self):
    if self.marks >= 90:
      return "Grade = O"
    elif self.marks >= 80 and self.marks <90:
      return "Grade = A"
    elif self.marks >=70 and self.marks <80:
      return "Grade = B"
    elif self.marks >=60 and self.marks<70:
      return "Grade = C"
    elif self.marks >=40 and self.marks<60:
      return "Grade = D"
    else:
      return "Fail"
s1=Student(82)
print(s1.grades())

#4. Employee Salary Class
class Employee_Salary:
  def __init__(self,salary):
    self.salary=salary
  def gross_salary(self):
    gross_Salary=self.salary+(0.1*self.salary)+(0.1*self.salary)
    return gross_Salary
  def net_salary(self):
    net_Salary=self.gross_salary()-(0.25*self.gross_salary())
    return net_Salary
e1=Employee_Salary(30000)
print("Net Salary = ",int(e1.net_salary()))