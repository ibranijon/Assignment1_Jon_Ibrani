print("Vending Machine Catologue")
print("1. Coffee can\n2. Chocolate bar\n3. Potato chips\n4. Soda bottle\n5. Pack of gum")
product = int(input("Select one of the articels from 1 to 5:\t"))

if product == 1:
    print("You selected Coffee can. Thank you for your purchase!")
elif product == 2:
    print("You selected Chocolate bar. Thank you for your purchase!")
elif product == 3:
    print("You selected Potato chips. Thank you for your purchase!")
elif product == 4:
    print("You selected Soda bottle. Thank you for your purchase!")
elif product == 5:
    print("You selected Pack of gum. Thank you for your purchase!")
else:
    print("Invalid input. Please select a number from 1 to 5.")
print("Goodbye and come again!")