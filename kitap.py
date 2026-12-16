class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni, oqilgan=False):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni
        self.oqilgan = oqilgan

    def oqish(self):
        self.oqilgan = True
        return f"'{self.nomi}' kitobi o'qilgan deb belgilandi."

    def malumot(self):
        holat = "O'qilgan" if self.oqilgan else "O'qilmagan"
        return f"Kitob: {self.nomi} | Muallif: {self.muallif} | Sahifa: {self.sahifa_soni} | Holati: {holat}"


# Obyekt yaratish va ishlatish
kitob1 = Kitob("Kecha va kunduz", "Cho'lpon", 350)
print(kitob1.malumot())

print(kitob1.oqish())
print(kitob1.malumot())