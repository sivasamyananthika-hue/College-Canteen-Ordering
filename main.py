
from datetime import datetime

class FoodItem:
    def __init__(self, code, name, category, price, availability):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.availability = availability


# READ MENU
menu = []

with open("menu.txt", "r") as f:
    m = f.readlines()
    for line in m:
        line = line.strip()
        data = line.split("|")
        data[3] = int(data[3])
        fi = FoodItem(data[0], data[1], data[2], data[3], data[4])
        menu.append(fi)


# DISPLAY MENU
def display():
    c = []
    for item in menu:
        c.append(item.category)
    c = set(c)

    print("\n======== College Canteen ==========")

    for g in c:
        print("\n", g)
        for item in menu:
            a = "Unavailable"
            if item.category == g:
                if item.availability == "Y":
                    a = "Available"
                print(f"{item.code} - {item.name} - Rs.{item.price} - {a}")


# SAVE MENU
def save_menu():
    with open("menu.txt", "w") as f:
        for item in menu:
            f.write(f"{item.code}|{item.name}|{item.category}|{item.price}|{item.availability}\n")


# ORDER STORAGE
orders = []
token = 0


# LOAD PREVIOUS ORDERS
def load_orders():
    global token

    try:
        with open("orders.txt", "r") as f:
            for line in f:
                data = line.strip().split("|")

                if len(data) != 7:
                    continue

                t = data[0]
                d = data[1]
                items = []
                
                for entry in data[2].split(","):
                    parts = entry.split(":")
                    code = parts[0]
                    qty = int(parts[1])

                    for food in menu:
                        if food.code == code:
                            items.append({
                                "food": food,
                                "quantity": qty
                            })
                            break

                orders.append({
                    "token": t,
                    "date": d,
                    "items": items,
                    "subtotal": float(data[3]),
                    "gst": float(data[4]),
                    "total": int(data[5]),
                    "status": data[6]
                })

                token = max(token, int(t[1:]))

    except FileNotFoundError:
        pass


# SAVE ORDERS
def save_orders():
    with open("orders.txt", "w") as f:
        for order in orders:

            items_data = []

            for item in order["items"]:
                items_data.append(
                    item["food"].code + ":" + str(item["quantity"])
                )

            items_string = ",".join(items_data)

            f.write(
                f'{order["token"]}|{order["date"]}|{items_string}|'
                f'{order["subtotal"]}|{order["gst"]}|'
                f'{order["total"]}|{order["status"]}\n'
            )


load_orders()


# TAKE ORDER
def take_order():
    global token

    order = []
    o = "Y"

    while o != "N":
        code = input("Enter food code: ")
        item = {}
        found = False

        for food in menu:
            if food.code == code:
                found = True
                a = food.availability
                n = food.name
                p = food.price
                break

        if found and a == "Y":
            print(n)
            print(f"Price: Rs.{p}")

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Please enter a valid quantity!")

            else:
                print(f"Total: Rs.{quantity*p}")
                item["food"] = food
                item["quantity"] = quantity
                order.append(item)

        elif found and a == "N":
            print("Sorry! This item is currently unavailable.")

        else:
            print("Invalid food code!")

        o = input("Do you want to add another item? (Y/N): ").upper()

    if len(order) == 0:
        print("No items ordered!")
        return

    # BILL CALCULATION
    print("\nYour order:")
    subtotal = 0

    for item in order:
        price = item["food"].price * item["quantity"]
        subtotal += price
        print(f'{item["food"].name} - {item["quantity"]} - Rs.{price:.2f}')

    gst = subtotal * 0.05
    total = round(subtotal + gst)

    # TOKEN GENERATION
    token += 1
    t = "T" + str(token).zfill(3)

    today = datetime.now().strftime("%d-%m-%Y")

    new_order = {
        "token": t,
        "date": today,
        "items": order,
        "subtotal": subtotal,
        "gst": gst,
        "total": total,
        "status": "PENDING"
    }

    orders.append(new_order)
    save_orders()

    # PRINT BILL
    print("\n========== BILL ==========")
    print("Token:", t)
    print(f"Subtotal: Rs.{subtotal:.2f}")
    print(f"GST 5%: Rs.{gst:.2f}")
    print(f"Total (rounded): Rs.{total}")
    print("==========================")


# CANCEL ORDER
def cancel_order():
    t = input("Enter token number: ").upper()

    for order in orders:
        if order["token"] == t:

            if order["status"] == "PENDING":
                order["status"] = "CANCELLED"
                save_orders()
                print("Order cancelled successfully!")

            else:
                print("Order cannot be cancelled!")

            return

    print("Invalid token number!")


# ADD MENU ITEM
def add_item():
    code = input("Enter food code: ")

    for item in menu:
        if item.code == code:
            print("Food code already exists!")
            return

    name = input("Enter food name: ")
    category = input("Enter category: ")
    price = int(input("Enter price: "))

    fi = FoodItem(code, name, category, price, "Y")
    menu.append(fi)

    save_menu()
    print("Item added successfully!")


# CHANGE PRICE
def change_price():
    code = input("Enter food code: ")

    for item in menu:
        if item.code == code:
            price = int(input("Enter new price: "))

            if price > 0:
                item.price = price
                save_menu()
                print("Price updated!")
            else:
                print("Invalid price!")

            return

    print("Invalid food code!")


# CHANGE AVAILABILITY
def change_availability():
    code = input("Enter food code: ")

    for item in menu:
        if item.code == code:
            a = input("Enter availability (Y/N): ").upper()

            if a == "Y" or a == "N":
                item.availability = a
                save_menu()
                print("Availability updated!")
            else:
                print("Invalid input!")

            return

    print("Invalid food code!")


# MARK ORDER AS SERVED
def mark_served():
    t = input("Enter token number: ").upper()

    for order in orders:
        if order["token"] == t:

            if order["status"] == "PENDING":
                order["status"] = "SERVED"
                save_orders()
                print("Order marked as served!")

            else:
                print("Order is already completed or cancelled!")

            return

    print("Invalid token number!")


# DAILY SALES REPORT
def sales_report():
    today = datetime.now().strftime("%d-%m-%Y")

    count = 0
    revenue = 0
    quantities = {}

    for order in orders:

        if order["date"] == today and order["status"] != "CANCELLED":

            count += 1
            revenue += order["total"]

            for item in order["items"]:
                name = item["food"].name
                qty = item["quantity"]

                if name not in quantities:
                    quantities[name] = 0

                quantities[name] += qty

    print("\n======= DAILY SALES REPORT =======")
    print("Date:", today)
    print("Number of orders:", count)

    print("\nQuantity sold:")

    for name, qty in quantities.items():
        print(name, "-", qty)

    print("\nTotal revenue: Rs.", revenue)

    if quantities:
        top = max(quantities, key=quantities.get)
        print("Top-selling item:", top)

    else:
        print("No sales today!")


# ADMIN MENU
def admin():
    while True:
        print("\n======= ADMIN OPTIONS =======")
        print("1. Add item")
        print("2. Change price")
        print("3. Change availability")
        print("4. Mark order as served")
        print("5. Daily sales report")
        print("6. Back")

        ch = input("Enter choice: ")

        if ch == "1":
            add_item()

        elif ch == "2":
            change_price()

        elif ch == "3":
            change_availability()

        elif ch == "4":
            mark_served()

        elif ch == "5":
            sales_report()

        elif ch == "6":
            break

        else:
            print("Invalid choice!")


# MAIN PROGRAM
while True:

    print("\n======= COLLEGE CANTEEN =======")
    print("1. Display menu")
    print("2. Take order")
    print("3. Cancel order")
    print("4. Admin")
    print("5. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        display()

    elif ch == "2":
        display()
        take_order()

    elif ch == "3":
        cancel_order()

    elif ch == "4":
        admin()

    elif ch == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
