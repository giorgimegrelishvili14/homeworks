# დავალება13.1

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"






# დავალება2

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author




# დავალება3

class Car:
    def __new__(cls, *args, **kwargs):
        print("Car ობიექტი შეიქმნა")
        return super().__new__(cls)

    def __init__(self, brand, model, year):
        self._brand = brand
        self._model = model
        self._year = year

    # brand property
    @property
    def brand(self):
        return self._brand

    @brand.setter
    def brand(self, value):
        if not isinstance(value, str) or value == "":
            raise ValueError("Brand უნდა იყოს არაცარიელი ტექსტი")
        self._brand = value

    # model property
    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        if not isinstance(value, str) or value == "":
            raise ValueError("Model უნდა იყოს არაცარიელი ტექსტი")
        self._model = value

    # year property
    @property
    def year(self):
        return self._year

    @year.setter
    def year(self, value):
        if not isinstance(value, int):
            raise ValueError("Year უნდა იყოს მთელი რიცხვი")
        self._year = value
