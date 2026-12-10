
from datetime import datetime
import json

try:
    from .Setting_management import load_settings
except ImportError:
    from Setting_management import load_settings


STATUS_FLOW = ("Pending", "Washing", "Ready", "Completed")


class Order:
    def __init__(
        self,
        order_id,
        customer_id,
        weight_kg,
        services,
        status="Pending",
        date=None,
        prices=None
    ):
        self._order_id = order_id
        self._customer_id = customer_id
        self._weight_kg = float(weight_kg)
        self._services = list(services)
        self._status = status

        if date is None:
            self._date = datetime.now().strftime("%Y-%m-%d")
        else:
            self._date = date

        # Save a separate copy of the prices for this order
        if prices is None:
            prices = load_settings()

        self._service_prices = {
            service: float(prices[service])
            for service in self._services
        }

    def get_order_id(self):
        return self._order_id

    def get_customer_id(self):
        return self._customer_id

    def get_weight_kg(self):
        return self._weight_kg

    def get_services(self):
        return list(self._services)

    def get_status(self):
        return self._status

    def get_date(self):
        return self._date

    def get_order_type(self):
        return "Standard"

    def get_express_fee(self):
        return 0.0

    def set_status(self, new_status):
        if new_status not in STATUS_FLOW:
            return False

        self._status = new_status
        return True

    def get_cost_breakdown(self, prices=None):
        breakdown = []

        # Use this order's saved prices
        for service in self._services:
            rate = self._service_prices.get(service, 0.0)
            subtotal = rate * self._weight_kg

            label = (
                f"{service} "
                f"({self._weight_kg:.1f} kg x RM {rate:.2f})"
            )

            breakdown.append((label, subtotal))

        return breakdown

    def get_total(self, prices=None):
        total = 0.0

        for service in self._services:
            total += self._service_prices.get(service, 0.0)

        return total * self._weight_kg

    def to_dict(self):
        return {
            "order_type": "Standard",
            "order_id": self._order_id,
            "customer_id": self._customer_id,
            "weight_kg": self._weight_kg,
            "services": "|".join(self._services),
            "status": self._status,
            "date": self._date,
            "express_fee": 0.0,
            "service_prices": json.dumps(self._service_prices)
        }

    @classmethod#是一个类方法，cls是类本身，而不是实例对象。它可以通过类名直接调用，而不需要创建实例对象。它通常用于定义与类相关的操作，而不是与特定实例相关的操作。
    def from_dict(cls, data):
        raw_services = data.get("services", "")

        if isinstance(raw_services, str):
            services = [
                s.strip()
                for s in raw_services.split("|")
                if s.strip()
            ]
        else:
            services = list(raw_services)

        weight_kg = float(data["weight_kg"])
        order_type = data.get("order_type", "Standard")
        status = data.get("status", "Pending")
        date = data.get("date") or None

        # Restore the saved prices from CSV
        raw_prices = data.get("service_prices", "")

        if raw_prices:
            prices = json.loads(raw_prices)
        else:
            # Compatibility with older orders
            prices = None

        if order_type == "Express":
            express_fee = data.get("express_fee")

            if express_fee in (None, ""):
                express_fee = None
            else:
                express_fee = float(express_fee)

            return ExpressOrder(
                data["order_id"],
                data["customer_id"],
                weight_kg,
                services,
                express_fee=express_fee,
                status=status,
                date=date,
                prices=prices
            )

        return cls(
            data["order_id"],
            data["customer_id"],
            weight_kg,
            services,
            status=status,
            date=date,
            prices=prices
        )


class ExpressOrder(Order):#是一个子类，继承了Order类的所有属性和方法，并且可以添加自己的属性和方法。它表示一种特殊类型的订单，即加急订单。
    def __init__(
        self,
        order_id,
        customer_id,
        weight_kg,
        services,
        express_fee=None,
        status="Pending",
        date=None,
        prices=None
    ):
        super().__init__(
            order_id,
            customer_id,
            weight_kg,
            services,
            status,
            date,
            prices
        )

        if express_fee is None:
            current_settings = load_settings()
            express_fee = current_settings["Express Fee"]

        self._express_fee = float(express_fee)

    def get_order_type(self):
        return "Express"

    def get_express_fee(self):
        return self._express_fee

    def get_cost_breakdown(self, prices=None):
        breakdown = super().get_cost_breakdown()
        breakdown.append(("Express Service Fee", self._express_fee))
        return breakdown

    def get_total(self, prices=None):
        base = super().get_total()
        return base + self._express_fee

    def to_dict(self):
        data = super().to_dict()
        data["order_type"] = "Express"
        data["express_fee"] = self._express_fee
        return data


class OrderManagement:#is a class that manages a collection of orders. It provides methods to add, retrieve, and delete orders, as well as to search for orders by customer ID or status.
    def __init__(self):
        self._orders = []

    def add_order(self, order):
        self._orders.append(order)

    def clear(self):
        self._orders.clear()

    def get_all(self):
        return self._orders

    def find_by_id(self, order_id):
        for order in self._orders:
            if order.get_order_id() == order_id:
                return order
        return None

    def find_by_customer_id(self, customer_id):
        result = []

        for order in self._orders:
            if order.get_customer_id() == customer_id:
                result.append(order)

        return result

    def find_by_status(self, status):
        result = []

        for order in self._orders:
            if order.get_status() == status:
                result.append(order)

        return result

    def delete_order(self, order_id):
        order = self.find_by_id(order_id)

        if order is None:
            return False

        self._orders.remove(order)
        return True
