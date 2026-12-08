#GPT,Claude Teaching
from datetime import datetime

STATUS_FLOW = ("Pending", "Washing", "Ready", "Completed")


class Order:
    def __init__(self, order_id, customer_id, weight_kg, services,
                 status="Pending", date=None):

        self._order_id = order_id
        self._customer_id = customer_id#changed customer name to customer id,避免重复
        self._weight_kg = weight_kg
        self._services = services
        self._status = status

        if date is None:
            self._date = datetime.now().strftime("%Y-%m-%d")
        else:
            self._date = date

    def get_order_id(self):
        return self._order_id

    def get_customer_id(self):
        return self._customer_id

    def get_status(self):
        return self._status

    def set_status(self, new_status):
        if new_status not in STATUS_FLOW:
            return False

        self._status = new_status
        return True

    def get_total(self, prices):
        total = 0

        for service in self._services:
            total += prices[service]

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
            "express_fee": 0.0
        }


class OrderManagement:
    def __init__(self):
        self._orders = []

    def add_order(self, order):
        self._orders.append(order)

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


class ExpressOrder(Order):
    def __init__(self, order_id, customer_id, weight_kg, services,
                 express_fee=10.0, status="Pending", date=None):

        super().__init__(
            order_id, customer_id, weight_kg,
            services, status, date
        )

        self._express_fee = express_fee

    def get_total(self, prices):
        base = super().get_total(prices)
        return base + self._express_fee

    def to_dict(self):
        data = super().to_dict()
        data["order_type"] = "Express"
        data["express_fee"] = self._express_fee

        return data


if __name__ == "__main__":
    prices = {"Wash": 3, "Dry": 2}

    manager = OrderManagement()

    manager.add_order(
        Order("O001", "C001", 3.5, ["Wash", "Dry"])
    )

    manager.add_order(
        ExpressOrder("O002", "C002", 2.0, ["Wash"])
    )

    print(manager.find_by_id("O001").get_total(prices))
    print(manager.find_by_id("O002").get_total(prices))
    print(manager.find_by_customer_id("C001"))
    print(manager.delete_order("O001"))
