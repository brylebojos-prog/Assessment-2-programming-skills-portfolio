import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    engine.say(text)
    engine.runAndWait()

vending_machine = {
    "Hot": {
        "A1": {"name": "Coffee", "price": 4.0, "stock": 5},
        "A2": {"name": "Tea", "price": 3.5, "stock": 5},
        "A3": {"name": "Hot Chocolate", "price": 4.5, "stock": 5}
    },
    "Cold": {
        "B1": {"name": "Water", "price": 2.0, "stock": 8},
        "B2": {"name": "Cola", "price": 3.0, "stock": 6},
        "B3": {"name": "Orange Juice", "price": 3.5, "stock": 6}
    },
    "Snack": {
        "C1": {"name": "Chips", "price": 2.5, "stock": 7},
        "C2": {"name": "Chocolate Bar", "price": 3.5, "stock": 6},
        "C3": {"name": "Biscuits", "price": 2.0, "stock": 6}
    }
}

def show_menu():
    print("\n====== VENDING MACHINE MENU ======")
    for category, items in vending_machine.items():
        print(f"\n{category}")
        for code, item in items.items():
            print(f"{code} - {item['name']} | AED {item['price']} | Stock: {item['stock']}")

def find_item(code):
    for category in vending_machine.values():
        if code in category:
            return category[code]
    return None

def main():
    speak("Welcome to the vending machine")
    print("Welcome to the Vending Machine")

    while True:
        show_menu()
        choice = input("\nEnter item code or type Exit to quit: ").upper()

        if choice == "Exit ":
            speak("Thank you for using the vending machine")
            print("Thank you for using the vending machine")
            break

        item = find_item(choice)

        if item is None:
            print("Invalid code. Please try again.")
            speak("Invalid code")
            continue

        if item["stock"] == 0:
            print("This item is out of stock.")
            speak("Item out of stock")
            continue

        try:
            money = float(input(f"Insert money (AED {item['price']}): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if money < item["price"]:
            print("Not enough money. Transaction cancelled.")
            speak("Not enough money")
            continue

        change = money - item["price"]
        item["stock"] -= 1

        print(f"\nDispensing {item['name']}...")
        print(f"Your change is AED {change:.2f}")
        speak(f"Dispensing {item['name']}. Enjoy")

        again = input("\nWould you like to buy another item? (yes/no): ").lower()
        if again != "yes":
            print("Goodbye")
            speak("Goodbye")
            break

main()
