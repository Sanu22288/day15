# parent class
class Animal:
    def bark(self):  # functions
        print("dog is barking")
    def meow(self):
        print("cat meow")
        
class Dog(Animal):
    def eat(self):  #functions
        print("dog is eating")
    def sleep(self):
        print("dog is sleeping")
class cat(Animal):
    def eat(self):
        print("cat is eating")
    
d=Dog()   #object
d.bark()  # function call
d.eat()
d.sleep()

c=cat()   #object
c.meow()   # function call
c.eat()