class InvalidSizeError(Exception):
    pass


class InvalidToppingError(Exception):
    pass


class InvalidCheeseError(Exception):
    pass


class Pizza:
    SIZE_PRICES = {"small": 50, "medium": 100, "large": 200}
    REGULAR_TOPPINGS = {"corn", "tomato", "onion", "capsicum"}
    EXOTIC_TOPPINGS = {"mushroom", "olives", "broccoli"}
    AVAILABLE_TOPPINGS = REGULAR_TOPPINGS | EXOTIC_TOPPINGS
    AVAILABLE_CHEESES = {"mozzarella", "feta", "cheddar"}

    def __init__(self, size, toppings, cheese):
        if not isinstance(size, str):
            raise InvalidSizeError("Size must be a single value: small, medium, or large.")
        size_clean = size.strip().lower()
        if size_clean not in self.SIZE_PRICES:
            raise InvalidSizeError(f"Invalid size '{size}'. Choose from: small, medium, large.")

        if isinstance(toppings, str):
            toppings = [toppings]
        if isinstance(cheese, str):
            cheese = [cheese]

        validated_toppings = []
        for t in toppings:
            t_clean = t.strip().lower()
            if t_clean not in self.AVAILABLE_TOPPINGS:
                raise InvalidToppingError(
                    f"Topping '{t}' is not available. Choose from: {sorted(self.AVAILABLE_TOPPINGS)}"
                )
            validated_toppings.append(t_clean)

        validated_cheeses = []
        for c in cheese:
            c_clean = c.strip().lower()
            if c_clean not in self.AVAILABLE_CHEESES:
                raise InvalidCheeseError(
                    f"Cheese '{c}' is not available. Choose from: {sorted(self.AVAILABLE_CHEESES)}"
                )
            validated_cheeses.append(c_clean)

        self.size = size_clean
        self.toppings = validated_toppings
        self.cheese = validated_cheeses

    def price(self):
        total = self.SIZE_PRICES[self.size]
        for t in self.toppings:
            total += 50 if t in self.EXOTIC_TOPPINGS else 20
        total += 50 * len(self.cheese)
        return total


class Order:
    def __init__(self, name, customerid):
        self.name = name
        self.customerid = customerid
        self.pizzas = []

    def order(self, *pizzas):
        if pizzas:
            for pizza in pizzas:
                if not isinstance(pizza, Pizza):
                    raise TypeError("All items must be Pizza objects.")
                self.pizzas.append(pizza)
            return

        count = int(input("How many pizzas would you like to order? "))
        for i in range(1, count + 1):
            print(f"\n--- Pizza {i} ---")
            size = input("Enter size (small / medium / large): ")
            toppings_input = input(
                "Enter toppings comma-separated (corn, tomato, onion, capsicum, mushroom, olives, broccoli): "
            )
            cheese_input = input(
                "Enter cheese comma-separated (mozzarella, feta, cheddar): "
            )
            toppings = [t.strip() for t in toppings_input.split(",") if t.strip()]
            cheeses = [c.strip() for c in cheese_input.split(",") if c.strip()]
            pizza = Pizza(size, toppings, cheeses)
            self.pizzas.append(pizza)

    def bill(self):
        print("=" * 45)
        print("             OLLY'S PIZZAS BILL")
        print("=" * 45)
        print(f"Customer Name : {self.name}")
        print(f"Customer ID   : {self.customerid}")
        print("-" * 45)

        total_cost = 0
        for idx, pizza in enumerate(self.pizzas, start=1):
            pizza_cost = pizza.price()
            total_cost += pizza_cost
            toppings_str = ", ".join(pizza.toppings) if pizza.toppings else "None"
            cheese_str = ", ".join(pizza.cheese) if pizza.cheese else "None"
            print(f"Pizza {idx}: Size={pizza.size} | Toppings=[{toppings_str}] | Cheese=[{cheese_str}] | Price=Rs. {pizza_cost}")

        print("-" * 45)
        print(f"Total Cost: Rs. {total_cost}")
        print("=" * 45)
        return total_cost


# Creating objects and testing output
# (You can also call customer_order.order() with no arguments for interactive input.)
p1 = Pizza("medium", ["corn", "onion", "olives"], ["mozzarella"])
p2 = Pizza("large", ["broccoli", "mushroom", "capsicum"], ["feta", "cheddar"])

customer_order = Order("Raj", 101)
customer_order.order(p1, p2)
customer_order.bill()

# Testing custom exceptions
try:
    bad_topping_pizza = Pizza("small", ["pineapple"], ["mozzarella"])
except InvalidToppingError as e:
    print("Custom Exception Caught:", e)

try:
    bad_cheese_pizza = Pizza("small", ["tomato"], ["parmesan"])
except InvalidCheeseError as e:
    print("Custom Exception Caught:", e)