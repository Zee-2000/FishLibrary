class Fish:
    def __init__ (self, length, weight, gender, a, b):
       self.length = length
       self.weight = weight
       self.gender = gender
       self.a = a
       self.b = b
    def Display(self):
        print(self.length, self.weight, self.gender)
        print(f"logic_weight is :{self.age_length():.2f}\n")
    def age_length(self):
        logic_weight = self.a * (self.length**self.b)
        return logic_weight
