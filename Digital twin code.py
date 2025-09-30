class dog :
    def __init__(self, name, age):
        self.name = name
        self.age = age
   
    def get_description(self):
        return f"{self.name} is {self.age} years old."
   
    def bark(self):
        print("Woof!")

    def get_age(self):
        return self.age
    
    def set_age(self, age):
        if age >= 0:
            self.age = age
        else:
            print("Invalid age for a dog.")

my_dog = dog("Buddy", 3)
print(my_dog.get_description())

my_dog.bark()   

