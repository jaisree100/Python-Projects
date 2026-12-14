#1. Single Inheritance Example
class Person:
  def __init__(self,name,roll):
    self.name=name
    self.roll=roll
class Student (Person):
  def __init__(self,name,roll):
    super().__init__(name,roll)
  def display(self):
    print("Name = ",self.name)
    print("Roll : ",self.roll)
stu=Student("John",5)
stu.display()

#2. Multilevel Inheritance Example
class Mammal:
  pass
class Animal:
  pass
class Dog (Mammal,Animal):
  def display(self):
    print("Dog is an animal")
d1=Dog()
d1.display()

#3. Method Overriding Example
class Human:
  def __init__(self,name,age):
    self.name=name
    self.age=age
  def work(self):
    return "I can work"
class Male (Human):
  def __init__(self,name,age):
    super(). __init__(name,age)
  def work(self):
    super().work()
    print("This is an overriden method")
  def display(self):
    print(f"Hi, I am {self.name} and I am {self.age}")
m1=Male("Akash",22)
m1.work()

#4. Abstract Class Example (Shape)
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * (self.radius ** 2)
s1 = Circle(5)
print("Area of circle = ", s1.area())

#5. Interface Example (Playable)
from abc import ABC,abstractmethod
class Playable(ABC):
  @abstractmethod
  def play(self):
    pass
class Music(Playable):
  def play(self):
    print("Playing music...")
m1=Music()
m1.play()