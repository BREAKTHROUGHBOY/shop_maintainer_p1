class Item:
    def __init__(self, name, qty, price):
        self.name = name
        self.qty = qty
        self.price = price


class Shop:
    def __init__(self):
        self.items = []
        self.record_book = []

    def add_items(self, name, qty, price):
        if qty <= 0:
            print(f"Quantity can't be {qty} reassigning as 10")
            qty = 10
        if price <= 0:
            print(f"Price can't be {price} reassigning as 100")
            price = 100
        self.items.append(Item(name, qty, price))
        self.record_book.append(f"+++ Item: {name} | Qunatity: {qty} | Price: {price}")
        print("Mission Successful.")

    def remove_item(self, name):
        for i in self.items:
            if i.name.lower() == name.lower():
                self.items.remove(i)
                self.record_book.append(f"--- Item: {i.name} | Qunatity: {i.qty} | Price: {i.price}")
                print("Mission Successsful.")
                return
        print(f"No Item named {name} was found !")

            
    def buy_item(self, name, qty):
        for i in self.items:
            if i.name.lower() == name.lower() and i.qty >= qty:
                i.qty - qty
                self.record_book.append(f"$$$ Item: {i.name} | Qunatity: {i.qty-qty} | Price: {i.price}")
                print(f"$$$ Bill : ${i.price * qty}")
                print(f"Item : {name} Sold !!!")
                return
        print(f"No Item named {name} was found !")

    def view_records(self):
        for i in self.record_book:
            print(i)

shop = Shop()
shop.add_items("Soap", 30, 15)
shop.add_items("chocklates", 50, 10)
print(shop.view_records())
shop.buy_item("Soap", 10)
print(shop.view_records())
shop.remove_item("Soap")
print(shop.view_records())
shop.buy_item("Soap", 10)