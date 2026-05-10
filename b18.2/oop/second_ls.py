class Car:
    def __init__(self, model, mielage, engine, gasaline, spending):
        self.model = model
        self.mielage = mielage
        self.engine = engine
        self.gasaline = gasaline
        self.spending = spending

    def drive(self, km_count):
        self.mielage += km_count
        spent = (self.spending * km_count) / 100
        self.gasaline -= spent
    
    def show_info(self):
        print(f"""
Model: {self.model},
пробег: {self.mielage} км
двигатель: {self.engine} 
количество бензина в литрах: {self.gasaline}л
росход: {self.spending}л
""")
        

# car1 = Car("W124", 300000, "v4", gasaline=20, spending=15)

# car1.show_info()
# car1.drive(100)
# car1.show_info()


class Car:
    # model = "Fit"
    def __init__(self, model):
        self.model = model

# car2 = Car()
# car2.model = "Fit3"

# print(car2.model)

car3 = Car("Fit")

print(car3.model)