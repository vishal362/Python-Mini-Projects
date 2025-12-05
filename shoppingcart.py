items = input("Enter the item you want to buy: ")
price = float (input("Enter the price: "))
quantity = int (input ("Enter the quantity: "))

total = price*quantity
print (f"you have bought {quantity} {items}")
print (f"your total is  {total}")