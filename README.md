# Product Price Tracker

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)

## 📋 Overview

A simple yet powerful Python-based price tracking tool that monitors product prices across e-commerce websites and alerts you when prices drop below your target. Perfect for deal hunters, online shoppers, and anyone looking to save money on their purchases.

The tool automatically visits product pages, extracts current prices, tracks price history, and notifies you when items hit your desired price point.

## ✨ Features

- 🔍 **Automated Price Checking**
  - Visits product pages using browser automation
  - Extracts prices from most e-commerce sites
  - Works with Amazon, eBay, and most online stores

- 📊 **Price History Tracking**
  - Saves every price check with timestamp
  - View historical price data in JSON format
  - Track price trends over time

- 🎯 **Target Price Alerts**
  - Set your desired price for each product
  - Get instant alerts when price drops below target
  - Calculate potential savings automatically

- 💾 **Persistent Storage**
  - Products saved in JSON format
  - Price history maintained across sessions
  - Easy to backup and transfer data

- 🖥️ **Simple Menu Interface**
  - Easy-to-use command-line menu
  - No coding knowledge required to use
  - Clear visual feedback for all operations

## 🛠️ Technologies Used

- **Python 3.8+** - Core programming language
- **Playwright** - Browser automation for price extraction
- **JSON** - Data storage format
- **Regex** - Price parsing from various formats

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. **Clone this repository:**
```bash
   git clone https://github.com/adenikinju-nicholas/price-tracker.git
```

2. **Navigate to project directory:**
```bash
   cd price-tracker
```

3. **Install required packages:**
```bash
   pip install -r requirements.txt
```

4. **Install Playwright browsers:**
```bash
   playwright install chromium
```
   This downloads the Chromium browser needed for automation (one-time setup).

## 🚀 Usage

### Starting the Tracker
```bash
python main.py
```

### Main Menu Options
```
PRICE TRACKER
============================================================

1. Add new product
2. View tracked products
3. Check all prices now
4. Remove product
5. Exit
============================================================
```

### Adding a Product

1. Select **option 1** from the menu
2. Enter product name (e.g., "iPhone 15 Pro")
3. Paste the full product URL
4. Set target price (optional - press Enter to skip)

**Example:**
```
Product name: Sony WH-1000XM5 Headphones
Product URL: https://www.amazon.com/dp/B09XS7JWHH
Target price (press Enter to skip): 299.99

✅ Added: Sony WH-1000XM5 Headphones
   Target price: $299.99
```

### Checking Prices

Select **option 3** to check all tracked products:
```
🔍 CHECKING PRICES
============================================================

Checking: Sony WH-1000XM5 Headphones...
  Current price: $279.99
  🎉 PRICE ALERT! Below $299.99!
  💰 You save: $20.0

✅ Done checking all products!
```

### Viewing Tracked Products

Select **option 2** to see all products:
```
TRACKED PRODUCTS
============================================================

1. Sony WH-1000XM5 Headphones
   URL: https://www.amazon.com/dp/B09XS7JWHH...
   Target: $299.99

2. Dell XPS 13 Laptop
   URL: https://www.dell.com/en-us/shop/laptops/xps-13...
   Target: $899.00
```

### Removing a Product

1. Select **option 4**
2. Enter the number of the product to remove
3. Confirm deletion

## 📊 Sample Output Files

### products.json (Your tracked products)
```json
[
  {
    "name": "Sony WH-1000XM5 Headphones",
    "url": "https://www.amazon.com/dp/B09XS7JWHH",
    "target_price": 299.99
  },
  {
    "name": "Dell XPS 13 Laptop",
    "url": "https://www.dell.com/en-us/shop/laptops/xps-13",
    "target_price": 899.0
  }
]
```

### prices.json (Price history)
```json
[
  {
    "product": "Sony WH-1000XM5 Headphones",
    "price": 279.99,
    "date": "2026-01-17 14:30"
  },
  {
    "product": "Sony WH-1000XM5 Headphones",
    "price": 289.99,
    "date": "2026-01-16 10:15"
  },
  {
    "product": "Dell XPS 13 Laptop",
    "price": 949.0,
    "date": "2026-01-17 14:31"
  }
]
```

## 📁 Project Structure
```
price-tracker/
│
├── main.py                # Main application (your code)
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore            # Git ignore rules
│
└── Data files (auto-generated):
    ├── products.json     # Tracked products list
    └── prices.json       # Price history log
```

## 🔧 Dependencies

**requirements.txt:**
```
playwright==1.40.0
```

Install with:
```bash
pip install -r requirements.txt
```

## 📝 How It Works

1. **Product Storage**: Saves product details (name, URL, target price) in `products.json`
2. **Browser Automation**: Uses Playwright to visit product pages in headless mode
3. **Price Extraction**: Tries multiple CSS selectors to find price on the page
4. **Price Parsing**: Extracts numeric values from various price formats
5. **History Logging**: Records each price check with timestamp in `prices.json`
6. **Alert System**: Compares current price with target and alerts when threshold is met

## 🎯 Supported Websites

The price tracker works with most e-commerce sites including:
- ✅ Amazon
- ✅ eBay
- ✅ Walmart
- ✅ Best Buy
- ✅ Target
- ✅ Newegg
- ✅ And many more!

**Note:** Some sites with heavy anti-bot protection may require adjustments to the price selectors.

## ⚙️ Configuration

### Customizing Price Selectors

If the tracker can't find prices on a specific site, you can add custom selectors in `main.py`:
```python
# Line 26 - Add your own price selectors
price_selectors = [
    '.price',
    '[data-price]',
    '.a-price-whole',          # Amazon
    'span[class*="price"]',
    '.your-custom-selector'     # Add here
]
```

### Adjusting Timeout

If pages load slowly, increase the timeout in `main.py`:
```python
# Line 23 - Default is 30 seconds
page.goto(url, timeout=30000)  # Change to 60000 for 60 seconds
```

## 🚨 Important Notes

### Best Practices
- **Check prices responsibly**: Don't run checks too frequently (respect website resources)
- **Use for personal shopping only**: Not intended for commercial price scraping
- **Keep URLs updated**: If product pages change, update URLs in your tracker

### Limitations
- Some sites may block automated access
- Price extraction depends on site structure (may need custom selectors)
- Does not handle CAPTCHAs or login-required pages
- Headless browser detection may occur on some sites

## 🐛 Troubleshooting

### "Playwright browser not found"
```bash
# Reinstall Playwright browsers
playwright install chromium
```

### "Couldn't find price" Error
- The site may use different price selectors
- Add custom selectors for that specific site
- Check if the URL is correct and accessible

### Slow Performance
- Reduce number of products being tracked
- Increase timeout value
- Check your internet connection

### "Module not found" Error
```bash
# Reinstall dependencies
pip install -r requirements.txt
playwright install chromium
```

## 🛣️ Roadmap

- [ ] Add scheduled automatic price checks (cron/Task Scheduler)
- [ ] Email/SMS notifications for price drops
- [ ] Price visualization with charts
- [ ] Export price history to CSV/Excel
- [ ] Support for multiple currencies
- [ ] Web dashboard interface
- [ ] Support for price tracking from search results
- [ ] Price prediction using historical data

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 💡 Use Cases

- **Deal Hunting**: Track products you want and buy when prices drop
- **Price Comparison**: Monitor competitor pricing
- **Budget Shopping**: Set price limits and get alerted when met
- **Seasonal Sales**: Track items and catch sales automatically
- **Gift Shopping**: Monitor wishlist items for best prices

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is for **personal use only**. Users are responsible for:
- Complying with website Terms of Service
- Not overloading servers with excessive requests
- Using data ethically and legally
- Respecting robots.txt and rate limits

The author is not responsible for any misuse of this software.

## 📧 Contact

**Adenikinju Nicholas**

- 📧 Email: adenikinjunicholas@gmail.com
- 💼 Portfolio: [View My Work](your-canva-portfolio-link)
- 🔗 LinkedIn: [Connect with me](https://www.linkedin.com/in/adenikinju-nicholas-b1b9ba72/)
- 💻 GitHub: [@adenikinju-nicholas](https://github.com/adenicholas-dev)

---

⭐ **If you find this project useful, please consider giving it a star!**

*Built with ❤️ by Nicholas | Last Updated: January 2026*