# SIMPLE PRICE TRACKER - Track product prices easily!

from playwright.sync_api import sync_playwright
import json
import re
from datetime import datetime


def load_products():
    """Load products from file"""
    try:
        with open('products.json', 'r') as f:
            return json.load(f)
    except:
        return []


def save_products(products):
    """Save products to file"""
    with open('products.json', 'w') as f:
        json.dump(products, f, indent=2)


def get_price(url):
    """Visit a product page and extract the price"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=30000)

        # Try to find price on page (works for most sites)
        price_selectors = ['.price', '[data-price]', '.a-price-whole', 'span[class*="price"]']

        for selector in price_selectors:
            try:
                text = page.locator(selector).first.text_content()
                # Extract numbers (like "1,299.99" becomes 1299.99)
                numbers = re.findall(r'[\d,]+\.?\d*', text.replace(',', ''))
                if numbers:
                    price = float(numbers[0])
                    browser.close()
                    return price
            except:
                continue

        browser.close()
        return None


def save_price_history(product_name, price):
    """Save price to history file"""
    try:
        with open('prices.json', 'r') as f:
            history = json.load(f)
    except:
        history = []

    history.append({
        "product": product_name,
        "price": price,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    })

    with open('prices.json', 'w') as f:
        json.dump(history, f, indent=2)


def add_product():
    """Let user add a new product to track"""
    print("\n" + "=" * 60)
    print("ADD NEW PRODUCT")
    print("=" * 60)

    name = input("\nProduct name: ").strip()
    url = input("Product URL: ").strip()
    target = input("Target price (press Enter to skip): ").strip()

    if not name or not url:
        print("❌ Name and URL are required!")
        return

    target_price = float(target) if target else None

    products = load_products()
    products.append({
        "name": name,
        "url": url,
        "target_price": target_price
    })
    save_products(products)

    print(f"\n✅ Added: {name}")
    if target_price:
        print(f"   Target price: ${target_price}")


def view_products():
    """Show all tracked products"""
    products = load_products()

    if not products:
        print("\n❌ No products being tracked yet!")
        return

    print("\n" + "=" * 60)
    print("TRACKED PRODUCTS")
    print("=" * 60)

    for i, product in enumerate(products, 1):
        print(f"\n{i}. {product['name']}")
        print(f"   URL: {product['url'][:60]}...")
        if product.get('target_price'):
            print(f"   Target: ${product['target_price']}")
        else:
            print(f"   Target: Not set")


def check_prices():
    """Check all products and alert if price dropped"""
    products = load_products()

    if not products:
        print("\n❌ No products to check! Add some first.")
        return

    print("\n" + "=" * 60)
    print("🔍 CHECKING PRICES")
    print("=" * 60)

    for product in products:
        print(f"\nChecking: {product['name']}...")

        current_price = get_price(product['url'])

        if current_price:
            print(f"  Current price: ${current_price}")
            save_price_history(product['name'], current_price)

            # Alert if below target!
            if product.get('target_price') and current_price <= product['target_price']:
                print(f"  🎉 PRICE ALERT! Below ${product['target_price']}!")
                print(f"  💰 You save: ${product['target_price'] - current_price}")
        else:
            print(f"  ❌ Couldn't find price")

    print("\n✅ Done checking all products!")


def remove_product():
    """Remove a product from tracking"""
    products = load_products()

    if not products:
        print("\n❌ No products to remove!")
        return

    view_products()

    try:
        choice = int(input("\nEnter product number to remove (0 to cancel): "))
        if choice == 0:
            return
        if 1 <= choice <= len(products):
            removed = products.pop(choice - 1)
            save_products(products)
            print(f"\n✅ Removed: {removed['name']}")
        else:
            print("❌ Invalid number!")
    except:
        print("❌ Invalid input!")


def show_menu():
    """Display main menu"""
    print("\n" + "=" * 60)
    print("PRICE TRACKER")
    print("=" * 60)
    print("\n1. Add new product")
    print("2. View tracked products")
    print("3. Check all prices now")
    print("4. Remove product")
    print("5. Exit")
    print("=" * 60)


# Main program
print("\n" + "=" * 60)
print("🛒 WELCOME TO PRICE TRACKER!")
print("=" * 60)
print("\nTrack product prices and get alerts when they drop!")

while True:
    show_menu()
    choice = input("\nYour choice (1-5): ").strip()

    if choice == '1':
        add_product()
    elif choice == '2':
        view_products()
    elif choice == '3':
        check_prices()
    elif choice == '4':
        remove_product()
    elif choice == '5':
        print("\n✅ Happy shopping! 🛒")
        break
    else:
        print("\n❌ Invalid choice! Please enter 1-5")
