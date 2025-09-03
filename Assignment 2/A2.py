# Animal and Vehicle Movement Simulator


import IPython


import time
import math

class Animal:
    def __init__(self, name):
        self.name = name
        
    def move(self):
        pass
        
    def speak(self):
        pass

class Vehicle:
    def __init__(self, name):
        self.name = name
        
    def move(self):
        pass
        
    def describe(self):
        pass

# Animal subclasses
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
        
    def move(self):
        return f"{self.name} the {self.breed} is running happily! 🐕"
        
    def speak(self):
        return "Woof! Woof!"

class Bird(Animal):
    def __init__(self, name, species):
        super().__init__(name)
        self.species = species
        
    def move(self):
        return f"{self.name} the {self.species} is flying high in the sky! 🕊️"
        
    def speak(self):
        return "Chirp! Chirp!"

