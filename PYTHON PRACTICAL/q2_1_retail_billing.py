# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Laptop",       "price": 45000.0, "stock": 5,  "category": "Electronics"},
    "P102": {"name": "Mouse",        "price": 499.0,   "stock": 50, "category": "Electronics"},
    "P103": {"name": "Notebook",     "price": 60.0,    "stock": 200, "category": "Stationery"},
    "P104": {"name": "Pen Pack",     "price": 120.0,   "stock": 100, "category": "Stationery"},
    "P105": {"name": "Water Bottle", "price": 350.0,   "stock": 40, "category": "Home"},
}
promo_categories = {"Stationery", "Home"}      # promotional categories
cart = []                                       # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<16}{'Price':>10}{'Stock':>8}  Category")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<16}{d['price']:>10.2f}{d['stock']:>8}  {d['category']}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available stock: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    print("\n" + "=" * 50)
    print("               INVOICE")
    print("Date:", datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 50)
    print(f"{'Item':<18}{'Qty':>5}{'Price':>12}{'Total':>14}")
    subtotal = 0
    purchased_categories = set()
    for code, qty in cart:
        d = inventory[code]
        print(bu.format_line(d["name"], d["price"], qty))
        subtotal += bu.line_total(d["price"], qty)
        purchased_categories.add(d["category"])
    rate = bu.tiered_discount(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = subtotal - discount
    gst = bu.apply_gst(taxable)
    grand = math.ceil(taxable + gst)           # math module: round up to next rupee
    print("-" * 50)
    print(f"{'Subtotal':<36}{subtotal:>14.2f}")
    print(f"{'Discount (' + str(int(rate * 100)) + '%)':<36}{-discount:>14.2f}")
    print(f"{'GST (18%)':<36}{gst:>14.2f}")
    print(f"{'GRAND TOTAL':<36}{grand:>14.2f}")
    print("=" * 50)
    print("Categories purchased:", sorted(purchased_categories))
    print("Promo categories bought:", sorted(purchased_categories & promo_categories))
    print("Promo categories not yet tried:", sorted(promo_categories - purchased_categories))
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Checkout  4. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            checkout()
        elif ch == "4":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
