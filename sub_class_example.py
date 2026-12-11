'''Sub Class Examples'''

class Animal:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return "I wish I knew what kind of animal I was. collect more data."
    def __repr__(self):
        return f"Hi! my other name is {self.name}"
    def speak(self):
        return "Generic Animal Noise"

baxter = Animal("Baxter")

print(baxter)

print(baxter.speak())

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return "WOOF!"

    def __str__(self):
        return f"My name is {self.name}!"

coconut = Dog("coconut", "Aussie")

print(coconut)

print(coconut.speak())
