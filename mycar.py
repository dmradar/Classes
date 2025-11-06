
class Cars:
    def __init__(self, model, year, color):
        self.model = model
        self.year = year
        self.color = color
    def what_car(self):
        print("Car is", self.model)

my_car = Cars("Audi", "2000", "Silver")

print(my_car.color)