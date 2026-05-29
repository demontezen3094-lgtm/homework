class Cat:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.energy = 50

    def eat(self):
        self.hunger -= 10
        print(self.name, "is eating.")

    def sleep(self):
        self.energy += 10
        print(self.name, "is sleeping.")

    def play(self):
        self.energy -= 10
        print(self.name, "is playing.")


cat = Cat("Barsik")

cat.play()
cat.eat()
cat.sleep()

D
cat pet.py
ls










$ls
