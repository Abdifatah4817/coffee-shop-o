from lib.customer import Customer
from lib.coffee import Coffee
from lib.order import Order

def run_demo():
    print("=== Coffee Shop Demo ===")
    alice = Customer("Alice")
    bob = Customer("Bob")

    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    alice.create_order(latte, 5)
    alice.create_order(mocha, 6)
    bob.create_order(latte, 5.5)

    for customer in [alice, bob]:
        print(f"{customer.name} ordered:")
        for order in customer.orders():
            print(f"  - {order.coffee.name} for ${order.price}")

    for coffee in [latte, mocha]:
        print(f"{coffee.name} orders: {len(coffee.orders())}")
        print(f"Average price: ${coffee.average_price():.2f}")
        most = coffee.most_aficionado()
        if most:
            print(f"Most aficionado: {most.name}")

if __name__ == "__main__":
    run_demo()
