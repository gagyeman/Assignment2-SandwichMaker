import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()




def main():
    is_on = True

    while is_on:
        choice = input("What would you like? (small/medium/large/off/report): ").lower()

        if choice == "off":
            is_on = False
        elif choice == "report":
            # Display current resources
            for item, amount in sandwich_maker_instance.machine_resources.items():
                print(f"{item.capitalize()}: {amount}")
        elif choice in recipes:
            sandwich = recipes[choice]
            # 1. Check if there are enough resources
            if sandwich_maker_instance.check_resources(sandwich["ingredients"]):
                # 2. Process coins
                coins = cashier_instance.process_coins()
                # 3. Check if transaction is successful
                if cashier_instance.transaction_result(coins, sandwich["cost"]):
                    # 4. Make the sandwich
                    sandwich_maker_instance.make_sandwich(choice, sandwich["ingredients"])
        else:
            print("Invalid selection. Please try again.")

if __name__=="__main__":
    main()