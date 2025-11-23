#کیان گلدوزیان
class Book:
    def init(self, onvan, nevisande, gheymat):
        self.onvan = onvan
        self.nevisande = nevisande
        self.gheymat = gheymat

    def display_details(self):
        print(f"\n--- Etelaat Ketab ---")
        print(f"Onvan: {self.onvan}")
        print(f"Nevisande: {self.nevisande}")
        print(f"Gheymat: {self.gheymat:.2f} toman")

    def apply_discount(self, darsad):
        takhfif = self.gheymat * (darsad / 100)
        self.gheymat -= takhfif
        print(f"\nTakhfif {darsad}% baraye ketab '{self.onvan}' emal shod ")



book1 = Book("gavazn ha", "sohrab hamedani", 200000)
book2 = Book("raz baqha", "Sara Mohammadi", 250000)

book1.display_details()
book2.display_details()

book2.apply_discount(30)  # 30 darsad takhfif

print("Bad az takhfif:")
book1.display_details()
book2.display_details()

print("\nKalan tamoom shod! ✅")