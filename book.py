from datetime import datetime


class Book:
    def __init__(self, id, title, author, year, genre, price):
        """Kitob ma'lumotlarini obyektga saqlaydi."""
        self.id = id
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.price = price

    def show_info(self):
        """Kitob haqidagi barcha ma'lumotlarni ekranga chiqaradi."""
        print(f"ID: {self.id}")
        print(f"Nomi: {self.title}")
        print(f"Muallifi: {self.author}")
        print(f"Nashr yili: {self.year}")
        print(f"Janri: {self.genre}")
        print(f"Narxi: {self.price} so'm")
        print("-" * 30)

    def update_info(self, title=None, author=None, year=None, genre=None, price=None):
        """Berilgan qiymatlar orqali kitob ma'lumotlarini yangilaydi."""
        if title is not None:
            self.title = title
        if author is not None:
            self.author = author
        if year is not None:
            self.year = year
        if genre is not None:
            self.genre = genre
        if price is not None:
            self.price = price

    def is_old(self):
        """Kitob 20 yildan oldin nashr etilgan bo'lsa True qaytaradi."""
        current_year = datetime.now().year
        return current_year - self.year > 20


books = [
    Book(1, "O'tkan kunlar", "Abdulla Qodiriy", 1926, "Roman", 50000),
    Book(2, "Sariq devni minib", "Xudoyberdi To'xtaboyev", 1968, "Sarguzasht", 35000),
    Book(3, "Dunyoning ishlari", "O'tkir Hoshimov", 1982, "Qissa", 40000),
]

for book in books:
    book.show_info()
    print("20 yildan oldin nashr etilgan:", book.is_old())
    print()
