# Parent class
class Animal:
    def bark(self):
        print("Dog is barking")


# Dog class
class Dog(Animal):
    def eat(self):
        print("Dog is eating")


# Cat class
class Cat(Dog):
    def meow(self):
        print("Cat is meow")

    def sleep(self):
        print("Cat is sleeping")


# Object of Dog
d = Dog()
d.bark()
d.eat()

# Object of Cat
c = Cat()
c.meow()
c.sleep()
c.eat()