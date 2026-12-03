def get_discount_rate(subtotal: float) -> float:
    """Return tiered discount rate based on cart subtotal."""
    if subtotal >= 5000:
        return 0.20
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    return 0.00


def calculate_bill(items: list[tuple[str, float, int]]) -> dict[str, float]:
    """Compute subtotal, discount, taxable amount, 18% GST, and final payable bill."""
    subtotal = sum(price * qty for _, price, qty in items)
    rate = get_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = taxable * 0.18
    final_total = taxable + gst
    return {
        "subtotal": subtotal,
        "rate": rate,
        "discount": discount,
        "taxable": taxable,
        "gst": gst,
        "final_total": final_total,
    }


def run_shopping_cart() -> None:
    print("=== SAKEC Shopping Cart Billing System ===")
    n = int(input("Enter number of items: "))
    items = []

    for i in range(1, n + 1):
        print(f"Item {i}:")
        name = input("  Product Name: ").strip()
        price = float(input("  Unit Price (INR): "))
        qty = int(input("  Quantity: "))
        items.append((name, price, qty))

    bill = calculate_bill(items)
    print(f"Subtotal:             INR {bill['subtotal']:8.2f}")
    print(f"Discount ({int(bill['rate'] * 100)}%):       -INR {bill['discount']:8.2f}")
    print(f"Taxable Amount:       INR {bill['taxable']:8.2f}")
    print(f"GST (18%):           +INR {bill['gst']:8.2f}")
    print(f"FINAL PAYABLE BILL:   INR {bill['final_total']:8.2f}")


if __name__ == "__main__":
    run_shopping_cart()