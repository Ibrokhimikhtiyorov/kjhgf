class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} | {self.phone}"


class Product:
    def __init__(self, title, price, amount):
        self.title = title
        self.price = price
        self.amount = amount  # ombordagi soni

    def __str__(self):
        holat = "Bor" if self.amount > 0 else "Tugagan"
        return f"{self.title} | {self.price} so'm | {self.amount} dona | {holat}"


class Order:
    def __init__(self, customer_id, product_id, quantity):
        self.customer_id = customer_id
        self.product_id = product_id
        self.quantity = quantity

    def __str__(self):
        return f"Customer:{self.customer_id} -> Product:{self.product_id} | {self.quantity} dona"


class Shop:
    def __init__(self, title):
        self.title = title
        self.customers = []
        self.products = []
        self.orders = []

    def add_customer(self, customer: Customer):
        self.customers.append(customer)
        print("Mijoz qo'shildi!")

    def add_product(self, product: Product):
        self.products.append(product)
        print("Mahsulot qo'shildi!")

    def buy_product(self, customer_index, product_index, quantity):

        product = self.products[product_index]

        if product.amount < quantity:
            print("Omborda yetarli mahsulot yo'q!")
            return

        product.amount -= quantity

        order = Order(customer_index, product_index, quantity)
        self.orders.append(order)

        print("Mahsulot muvaffaqiyatli sotildi!")

    def show_products(self):
        print("\n--- Mahsulotlar ro'yhati ---")
        for i, p in enumerate(self.products):
            print(i, p)

    def show_customers(self):
        print("\n--- Mijozlar ro'yhati ---")
        for i, c in enumerate(self.customers):
            print(i, c)

    def show_orders(self):
        print("\n--- Buyurtmalar ---")
        for i, o in enumerate(self.orders):
            print(i, o)


def shop_manager(s: Shop):
    while True:
        print(f"\n------ {s.title} SHOP MANAGER ------")
        print("1. Mijoz qo'shish")
        print("2. Mahsulot qo'shish")
        print("3. Mahsulot sotish")
        print("4. Mijozlar ro'yhati")
        print("5. Mahsulotlar ro'yhati")
        print("6. Buyurtmalar ro'yhati")
        print("0. Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            name = input("Ism: ")
            phone = input("Telefon: ")
            s.add_customer(Customer(name, phone))

        elif choice == "2":
            title = input("Mahsulot nomi: ")
            price = int(input("Narxi: "))
            amount = int(input("Soni: "))
            s.add_product(Product(title, price, amount))

        elif choice == "3":
            s.show_customers()
            customer_id = int(input("Mijoz ID: "))

            s.show_products()
            product_id = int(input("Mahsulot ID: "))

            quantity = int(input("Miqdori: "))

            s.buy_product(customer_id, product_id, quantity)

        elif choice == "4":
            s.show_customers()

        elif choice == "5":
            s.show_products()

        elif choice == "6":
            s.show_orders()

        elif choice == "0":
            print("Dastur tugadi.")
            break

        else:
            print("Noto'g'ri tanlov!")
