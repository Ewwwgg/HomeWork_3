class Product:
    def __init__(self, name, category, price, quantity):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        if quantity < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def update_price(self, new_price):
        if new_price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.price = new_price

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість повинна бути більшою за нуль")
        self.quantity += amount

    def remove_stock(self, amount):
        if amount <= 0:
            raise ValueError("Кількість повинна бути більшою за нуль")
        if amount > self.quantity:
            return False
        self.quantity -= amount
        return True

    def is_available(self):
        return self.quantity > 0

    def get_total_value(self):
        return self.price * self.quantity

    def get_info(self):
        return (
            f"Товар: {self.name}\n"
            f"Категорія: {self.category}\n"
            f"Ціна: {self.price} грн\n"
            f"Кількість на складі: {self.quantity}"
        )


class RestaurantBill:
    def __init__(self, table_number):
        self.table_number = table_number
        self.__items = []

    def add_item(self, dish_name, price):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self.__items.append((dish_name, price))

    def remove_item(self, dish_name):
        for index, (name, _) in enumerate(self.__items):
            if name == dish_name:
                self.__items.pop(index)
                return True
        return False

    @property
    def total(self):
        return sum(price for _, price in self.__items)

    def apply_discount(self, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("Відсоток знижки повинен бути від 0 до 100")
        multiplier = 1 - percentage / 100
        self.__items = [
            (dish_name, price * multiplier) for dish_name, price in self.__items
        ]

    def get_bill_details(self):
        details = [f"Рахунок для столика №{self.table_number}:"]
        details.extend(f"{dish_name}: {price:.2f} грн" for dish_name, price in self.__items)
        details.append(f"Загальна сума: {self.total:.2f} грн")
        return "\n".join(details)


class ElectronicDevice:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        self.is_on = False

    def power_on(self):
        self.is_on = True
        return f"{self.brand} {self.model} увімкнено"

    def power_off(self):
        self.is_on = False
        return f"{self.brand} {self.model} вимкнено"

    def get_info(self):
        return f"{self.brand} {self.model}, ціна: {self.price} грн"


class Smartphone(ElectronicDevice):
    def __init__(self, brand, model, price, screen_size, camera_mp):
        super().__init__(brand, model, price)
        self.screen_size = screen_size
        self.camera_mp = camera_mp

    def make_call(self, number):
        return f"{self.brand} {self.model} телефонує на {number}"

    def take_photo(self):
        return f"Фото зроблено камерою {self.camera_mp} МП"

    def get_info(self):
        return (
            f"{super().get_info()}, екран: {self.screen_size} дюймів, "
            f"камера: {self.camera_mp} МП"
        )


class Laptop(ElectronicDevice):
    def __init__(self, brand, model, price, ram_gb, storage_gb):
        super().__init__(brand, model, price)
        self.ram_gb = ram_gb
        self.storage_gb = storage_gb

    def run_program(self, program_name):
        return f"На {self.brand} {self.model} запущено {program_name}"

    def upgrade_ram(self, additional_gb):
        if additional_gb <= 0:
            raise ValueError("Обсяг пам'яті повинен бути більшим за нуль")
        self.ram_gb += additional_gb
        return f"Оперативну пам'ять збільшено до {self.ram_gb} ГБ"

    def get_info(self):
        return (
            f"{super().get_info()}, RAM: {self.ram_gb} ГБ, "
            f"накопичувач: {self.storage_gb} ГБ"
        )


class Tablet(ElectronicDevice):
    def __init__(self, brand, model, price, screen_size, has_stylus):
        super().__init__(brand, model, price)
        self.screen_size = screen_size
        self.has_stylus = has_stylus

    def draw(self):
        if self.has_stylus:
            return f"Малювання на {self.brand} {self.model} за допомогою стилуса"
        return f"Для малювання на {self.brand} {self.model} потрібен стилус"

    def rotate_screen(self):
        return f"Екран {self.brand} {self.model} повернуто"

    def get_info(self):
        stylus = "є" if self.has_stylus else "немає"
        return (
            f"{super().get_info()}, екран: {self.screen_size} дюймів, "
            f"стилус: {stylus}"
        )


if __name__ == "__main__":
    product1 = Product("Ноутбук Lenovo", "Електроніка", 18000, 5)
    product2 = Product("Миша Logitech", "Аксесуари", 450, 15)
    product3 = Product("Клавіатура Razer", "Аксесуари", 2500, 0)

    print(product1.get_info())
    print(f"Загальна вартість на складі: {product1.get_total_value()} грн")
    print(f"Доступний: {product1.is_available()}")
    print()

    product1.remove_stock(2)
    print(f"Після продажу 2 одиниць: кількість = {product1.quantity}")

    product1.update_price(17500)
    print(f"Нова ціна: {product1.price} грн")
    print()

    print(product3.get_info())
    print(f"Доступний: {product3.is_available()}")
    print()

    bill = RestaurantBill(5)
    bill.add_item("Борщ", 85)
    bill.add_item("Котлета по-київськи", 145)
    bill.add_item("Салат Цезар", 95)
    bill.add_item("Компот", 25)

    print(bill.get_bill_details())
    print(f"Загальна сума: {bill.total} грн")
    print()

    bill.remove_item("Компот")
    print(f"Після видалення компоту: {bill.total} грн")

    bill.apply_discount(10)
    print(f"Після знижки 10%: {bill.total} грн")
    print()

    smartphone = Smartphone("Samsung", "Galaxy S23", 25000, 6.1, 50)
    laptop = Laptop("Dell", "XPS 15", 45000, 16, 512)
    tablet = Tablet("Apple", "iPad Pro", 35000, 12.9, True)

    print(smartphone.get_info())
    print(smartphone.power_on())
    print(smartphone.make_call("+380501234567"))
    print(smartphone.take_photo())
    print()

    print(laptop.get_info())
    print(laptop.power_on())
    print(laptop.run_program("Visual Studio Code"))
    print(laptop.upgrade_ram(8))
    print()

    print(tablet.get_info())
    print(tablet.power_on())
    print(tablet.draw())
    print(tablet.rotate_screen())
