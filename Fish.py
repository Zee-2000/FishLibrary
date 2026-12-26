import math
class Fish:
    def __init__ (self, length, weight, gender, a, b, fw_a, fw_b):
       self.length = length
       self.weight = weight
       self.gender = gender
       self.a = a
       self.b = b
       self.fw_a = fw_a
       self.fw_b = fw_b
    def Display(self):
        print(self.length, self.weight, self.gender)
        print(f"logic_weight is :{self.age_length():.2f}\n")
        print(f"Linf and K value are: {self.growth_parameters()}\n")
    def age_length(self):
        logic_weight = self.a * (self.length**self.b)
        return logic_weight
    def growth_parameters(self):
        Linf = self.fw_a/(1-self.fw_b)
        k = -math.log(self.fw_b)
        return Linf, k
