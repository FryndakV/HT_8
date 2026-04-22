#Task_1
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []
    def add_product(self, product):
        self.items.append(product)
        print(f"Додано: {product.name}")
    def total(self):
        return sum(item.price for item in self.items)

class Cash:
    def pay(self, amount):
        print(f"Оплата готівкою на суму {amount} грн...")
        return True

class Order:
    def __init__(self, cart, payment):
        self.cart = cart
        self.payment = payment
        self.status = "Очікуємо оплату"
    def checkout(self):
        if not self.cart.items:
            print("Помилка: Кошик порожній! Додайте товари.")
            return
        print(f"Оформлення замовлення. Статус: {self.status}")
        amount = self.cart.total()
        if self.payment.pay(amount):
            self.status = "Оплачено"
            print(f"Замовлення оплачено! Новий статус: {self.status}")
        else:
            print("Оплата не вдалася.")

my_cart = Cart()
my_payment = Cash()
order1 = Order(my_cart, my_payment)
order1.checkout()
print("-" * 30)
apple = Product("Яблуко", 20)
my_cart.add_product(apple)
order2 = Order(my_cart, my_payment)
order2.checkout()

#Task_2
class Role:
    def can_edit(self):
        return False
    def can_delete(self):
        return False
    def can_view(self):
        return True

class Admin(Role):
    def can_edit(self):
        return True
    def can_delete(self):
        return True

class User(Role):
    def can_edit(self):
        return True

class Guest(Role):
    pass

def check_permission(role: Role):
    print({role.__class__.__name__})
    if role.can_edit():
        print("Редагування дозволено")
    else:
        print("Заборонено")
    if role.can_delete():
        print("Видалення дозволено")
    else:
        print("Заборонено")
    if role.can_view():
        print("Перегляд дозволено")

admin = Admin()
user = User()
guest = Guest()
check_permission(admin)
check_permission(user)
check_permission(guest)

#Task_3
class Email:
    def send(self, message):
        print(f"Відправка Email: {message}")
        return True

class SMS:
    def __init__(self):
        self.attempts = 0
    def send(self, message):
        self.attempts += 1
        if self.attempts == 1:
            return False
        print(f"Відправка SMS: {message}")
        return True

class Push:
    def send(self, message):
        print(f"Відправка Push: {message}")
        return True

class NotificationService:
    def __init__(self):
        self.channels = []
        self.history = []
        self.error_log = []
    def add_chanel(self, chanel):
        self.channels.append(chanel)
    def notify(self, message):
        for ch in self.channels:
            success = ch.send(message)
            if not success:
                self.error_log.append(ch.__class__.__name__)
                print(f"Не вдалось відправити повідомлення!")
            success = ch.send(message)
            if success:
                print(f"{not ch.__class__}:Повідомлення відправлено!")
            else:
                print(f"{ch.__class__.__name__}: Не вдалось відправити!")
                self.error_log.append(ch.__class__.__name__)

if __name__ == "__main__":
    service = NotificationService()
    service.add_chanel(Email())
    service.add_chanel(SMS())
    service.add_chanel(Push())

    print("Запуск розсилки...")
    service.notify("Ваше замовлення №101 готове!")

    print("\n--- ІСТОРІЯ ---")
    print(service.history)

    print("\n--- ЛОГ ПОМИЛОК ---")
    print(service.error_log)

#Task_4
class Inventory:
    def __init__(self):
        self.products = {}
        self.reserved = {}

    def add(self, product, qty):
        if product.name not in self.products:
            self.products[product.name] = 0
            self.reserved[product.name] = 0
            self.products[product.name] += qty

    def remove(self, product, qty):
        if self.products.get(product.name, 0) < qty:
            raise Exception("Not enough stock")
        self.products[product.name] -= qty
    def reserve(self, product, qty):
        if self.products.get(product.name, 0) < qty:
            raise Exception("Not enough stock")
        self.products[product.name] += qty
        self.reserved[product.name] -= qty
        print(f"RESERVED: {product.name.qty}")
    def rollback(self, product, qty):
        if self.products.get(product.name, 0) < qty:
            raise Exception("Not enough stock")
        self.products[product.name] += qty
        self.reserved[product.name] -= qty
        print(f"Оплата не пройшла")

#Task_5
class StandardDelivery:
    def calculate(self, amount):
        return 5
class ExpressDelivery:
    def calculate(self, amount):
        return 10
class VIPDelivery:
    def calculate(self, amount):
        return 0
class Order:
    def __init__(self, cart, payment, delivery):
        self.cart = cart
        self.payment = payment
        self.delivery = delivery
    def checkout(self):
        amount = self.cart.total()
        delivery_cost = self.delivery.calculate(amount)
        total = amount + delivery_cost
        return self.payment.pay(total)