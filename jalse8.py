#کیان گلدوزیان
class DongCalculator:
    def init(self, total, people):
        self.total = total
        self.people = people

    def calculate(self):
        if self.people <= 0:
            return None
        return self.total / self.people


total = float(input("mablagh kol ra vared konid: "))
people = int(input("tedad nafarat ra vared konid: "))

calc = DongCalculator(total, people)
result = calc.calculate()

if result is None:
    print("tedad nafarat eshtebah ast")
else:
    print("sahm har nafar:", result)