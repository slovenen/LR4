class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f'{self.name} makes sound'

class Dog(Animal):
    def speak(self):
        return f'{self.name} barks'
class Cat(Animal):
    def speak(self):
        return f'{self.name} meows'

dog = Dog('Sharik')
cat = Cat('Tomas')

def animal_sound(animal):
    print(animal.speak())


animal_sound(cat)
animal_sound(dog)