# class solution:
#     def_init_(self,name):
#     self.name=Name 

# stu1 = student("mohit")
# stu1 = student("mohit")
# print(stu1.name, stu2.name)

class car:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def display(self):
        print("Car Name:", self.name)
        print("Car Model:", self.model)
car1 = car("BMW", "X5")
car2 = car("Audi", "A4")
car1.display()
car2.display()
print(car1.name, car1.model)
print(car2.name, car2.model)
