import pytest
from lib.customer import Customer
from lib.coffee import Coffee
from lib.order import Order

def test_coffee_orders_and_customers():
    customer = Customer("Alice")
    coffee = Coffee("Latte")
    order = Order(customer, coffee, 5)
    assert order in coffee.orders()
    assert customer in coffee.customers()
    assert coffee.average_price() == 5
    assert coffee.most_aficionado() is customer
