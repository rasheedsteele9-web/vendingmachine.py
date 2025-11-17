class Beverage:
    """Represents a single beverage in the vending machine."""

    def __init__(self, name, price, quantity):
        self._name = name
        self._price = price
        self._quantity = quantity

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_quantity(self):
        return self._quantity

    def is_available(self):
        """Return True if at least one beverage is available."""
        return self._quantity > 0

    def vend_one(self):
        """Reduce the quantity by 1 if possible."""
        if self._quantity > 0:
            self._quantity -= 1
            return True
        else:
            return False


class VendingMachine:
    """Represents the vending machine that holds beverages."""

    def __init__(self):
        # List to store Beverage objects
        self._beverages = []

    def add_beverage(self, beverage):
        """Add a beverage object to the machine."""
        self._beverages.append(beverage)

    def display_menu(self):
        """Display all beverages and their prices or SOLD OUT status."""
        print("\n===== Welcome to the Python Vending Machine =====")
        print("Please select a beverage:")
        for index, beverage in enumerate(self._beverages, start=1):
            if beverage.is_available():
                status = f"${beverage.get_price():.2f}"
            else:
                status = "SOLD OUT"
            print(f"{index}. {beverage.get_name():15} - {status}")
        print("=================================================\n")

    def get_selection(self):
        """
        Ask the user to select a beverage by number.
        Keeps asking until a valid, in-stock choice is made.
        """
        while True:
            choice_str = input(f"Enter the number of your choice (1-{len(self._beverages)}): ")

            if not choice_str.isdigit():
                print("Invalid input. Please enter a number.\n")
                continue

            choice = int(choice_str)

            if 1 <= choice <= len(self._beverages):
                beverage = self._beverages[choice - 1]
                if beverage.is_available():
                    return beverage
                else:
                    print("Sorry, that beverage is SOLD OUT. Please choose another.\n")
            else:
                print("That choice is not on the menu. Try again.\n")

    def collect_money(self, beverage):
        """
        Collect money from the user until it is enough to pay for the beverage.
        Returns the change to give back to the user.
        """
        price = beverage.get_price()
        total_inserted = 0.0

        while total_inserted < price:
            print(f"Price: ${price:.2f} | Inserted so far: ${total_inserted:.2f}")
            amount_str = input("Insert money (for example 1, 0.5, 0.25): ")

            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("Please insert a positive amount.\n")
                    continue
                total_inserted += amount
            except ValueError:
                print("That is not a valid amount. Please try again.\n")

        change = total_inserted - price
        return change

    def vend(self, beverage, change):
        """
        Vend the selected beverage and show a message.
        Also show the change if there is any.
        """
        beverage.vend_one()
        print(f"\nVending your {beverage.get_name()}... Enjoy!")
        if change > 0:
            print(f"Don't forget your change: ${change:.2f}")
        print()

    def run(self):
        """Main loop: the vending machine never stops running."""
        while True:
            self.display_menu()
            selected_beverage = self.get_selection()
            customer_change = self.collect_money(selected_beverage)
            self.vend(selected_beverage, customer_change)


def main():
    # Create a vending machine object
    machine = VendingMachine()

    # Add 6 different beverages to the vending machine
    # name, price, quantity
    machine.add_beverage(Beverage("Cola",            1.50, 5))
    machine.add_beverage(Beverage("Diet Cola",       1.50, 5))
    machine.add_beverage(Beverage("Lemon-Lime Soda", 1.25, 5))
    machine.add_beverage(Beverage("Bottled Water",   1.00, 5))
    machine.add_beverage(Beverage("Iced Tea",        1.75, 5))
    machine.add_beverage(Beverage("Energy Drink",    2.00, 5))

    # Start the vending machine
    machine.run()


if __name__ == "__main__":
    main()