class Student:
    def __init__(self, name, sername, years_old):
        self.name = name
        self.sername = sername
        self.years_old = years_old

    def s1(self):
        return f"Студент {self.sername} {self.name}: {self.years_old} лет."
    
first = Student("Руслан", "Ниязи", 20)

print(first.s1())