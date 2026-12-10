import csv
import os
from datetime import datetime

PAYMENT_METHODS = ["Cash", "Card", "E-Wallet (TnG)"]
PAYMENTS_FILE = "payments.csv"
FIELDNAMES = ["order_id", "amount_due", "amount_paid", "change", "method", "paid_at"]


def process_payment(order_id: str, amount_due: float, amount_paid: float, method: str) -> dict:
    if is_paid(order_id):
        raise ValueError(f"Order {order_id} has already been paid.")
    
    """校验收款金额、计算找零并写入 payments.csv。"""
    if method not in PAYMENT_METHODS:
        raise ValueError(f"Unsupported payment method: {method}")
    if amount_due < 0:
        raise ValueError("Amount due cannot be negative.")

    # 非现金方式（刷卡/电子钱包）默认实付等于应付，不需要找零
    if method != "Cash":
        amount_paid = amount_due

    if amount_paid < amount_due:
        short = amount_due - amount_paid
        raise ValueError(f"Insufficient amount.Remain balance RM {short:.2f}.")

    record = {
        "order_id": order_id,
        "amount_due": f"{amount_due:.2f}",
        "amount_paid": f"{amount_paid:.2f}",
        "change": f"{amount_paid - amount_due:.2f}",
        "method": method,
        "paid_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    save_payment(record)
    return record


def save_payment(record: dict) -> None:
    folder = os.path.dirname(PAYMENTS_FILE)
    if folder:
        os.makedirs(folder, exist_ok=True)

    file_exists = os.path.isfile(PAYMENTS_FILE) and os.path.getsize(PAYMENTS_FILE) > 0
    with open(PAYMENTS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)


def load_payments() -> dict:
    """返回 {order_id: payment_record} 字典，方便快速查某一单付过钱没。"""
    if not os.path.isfile(PAYMENTS_FILE):
        return {}
    payments = {}
    with open(PAYMENTS_FILE, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            payments[row["order_id"]] = row
    return payments


def is_paid(order_id: str) -> bool:
    return order_id in load_payments()

if __name__ == "__main__":
    # 快速自测（测完删掉 Data/payments.csv 里的测试行即可）
    res = process_payment("O001", 28.00, 50.00, "Cash")
    print("Payment recorded:", res)
    print("Is O001 paid?", is_paid("O001"))