class Superheroes:
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Creating an object
hero1 = Superheroes("Superman", "Flight")
hero2 = Superheroes("Batman", "Intelligence")
hero3 = Superheroes("Flash", "Speed")

hero1.use_power()
hero2.use_power()   
hero3.use_power()