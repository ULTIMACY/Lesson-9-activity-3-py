class Parrot:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def dance(self):
        print(f"{self.name}is dancing and my color is {self.color}.")

    def sing(self):
        print(f"{self.name}is singing and my color is {self.color}.")

Parrot1 = Parrot("Diel", "Red")
Parrot1.dance()
Parrot1.sing()

Parrot2 = Parrot("Dion", "Blue")
Parrot2.dance()
