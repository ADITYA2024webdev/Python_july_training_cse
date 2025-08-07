class vehical:
    def move(self):
        print("vehical can move")

class car(vehical):
    def wheels(self):
        print("4 wheels")


c=car()
c.move()
c.wheels()  # Output: 4 wheels
