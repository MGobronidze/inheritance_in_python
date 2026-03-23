class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating.")

    def make_sound(self):
        print("Generic animal noise!")

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age) # Sending name/age to Animal
        self.breed = breed

    def make_sound(self):
        print(f"{self.name} says: Woof! I am a {self.breed}!")

class Cat(Animal):
    def __init__(self, name, age, is_indoor):
        super().__init__(name, age)
        self.is_indoor = is_indoor

    def make_sound(self):
        if self.is_indoor:
            print(f"{self.name} says: Meow! I'm a house cat.")
        else:
            print(f"{self.name} says: Meow! I love the outdoors.")
# 1. Create a list of different animal objects
my_zoo = [
    Dog("Rex", 5, "Golden Retriever"),
    Cat("Luna", 2, True),
    Dog("Bolt", 3, "German Shepherd")
]

# 2. The Loop Test: Can we treat them all as 'Animals'?
print("--- Starting the Zoo Parade! ---")
for animal in my_zoo:
    animal.eat()         # Shared behavior
    animal.make_sound()  # Overridden behavior (Unique to each)