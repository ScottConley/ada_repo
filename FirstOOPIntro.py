''''''


class ClassName:

    #Class constructor, which builds the objects of the clas type
    def __init__(self, parameters):
        self.instance_variable = parameters

    #def method_name(self, parameters):
        #whatever you wantt his method to do goes here


class Student:

    # __init__ is known as the constructor
    def __init__(self, name, age, AFSC):
        self.name = name
        self.age = age 
        self.AFSC = AFSC


# creation of an object variabel or an instance
Student1 = Student('Amn1', 19, "9J000")


class Dog:

    # __init__ is known as the constructor
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def bark(self):
        print("Bark!")

    def roll_over(self):
        print(f"{self.name} rolled over! What a good dog!")


# creation of an object variabel or an instance
Dog1 = Dog('Rover', 4, "Labrador")
Dog2 = Dog('Dogmeat', 3, "German Shepherd")


# calling methods from the objects
Dog1.roll_over()
Dog2.roll_over()
