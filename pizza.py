class InvalidToppingError(Exception):
    pass


class InvalidCheeseError(Exception):
    pass


class Pizza:
    VALID_TOPPINGS = {
        "corn": 20,
        "tomato": 20,
        "onion": 20,
        "capsicum": 20,
        "mushroom": 50,
        "olives": 50,
        "broccoli": 50,
    }
    VALID_CHEESE = ["mozzarella", "feta", "cheddar"]
    SIZE_PRICES = {"small": 50, "medium": 100, "large": 200}

    def __init__(self, size, toppings, cheese):
        size = size.lower()
        if size not in self.SIZE_PRICES:
            raise ValueError("Invalid size. Choose small, medium, or large.")

        for topping in toppings:
            if topping.lower() not in self.VALID_TOPPINGS:
                raise InvalidToppingError(f"Topping '{topping}' is not available.")

        for ch in cheese:
            if ch.lower() not in self.VALID_CHEESE:
                raise InvalidCheeseError(f"Cheese '{ch}' is not available.")

        self.size = size
        self.toppings = [t.lower() for t in toppings]
        self.cheese = [c.lower() for c in cheese]

    def price(self):
        cost = self.SIZE_PRICES[self.size]
        for topping in self.toppings:
            cost += self.VALID_TOPPINGS[topping]
        cost += 50 * len(self.cheese)
        return cost


class Order:
    def __init__(self, name, customerid):
        self.name = name
        self.customerid = customerid
        self.pizzas = []

    def order(self, n):
        self.pizzas = []
        for pizza_num in range(1, n + 1):
            print(f"\nCustomize Pizza {pizza_num}")
            size = input("Select size (small/medium/large): ").strip()

            t_count = int(input("How many toppings: "))
            toppings = []
            for _ in range(t_count):
                toppings.append(
                    input("Enter topping (corn, tomato, onion, capsicum, mushroom, olives, broccoli): ").strip()
                )

            c_count = int(input("How many types of cheese: "))
            cheese = []
            for _ in range(c_count):
                cheese.append(
                    input("Enter cheese (mozzarella, feta, cheddar): ").strip()
                )

            pizza = Pizza(size, toppings, cheese)
            self.pizzas.append(pizza)

    def bill(self):
        print(f"\n--- Bill for {self.name} (ID: {self.customerid}) ---")
        total = 0
        for idx, p in enumerate(self.pizzas, start=1):
            p_cost = p.price()
            total += p_cost
            print(f"Pizza {idx}: Size={p.size}, Toppings={p.toppings}, Cheese={p.cheese}, Price=Rs.{p_cost}")
        print(f"Total bill amount: Rs.{total}")

# Example usage

number = int(input("How many pizzas you want to order: "))
order1 = Order("RAJ", 1)
order1.order(number)
order1.bill()
