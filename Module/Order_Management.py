from datetime import datetime

STATUS_FLOW = ("Pending", "Washing", "Ready", "Completed")

# 预设服务费率（单位：RM / kg），全项目统一从这里读取价格
SERVICE_PRICES = {
    "Wash": 5.0,
    "Dry": 3.0,
    "Iron": 4.0,
    "Dry Clean": 10.0,
}


class Order:
    def __init__(self, order_id, customer_id, weight_kg, services,
                 status="Pending", date=None):
        self._order_id = order_id
        self._customer_id = customer_id
        self._weight_kg = float(weight_kg)
        self._services = list(services)
        self._status = status

        if date is None:
            self._date = datetime.now().strftime("%Y-%m-%d")
        else:
            self._date = date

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
        """返回各项服务的费用明细列表: [(项目说明, 小计金额), ...]"""
        if prices is None:
            prices = SERVICE_PRICES

        breakdown = []
        for service in self._services:
            rate = prices.get(service, 0.0)
            subtotal = rate * self._weight_kg
            label = f"{service} ({self._weight_kg:.1f} kg x RM {rate:.2f})"
            breakdown.append((label, subtotal))
        return breakdown

    def get_total(self, prices=None):
        if prices is None:
            prices = SERVICE_PRICES

        total = 0.0
        for service in self._services:
            total += prices.get(service, 0.0)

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
        }

    @classmethod
    def from_dict(cls, data):
        """把 CSV 读出的字典还原成 Order 或 ExpressOrder 对象"""
        raw_services = data.get("services", [])
        if isinstance(raw_services, str):
            services = [s.strip() for s in raw_services.split("|") if s.strip()]
        else:
            services = list(raw_services)

        weight_kg = float(data["weight_kg"])
        order_type = data.get("order_type", "Standard")
        status = data.get("status", "Pending")
        date = data.get("date") or None

        if order_type == "Express":
            express_fee = float(data.get("express_fee", 10.0) or 10.0)
            return ExpressOrder(
                data["order_id"],
                data["customer_id"],
                weight_kg,
                services,
                express_fee=express_fee,
                status=status,
                date=date,
            )

        return cls(
            data["order_id"],
            data["customer_id"],
            weight_kg,
            services,
            status=status,
            date=date,
        )


class ExpressOrder(Order):
    def __init__(self, order_id, customer_id, weight_kg, services,
                 express_fee=10.0, status="Pending", date=None):
        super().__init__(
            order_id, customer_id, weight_kg,
            services, status, date
        )
        self._express_fee = float(express_fee)

    def get_order_type(self):
        return "Express"

    def get_express_fee(self):
        return self._express_fee

    def get_cost_breakdown(self, prices=None):
        breakdown = super().get_cost_breakdown(prices)
        breakdown.append(("Express Service Fee", self._express_fee))
        return breakdown

    def get_total(self, prices=None):
        base = super().get_total(prices)
        return base + self._express_fee

    def to_dict(self):
        data = super().to_dict()
        data["order_type"] = "Express"
        data["express_fee"] = self._express_fee
        return data


class OrderManagement:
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


