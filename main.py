class User:
    def __init__(self, name, phone, seria, age):
        self.name = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.is_active = True

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.seria} | {self.age}"


class Car:
    def __init__(self, model, brand, year, seria):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True

    def __str__(self):
        holat = "Bo'sh" if self.is_active else "Band"
        return f"{self.brand} {self.model} | {self.year} | {self.seria} | {holat}"


class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True

    def __str__(self):
        return f"USER:{self.user_id} -> CAR:{self.car_id} | {self.date_start} - {self.date_end}"


class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []


    def add_user(self, user: User):
        self.users.append(user)
        print("User qo'shildi!")


    def add_car(self, car: Car):
        self.cars.append(car)
        print("Mashina qo'shildi!")


    def rent_car(self, user_index, car_index, date_start, date_end):
        car = self.cars[car_index]
        if not car.is_active:
            print("Bu mashina band!")
            return

        car.is_active = False
        order = Order(user_index, car_index, date_start, date_end)
        self.orders.append(order)
        print("Mashina muvaffaqiyatli band qilindi!")

    def show_cars(self):
        print("\n--- Mashinalar ro'yhati ---")
        for i, car in enumerate(self.cars):
            print(i, car)

    def show_users(self):
        print("\n--- Userlar ro'yhati ---")
        for i, u in enumerate(self.users):
            print(i, u)


    def show_orders(self):
        print("\n--- Band qilingan mashinalar ---")
        for i, o in enumerate(self.orders):
            print(i, o)




def park_manager(p: Park):
    while True:
        print(f"\n------ {p.title} PARK MANAGER ------")
        print("1. User qo'shish")
        print("2. Mashina qo'shish")
        print("3. Mashina band qilish")
        print("4. Userlar ro'yhati")
        print("5. Mashinalar ro'yhati")
        print("6. Band qilingan mashinalar")
        print("0. Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            name = input("Ism: ")
            phone = input("Telefon: ")
            seria = input("Passport seria: ")
            age = input("Yosh: ")
            p.add_user(User(name, phone, seria, age))

        elif choice == "2":
            brand = input("Brand: ")
            model = input("Model: ")
            year = input("Yil: ")
            seria = input("Nomer: ")
            p.add_car(Car(model, brand, year, seria))

        elif choice == "3":
            p.show_users()
            user_id = int(input("User ID: "))
            p.show_cars()
            car_id = int(input("Car ID: "))
            date_start = input("Boshlanish sana: ")
            date_end = input("Tugash sana: ")
            p.rent_car(user_id, car_id, date_start, date_end)

        elif choice == "4":
            p.show_users()

        elif choice == "5":
            p.show_cars()

        elif choice == "6":
            p.show_orders()

        elif choice == "0":
            print("Dastur tugadi.")
            break

        else:
            print("Noto'g'ri tanlov!")
