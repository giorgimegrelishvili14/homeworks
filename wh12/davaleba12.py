# დავალება12

from datetime import datetime

class Car:
    NUMBER_OF_CARS = 0

    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self._inc_num_of_cars()
    
    @classmethod
    def _inc_num_of_cars(cls):
        cls.NUMBER_OF_CARS += 1

    def _age_of_car(self):
        return datetime.now().year - self.year

    def car_info(self):
        print(f"ბრენდი: {self.brand}")
        print(f"მოდელი: {self.model}")
        print(f"წელი: {self.year}")
        print(f"ასაკი: {self._age_of_car()} წელი")

    @classmethod
    def total_cars(cls):
        print(f"მანქანების საერთო რაოდენობა: {cls.NUMBER_OF_CARS}")


class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_life):
        super().__init__(brand, model, year)
        self.battery_life = battery_life

    def battery_info(self):
        print(f"ელემენტის ხანგრძლივობა შეადგენს {self.battery_life} საათს")
