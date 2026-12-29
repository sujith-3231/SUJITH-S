
# Online Shopping Management System

products = {
    "Laptop": 45000,
    "Mobile": 15000,
    "Headphones": 2000,
    "Keyboard": 1000,
    "Mouse": 500
}

cart = {}

while True:
    print("\n===== ONLINE SHOPPING SYSTEM =====")
    print("1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Generate Bill")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Products:")
        for name, price in products.items():
            print(name, "- Rs.", price)

    elif choice == "2":
        name = input("Enter product name: ").title()

        if name in products:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                cart[name] = cart.get(name, 0) + quantity
                print("Product added to cart!")
            else:
                print("Enter a valid quantity!")
        else:
            print("Product not available!")

    elif choice == "3":
        print("\nYour Shopping Cart:")

        if not cart:
            print("Cart is empty.")
        else:
            for name, quantity in cart.items():
                print(name, "x", quantity,
                      "= Rs.", products[name] * quantity)

    elif choice == "4":
        total = 0

        print("\n===== SHOPPING BILL =====")

        for name, quantity in cart.items():
            amount = products[name] * quantity
            print(name, "x", quantity, "=", amount)
            total += amount

        print("-------------------------")
        print("Total Amount: Rs.", total)
        print("Thank you for shopping!")

        cart.clear()

    elif choice == "5":
        print("Thank you! Visit again.")
        break

    else:
        print("Invalid choice! Try again.")
