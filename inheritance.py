class animal:
    def bark(self):
        print("Dog is barking")

    def meow(self):
        print("cat is meowing")
class dog(animal):
   pass
class cat(animal):
   pass
d=dog()
c=cat()
d.bark()
c.meow()
