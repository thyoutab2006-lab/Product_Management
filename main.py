class Product:
   def __init__(self, name, price, stock):
     self.name = name
     self.price = price
     self.stock = stock
     self.sales_history = []

   def sell(self, quantity):
      if quantity <= self.stock:
            self.stock = self.stock - quantity
            self.sales_history.append(quantity)
            print("Sale successful!")
      else:
            print("Not enough stock!")

   def total_sold(self):
        return sum(self.sales_history)

   def __str__(self):
        return f"Product: {self.name}, Price: {self.price},Stock: {self.stock}, Total Sold:{self.total_sold()}"

   def __add__(self, other):
       return self.stock + other.stock

product1 = Product("Laptop", 50000000, 10)
product2 = Product("Phone", 20000000, 15)

product1.sell(3)
product2.sell(5)

print(product1)
print(product2)

print("Total sold for Laptop:", product1.total_sold())
print("Total sold for Phone:", product2.total_sold())

print("Total stock:", product1 + product2)
   