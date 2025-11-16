# backend/database/seed_products.py
from sqlalchemy.orm import Session
from database.connection_handler import SessionLocal

try:
    from database.models.product_model import Product
except Exception:
    try:
        from models.product_model import Product
    except Exception:
        raise ImportError("❌ Cannot import Product model. Check your structure.")

def seed_products():
    db: Session = SessionLocal()

    # 🧩 كل الـ 50 منتج هنا
    products_data = [
        # ----- 20 existing products -----
        {"title": "Wireless Mouse", "description": "Ergonomic 2.4GHz mouse with USB receiver", "price": 15.99, "image_url": "https://example.com/mouse.jpg"},
        {"title": "Mechanical Keyboard", "description": "RGB backlit keyboard with blue switches", "price": 45.50, "image_url": "https://example.com/keyboard.jpg"},
        {"title": "USB-C Hub", "description": "5-in-1 aluminum hub with HDMI and SD reader", "price": 29.99, "image_url": "https://example.com/hub.jpg"},
        {"title": "Gaming Headset", "description": "Surround sound over-ear headphones with mic", "price": 59.99, "image_url": "https://example.com/headset.jpg"},
        {"title": "Portable SSD 1TB", "description": "High-speed external SSD with USB 3.2", "price": 99.99, "image_url": "https://example.com/ssd.jpg"},
        {"title": "Webcam 1080p", "description": "HD webcam with built-in noise reduction mic", "price": 39.99, "image_url": "https://example.com/webcam.jpg"},
        {"title": "Laptop Stand", "description": "Adjustable aluminum stand for better airflow", "price": 25.49, "image_url": "https://example.com/stand.jpg"},
        {"title": "Wireless Charger", "description": "15W fast charging pad for Qi devices", "price": 18.99, "image_url": "https://example.com/charger.jpg"},
        {"title": "Bluetooth Speaker", "description": "Portable waterproof speaker with deep bass", "price": 34.99, "image_url": "https://example.com/speaker.jpg"},
        {"title": "Power Bank 20000mAh", "description": "Fast charging power bank with USB-C PD", "price": 32.99, "image_url": "https://example.com/powerbank.jpg"},
        {"title": "Wireless Keyboard & Mouse Combo", "description": "Silent keys and compact design", "price": 29.50, "image_url": "https://example.com/combo.jpg"},
        {"title": "Cooling Pad", "description": "Dual-fan laptop cooling stand", "price": 22.99, "image_url": "https://example.com/cooling.jpg"},
        {"title": "Microphone", "description": "USB condenser mic with tripod and pop filter", "price": 49.99, "image_url": "https://example.com/mic.jpg"},
        {"title": "HDMI Cable 2m", "description": "UltraHD 4K HDMI 2.1 cable", "price": 8.99, "image_url": "https://example.com/hdmi.jpg"},
        {"title": "USB Flash Drive 64GB", "description": "High-speed metal body pen drive", "price": 12.99, "image_url": "https://example.com/flash.jpg"},
        {"title": "Wireless Earbuds", "description": "Noise-cancelling Bluetooth earbuds", "price": 54.99, "image_url": "https://example.com/earbuds.jpg"},
        {"title": "Mouse Pad XL", "description": "Extended anti-slip gaming mat", "price": 9.99, "image_url": "https://example.com/mousepad.jpg"},
        {"title": "External Hard Drive 2TB", "description": "Backup drive with fast transfer speed", "price": 79.99, "image_url": "https://example.com/hdd.jpg"},
        {"title": "USB-C Docking Station", "description": "10-port dock with dual HDMI and Ethernet", "price": 89.99, "image_url": "https://example.com/dock.jpg"},
        {"title": "Laptop Sleeve 15.6\"", "description": "Water-resistant protective laptop bag", "price": 19.99, "image_url": "https://example.com/sleeve.jpg"},

        # ----- 10 Memory Products -----
        {"title": "DDR4 8GB RAM Module", "description": "8GB DDR4 2400MHz memory module", "price": 29.99, "image_url": "https://example.com/ram1.jpg"},
        {"title": "DDR4 16GB RAM Module", "description": "16GB DDR4 3200MHz memory module", "price": 59.99, "image_url": "https://example.com/ram2.jpg"},
        {"title": "DDR5 16GB RAM Module", "description": "16GB DDR5 4800MHz memory module", "price": 89.99, "image_url": "https://example.com/ram3.jpg"},
        {"title": "Laptop Memory Upgrade 8GB", "description": "Laptop SO-DIMM 8GB DDR4 upgrade", "price": 34.99, "image_url": "https://example.com/ram4.jpg"},
        {"title": "Laptop Memory Upgrade 16GB", "description": "Laptop SO-DIMM 16GB DDR4 upgrade", "price": 69.99, "image_url": "https://example.com/ram5.jpg"},
        {"title": "High Performance RAM Kit 32GB", "description": "Dual-channel kit for gaming rigs", "price": 149.99, "image_url": "https://example.com/ram6.jpg"},
        {"title": "Server RAM 32GB ECC", "description": "32GB ECC memory for servers", "price": 249.99, "image_url": "https://example.com/ram7.jpg"},
        {"title": "Compact 4GB RAM Stick", "description": "Entry-level 4GB DDR3 memory module", "price": 12.99, "image_url": "https://example.com/ram8.jpg"},
        {"title": "RGB Heatsink RAM 16GB", "description": "16GB DDR4 RAM with RGB heatsink", "price": 79.99, "image_url": "https://example.com/ram9.jpg"},
        {"title": "Memory Cleaning Kit", "description": "Tools for safe RAM installation and cleaning", "price": 9.99, "image_url": "https://example.com/ram10.jpg"},

        # ----- 10 Screens -----
        {"title": "24\" IPS Monitor 1080p", "description": "24-inch IPS 1080p monitor with thin bezel", "price": 129.99, "image_url": "https://example.com/monitor1.jpg"},
        {"title": "27\" QHD Monitor 1440p", "description": "27-inch QHD monitor for designers", "price": 279.99, "image_url": "https://example.com/monitor2.jpg"},
        {"title": "32\" 4K UHD Monitor", "description": "32-inch 4K UHD monitor with HDR", "price": 449.99, "image_url": "https://example.com/monitor3.jpg"},
        {"title": "21.5\" Office Monitor", "description": "Compact 21.5-inch monitor for office use", "price": 99.99, "image_url": "https://example.com/monitor4.jpg"},
        {"title": "34\" Ultrawide Curved Monitor", "description": "34-inch ultrawide curved display", "price": 599.99, "image_url": "https://example.com/monitor5.jpg"},
        {"title": "Gaming Monitor 27\" 240Hz", "description": "27-inch 240Hz monitor for gaming", "price": 399.99, "image_url": "https://example.com/monitor6.jpg"},
        {"title": "Portable USB-C Monitor 15.6\"", "description": "Portable 15.6-inch USB-C screen", "price": 159.99, "image_url": "https://example.com/monitor7.jpg"},
        {"title": "Monitor with Built-in Speaker", "description": "Monitor with stereo speakers", "price": 139.99, "image_url": "https://example.com/monitor8.jpg"},
        {"title": "Touchscreen Monitor 22\"", "description": "22-inch touchscreen display", "price": 219.99, "image_url": "https://example.com/monitor9.jpg"},
        {"title": "Curved Professional Monitor 27\"", "description": "Curved color-accurate monitor", "price": 329.99, "image_url": "https://example.com/monitor10.jpg"},

        # ----- 10 Ergonomic Desk & Chair -----
        {"title": "Ergonomic Office Chair", "description": "Adjustable lumbar support chair with mesh back", "price": 199.99, "image_url": "https://example.com/chair1.jpg"},
        {"title": "Standing Desk Electric", "description": "Height-adjustable electric standing desk", "price": 399.99, "image_url": "https://example.com/desk1.jpg"},
        {"title": "Compact Computer Desk", "description": "Small desk for home offices", "price": 89.99, "image_url": "https://example.com/desk2.jpg"},
        {"title": "L-Shaped Corner Desk", "description": "Spacious L-shaped desk for multitasking", "price": 249.99, "image_url": "https://example.com/desk3.jpg"},
        {"title": "Ergonomic Gaming Chair", "description": "High-back gaming chair with lumbar pillow", "price": 229.99, "image_url": "https://example.com/chair2.jpg"},
        {"title": "Adjustable Monitor Arm", "description": "Mount arm for flexible monitor positioning", "price": 69.99, "image_url": "https://example.com/arm.jpg"},
        {"title": "Standing Mat Anti-Fatigue", "description": "Comfort mat for standing desks", "price": 29.99, "image_url": "https://example.com/mat.jpg"},
        {"title": "Cable Management Tray", "description": "Under-desk cable organizer", "price": 19.99, "image_url": "https://example.com/tray.jpg"},
        {"title": "Corner Desk Shelf", "description": "Monitor shelf for corner desks", "price": 39.99, "image_url": "https://example.com/shelf.jpg"},
        {"title": "Ergonomic Footrest", "description": "Adjustable footrest for better posture", "price": 24.99, "image_url": "https://example.com/footrest.jpg"},
    ]

    added = 0
    for data in products_data:
        exists = db.query(Product).filter(Product.title == data["title"]).first()
        if exists:
            continue
        db.add(Product(**data))
        added += 1

    db.commit()
    db.close()
    print(f"✅ {added} products inserted successfully.")

if __name__ == "__main__":
    seed_products()
