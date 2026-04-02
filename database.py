import sqlite3
import json
import os

DB_NAME = 'stene_ventures.db'

# INDOOR MATERIALS - 25+ Products
indoorProducts = [
    { "id": 1, "name": "Gypsum Board - 6ft x 4ft", "price": 850, "desc": "Premium gypsum board for ceilings and partitions", "category": "indoor", "img": "🎨" },
    { "id": 2, "name": "Gypsum Board - 8ft x 4ft", "price": 1100, "desc": "Large size gypsum board", "category": "indoor", "img": "🎨" },
    { "id": 3, "name": "Wall Paint - 1L White", "price": 350, "desc": "Interior emulsion paint", "category": "indoor", "img": "🎨" },
    { "id": 4, "name": "Wall Paint - 5L White", "price": 1200, "desc": "Interior emulsion paint", "category": "indoor", "img": "🎨" },
    { "id": 5, "name": "Wall Paint - 20L White", "price": 4200, "desc": "Bulk interior paint", "category": "indoor", "img": "🎨" },
    { "id": 6, "name": "Decorative Wallpaper - Roll", "price": 1800, "desc": "Modern design, self-adhesive", "category": "indoor", "img": "🖼️" },
    { "id": 7, "name": "PVC Ceiling Panels - 1m", "price": 550, "desc": "Durable PVC ceiling panels", "category": "indoor", "img": "🔲" },
    { "id": 8, "name": "Floor Tiles - 30x30cm", "price": 180, "desc": "Ceramic floor tiles per piece", "category": "indoor", "img": "📐" },
    { "id": 9, "name": "Floor Tiles - 60x60cm", "price": 450, "desc": "Large ceramic floor tiles", "category": "indoor", "img": "📐" },
    { "id": 10, "name": "Wall Tiles - 20x30cm", "price": 120, "desc": "Bathroom wall tiles", "category": "indoor", "img": "📐" },
    { "id": 11, "name": "Wall Putty - 5kg", "price": 350, "desc": "Smooth wall finishing", "category": "indoor", "img": "🧴" },
    { "id": 12, "name": "Wall Putty - 20kg", "price": 950, "desc": "Smooth wall finishing bulk", "category": "indoor", "img": "🧴" },
    { "id": 13, "name": "Paint Roller Set", "price": 450, "desc": "Complete painting kit", "category": "indoor", "img": "🖌️" },
    { "id": 14, "name": "Paint Brushes - Set of 5", "price": 350, "desc": "Various sizes", "category": "indoor", "img": "🖌️" },
    { "id": 15, "name": "Masking Tape - 50m", "price": 180, "desc": "Professional painting tape", "category": "indoor", "img": "📏" },
    { "id": 16, "name": "Drop Cloth - 3x4m", "price": 850, "desc": "Protective covering", "category": "indoor", "img": "🛡️" },
    { "id": 17, "name": "Skirting Board - 2.4m", "price": 450, "desc": "PVC skirting board", "category": "indoor", "img": "📏" },
    { "id": 18, "name": "Corner Bead - 2.4m", "price": 280, "desc": "Drywall corner protection", "category": "indoor", "img": "📐" },
    { "id": 19, "name": "Joint Compound - 5kg", "price": 650, "desc": "For gypsum board joints", "category": "indoor", "img": "🧴" },
    { "id": 20, "name": "Drywall Screws - 1kg", "price": 450, "desc": "For gypsum installation", "category": "indoor", "img": "🔩" },
    { "id": 21, "name": "Ceiling Grid System", "price": 2800, "desc": "Complete ceiling grid", "category": "indoor", "img": "🔲" },
    { "id": 22, "name": "Popcorn Ceiling Spray", "price": 1200, "desc": "Textured ceiling finish", "category": "indoor", "img": "🎨" },
    { "id": 23, "name": "Wall Stencil Kit", "price": 650, "desc": "Decorative patterns", "category": "indoor", "img": "🎨" },
    { "id": 24, "name": "Spackling Paste - 1kg", "price": 380, "desc": "Wall hole filler", "category": "indoor", "img": "🧴" },
    { "id": 25, "name": "Wallpaper Glue - 500ml", "price": 450, "desc": "For wallpaper installation", "category": "indoor", "img": "🧴" }
]

# OUTDOOR MATERIALS - 30+ Products
outdoorProducts = [
    { "id": 101, "name": "Triangle Cement - 50kg", "price": 680, "desc": "Premium Triangle Cement", "category": "outdoor", "img": "🔺" },
    { "id": 102, "name": "Bamburi Cement - 50kg", "price": 650, "desc": "Bamburi brand cement", "category": "outdoor", "img": "📦" },
    { "id": 103, "name": "Simba Cement - 50kg", "price": 670, "desc": "Simba brand cement", "category": "outdoor", "img": "🦁" },
    { "id": 104, "name": "Mombasa Cement - 50kg", "price": 660, "desc": "Mombasa cement", "category": "outdoor", "img": "📦" },
    { "id": 105, "name": "East African Cement - 50kg", "price": 640, "desc": "East African brand", "category": "outdoor", "img": "📦" },
    { "id": 106, "name": "Building Sand - per ton", "price": 2800, "desc": "River sand for construction", "category": "outdoor", "img": "⛰️" },
    { "id": 107, "name": "Ballast - 1/2 ton", "price": 1800, "desc": "Crushed stone ballast", "category": "outdoor", "img": "💎" },
    { "id": 108, "name": "Ballast - 1 ton", "price": 3500, "desc": "Crushed stone ballast bulk", "category": "outdoor", "img": "💎" },
    { "id": 109, "name": "Hardcore Stones", "price": 2500, "desc": "For foundation filling", "category": "outdoor", "img": "🪨" },
    { "id": 110, "name": "Iron Sheets - Gauge 30", "price": 1250, "desc": "Corrugated roofing sheets", "category": "outdoor", "img": "🏠" },
    { "id": 111, "name": "Iron Sheets - Gauge 32", "price": 1050, "desc": "Standard roofing", "category": "outdoor", "img": "🏠" },
    { "id": 112, "name": "Iron Sheets - Gauge 28", "price": 1550, "desc": "Heavy duty roofing", "category": "outdoor", "img": "🏠" },
    { "id": 113, "name": "Box Profile Sheets", "price": 1850, "desc": "Modern roofing design", "category": "outdoor", "img": "🏠" },
    { "id": 114, "name": "Ridge Caps - 2.4m", "price": 450, "desc": "Roof ridge finishing", "category": "outdoor", "img": "🏠" },
    { "id": 115, "name": "Timber - 2x2", "price": 280, "desc": "Treated construction wood", "category": "outdoor", "img": "🪵" },
    { "id": 116, "name": "Timber - 2x4", "price": 550, "desc": "Treated construction wood", "category": "outdoor", "img": "🪵" },
    { "id": 117, "name": "Timber - 2x6", "price": 850, "desc": "Heavy duty timber", "category": "outdoor", "img": "🪵" },
    { "id": 118, "name": "Timber - 4x4", "price": 1200, "desc": "Post timber", "category": "outdoor", "img": "🪵" },
    { "id": 119, "name": "Plywood - 4x8ft", "price": 1850, "desc": "12mm plywood", "category": "outdoor", "img": "🪵" },
    { "id": 120, "name": "Blockboard - 4x8ft", "price": 2800, "desc": "18mm blockboard", "category": "outdoor", "img": "🪵" },
    { "id": 121, "name": "Masonry Blocks - 6 inch", "price": 180, "desc": "Per block", "category": "outdoor", "img": "🧱" },
    { "id": 122, "name": "Masonry Blocks - 8 inch", "price": 220, "desc": "Per block", "category": "outdoor", "img": "🧱" },
    { "id": 123, "name": "Roofing Nails - 1kg", "price": 280, "desc": "Galvanized nails", "category": "outdoor", "img": "🔩" },
    { "id": 124, "name": "Concrete Mix - 50kg", "price": 450, "desc": "Ready mix concrete", "category": "outdoor", "img": "📦" },
    { "id": 125, "name": "Gravel - per ton", "price": 2200, "desc": "For concrete mixing", "category": "outdoor", "img": "💎" },
    { "id": 126, "name": "Laterite Soil - per ton", "price": 1800, "desc": "For road filling", "category": "outdoor", "img": "⛰️" },
    { "id": 127, "name": "Red Soil - per ton", "price": 1500, "desc": "For landscaping", "category": "outdoor", "img": "⛰️" },
    { "id": 128, "name": "Fencing Posts - 8ft", "price": 650, "desc": "Concrete posts", "category": "outdoor", "img": "🚧" },
    { "id": 129, "name": "Barbed Wire - 50m", "price": 850, "desc": "Fencing wire", "category": "outdoor", "img": "🔗" },
    { "id": 130, "name": "Chain Link Mesh - 50m", "price": 4500, "desc": "Security fencing", "category": "outdoor", "img": "🔗" }
]

# TOOLS - 35+ Products
toolsProducts = [
    { "id": 201, "name": "Electric Drill - 500W", "price": 4500, "desc": "Powerful hand drill", "category": "tools", "img": "🔧" },
    { "id": 202, "name": "Electric Drill - 750W", "price": 6500, "desc": "Heavy duty drill", "category": "tools", "img": "🔧" },
    { "id": 203, "name": "Hammer Drill", "price": 8500, "desc": "With hammer function", "category": "tools", "img": "🔨" },
    { "id": 204, "name": "Claw Hammer - 16oz", "price": 450, "desc": "Steel hammer", "category": "tools", "img": "🔨" },
    { "id": 205, "name": "Club Hammer - 2lb", "price": 650, "desc": "Heavy hammer", "category": "tools", "img": "🔨" },
    { "id": 206, "name": "Sledge Hammer - 8lb", "price": 1200, "desc": "Demolition hammer", "category": "tools", "img": "🔨" },
    { "id": 207, "name": "Measuring Tape - 5m", "price": 250, "desc": "Professional measuring", "category": "tools", "img": "📏" },
    { "id": 208, "name": "Measuring Tape - 10m", "price": 450, "desc": "Long distance tape", "category": "tools", "img": "📏" },
    { "id": 209, "name": "Laser Measure - 40m", "price": 3500, "desc": "Digital measuring", "category": "tools", "img": "📏" },
    { "id": 210, "name": "Hand Saw - 20 inch", "price": 800, "desc": "Wood cutting", "category": "tools", "img": "🪚" },
    { "id": 211, "name": "Circular Saw - 7 inch", "price": 5500, "desc": "Electric circular saw", "category": "tools", "img": "🪚" },
    { "id": 212, "name": "Jigsaw - 500W", "price": 4200, "desc": "Curve cutting", "category": "tools", "img": "🪚" },
    { "id": 213, "name": "Angle Grinder - 4 inch", "price": 5200, "desc": "Cutting and grinding", "category": "tools", "img": "⚙️" },
    { "id": 214, "name": "Angle Grinder - 7 inch", "price": 7800, "desc": "Heavy duty grinder", "category": "tools", "img": "⚙️" },
    { "id": 215, "name": "Tool Box Set - 40pcs", "price": 3500, "desc": "Complete toolkit", "category": "tools", "img": "🧰" },
    { "id": 216, "name": "Tool Box Set - 80pcs", "price": 6500, "desc": "Professional toolkit", "category": "tools", "img": "🧰" },
    { "id": 217, "name": "Screwdriver Set - 8pcs", "price": 850, "desc": "Flat and Phillips", "category": "tools", "img": "🪛" },
    { "id": 218, "name": "Wrench Set - 12pcs", "price": 1800, "desc": "Combination wrenches", "category": "tools", "img": "🔧" },
    { "id": 219, "name": "Socket Set - 32pcs", "price": 3200, "desc": "Complete socket set", "category": "tools", "img": "🔧" },
    { "id": 220, "name": "Pliers Set - 5pcs", "price": 1200, "desc": "Various pliers", "category": "tools", "img": "🔧" },
    { "id": 221, "name": "Spirit Level - 1m", "price": 850, "desc": "For leveling", "category": "tools", "img": "📏" },
    { "id": 222, "name": "Spirit Level - 2m", "price": 1500, "desc": "Long level", "category": "tools", "img": "📏" },
    { "id": 223, "name": "Workbench - Foldable", "price": 8500, "desc": "Portable workbench", "category": "tools", "img": "🪑" },
    { "id": 224, "name": "Clamps - Set of 4", "price": 1200, "desc": "Quick release clamps", "category": "tools", "img": "🔧" },
    { "id": 225, "name": "Chisel Set - 6pcs", "price": 1800, "desc": "Wood chisels", "category": "tools", "img": "🔧" },
    { "id": 226, "name": "Plane - No 4", "price": 2200, "desc": "Wood plane", "category": "tools", "img": "🔧" },
    { "id": 227, "name": "Utility Knife", "price": 350, "desc": "With snap-off blades", "category": "tools", "img": "🔪" },
    { "id": 228, "name": "Hacksaw - 12 inch", "price": 650, "desc": "Metal cutting", "category": "tools", "img": "🪚" },
    { "id": 229, "name": "Pipe Wrench - 14 inch", "price": 950, "desc": "For plumbing", "category": "tools", "img": "🔧" },
    { "id": 230, "name": "Adjustable Wrench - 8 inch", "price": 550, "desc": "Crescent wrench", "category": "tools", "img": "🔧" },
    { "id": 231, "name": "Power Sander - 300W", "price": 3800, "desc": "For smooth finishing", "category": "tools", "img": "⚙️" },
    { "id": 232, "name": "Heat Gun - 2000W", "price": 3200, "desc": "For paint removal", "category": "tools", "img": "🔥" },
    { "id": 233, "name": "Nail Gun - Pneumatic", "price": 8500, "desc": "For framing", "category": "tools", "img": "🔫" },
    { "id": 234, "name": "Compressor - 24L", "price": 12500, "desc": "Air compressor", "category": "tools", "img": "⚙️" },
    { "id": 235, "name": "Generator - 2.5kVA", "price": 18500, "desc": "Portable generator", "category": "tools", "img": "⚡" }
]

# ELECTRICAL - 28+ Products
electricalProducts = [
    { "id": 301, "name": "Electrical Cable - 1.5mm (100m)", "price": 1800, "desc": "Copper wire", "category": "electrical", "img": "🔌" },
    { "id": 302, "name": "Electrical Cable - 2.5mm (100m)", "price": 2800, "desc": "Copper wire", "category": "electrical", "img": "🔌" },
    { "id": 303, "name": "Electrical Cable - 4mm (100m)", "price": 4200, "desc": "Heavy duty wire", "category": "electrical", "img": "🔌" },
    { "id": 304, "name": "LED Bulb - 5W", "price": 150, "desc": "Energy saving", "category": "electrical", "img": "💡" },
    { "id": 305, "name": "LED Bulb - 10W", "price": 250, "desc": "Energy saving", "category": "electrical", "img": "💡" },
    { "id": 306, "name": "LED Bulb - 15W", "price": 350, "desc": "Bright bulb", "category": "electrical", "img": "💡" },
    { "id": 307, "name": "LED Bulb - 20W", "price": 450, "desc": "Very bright", "category": "electrical", "img": "💡" },
    { "id": 308, "name": "Socket Outlet - Single", "price": 250, "desc": "3-pin universal", "category": "electrical", "img": "🔌" },
    { "id": 309, "name": "Socket Outlet - Double", "price": 450, "desc": "Two sockets", "category": "electrical", "img": "🔌" },
    { "id": 310, "name": "Socket with USB", "price": 850, "desc": "2 USB ports", "category": "electrical", "img": "🔌" },
    { "id": 311, "name": "Light Switch - 1 Gang", "price": 180, "desc": "Single switch", "category": "electrical", "img": "🔘" },
    { "id": 312, "name": "Light Switch - 2 Gang", "price": 280, "desc": "Double switch", "category": "electrical", "img": "🔘" },
    { "id": 313, "name": "Light Switch - 3 Gang", "price": 380, "desc": "Triple switch", "category": "electrical", "img": "🔘" },
    { "id": 314, "name": "Dimmer Switch", "price": 650, "desc": "Adjustable brightness", "category": "electrical", "img": "🔘" },
    { "id": 315, "name": "Circuit Breaker - 16A", "price": 650, "desc": "Single pole", "category": "electrical", "img": "🛡️" },
    { "id": 316, "name": "Circuit Breaker - 32A", "price": 850, "desc": "Double pole", "category": "electrical", "img": "🛡️" },
    { "id": 317, "name": "Circuit Breaker - 63A", "price": 1200, "desc": "Main switch", "category": "electrical", "img": "🛡️" },
    { "id": 318, "name": "RCD - 32A", "price": 1800, "desc": "Safety switch", "category": "electrical", "img": "🛡️" },
    { "id": 319, "name": "Distribution Board - 4 Way", "price": 1200, "desc": "Consumer unit", "category": "electrical", "img": "📦" },
    { "id": 320, "name": "Distribution Board - 8 Way", "price": 2200, "desc": "Consumer unit", "category": "electrical", "img": "📦" },
    { "id": 321, "name": "Flood Light - 30W", "price": 1200, "desc": "Outdoor security", "category": "electrical", "img": "☀️" },
    { "id": 322, "name": "Flood Light - 50W", "price": 1800, "desc": "Bright security light", "category": "electrical", "img": "☀️" },
    { "id": 323, "name": "Flood Light - 100W", "price": 3200, "desc": "Very bright", "category": "electrical", "img": "☀️" },
    { "id": 324, "name": "Tube Light - 2ft", "price": 350, "desc": "Fluorescent", "category": "electrical", "img": "💡" },
    { "id": 325, "name": "Tube Light - 4ft", "price": 550, "desc": "Fluorescent", "category": "electrical", "img": "💡" },
    { "id": 326, "name": "LED Strip - 5m", "price": 1200, "desc": "Decorative lighting", "category": "electrical", "img": "💡" },
    { "id": 327, "name": "Extension Cord - 10m", "price": 850, "desc": "With 4 sockets", "category": "electrical", "img": "🔌" },
    { "id": 328, "name": "Extension Cord - 20m", "price": 1500, "desc": "With 4 sockets", "category": "electrical", "img": "🔌" },
    { "id": 329, "name": "Cable Ties - 100pcs", "price": 350, "desc": "Wire organizers", "category": "electrical", "img": "🔗" },
    { "id": 330, "name": "Electrical Tape - 3 rolls", "price": 250, "desc": "Insulation tape", "category": "electrical", "img": "📏" }
]

# ADHESIVES & FILLERS - 22+ Products
adhesivesProducts = [
    { "id": 401, "name": "Wood Glue - 250ml", "price": 280, "desc": "Strong wood adhesive", "category": "adhesives", "img": "🧴" },
    { "id": 402, "name": "Wood Glue - 500ml", "price": 450, "desc": "Strong wood adhesive", "category": "adhesives", "img": "🧴" },
    { "id": 403, "name": "Wood Glue - 1L", "price": 750, "desc": "Bulk wood glue", "category": "adhesives", "img": "🧴" },
    { "id": 404, "name": "Wallpaper Glue - 250ml", "price": 250, "desc": "For wall covering", "category": "adhesives", "img": "🧴" },
    { "id": 405, "name": "Wallpaper Glue - 500ml", "price": 380, "desc": "For wall covering", "category": "adhesives", "img": "🧴" },
    { "id": 406, "name": "Tile Adhesive - 5kg", "price": 350, "desc": "For floor tiles", "category": "adhesives", "img": "🧱" },
    { "id": 407, "name": "Tile Adhesive - 20kg", "price": 850, "desc": "Bulk tile adhesive", "category": "adhesives", "img": "🧱" },
    { "id": 408, "name": "Silicone Sealant - White", "price": 400, "desc": "Waterproof sealant", "category": "adhesives", "img": "💧" },
    { "id": 409, "name": "Silicone Sealant - Clear", "price": 400, "desc": "Transparent sealant", "category": "adhesives", "img": "💧" },
    { "id": 410, "name": "Silicone Sealant - Black", "price": 450, "desc": "Black sealant", "category": "adhesives", "img": "💧" },
    { "id": 411, "name": "Epoxy Resin - 250ml", "price": 650, "desc": "Strong bonding", "category": "adhesives", "img": "🧪" },
    { "id": 412, "name": "Epoxy Resin - 500ml", "price": 1100, "desc": "Strong bonding", "category": "adhesives", "img": "🧪" },
    { "id": 413, "name": "PVC Pipe Cement - 125ml", "price": 180, "desc": "For PVC pipes", "category": "adhesives", "img": "🔗" },
    { "id": 414, "name": "PVC Pipe Cement - 250ml", "price": 300, "desc": "For PVC pipes", "category": "adhesives", "img": "🔗" },
    { "id": 415, "name": "Contact Adhesive - 500ml", "price": 550, "desc": "Instant bonding", "category": "adhesives", "img": "🧴" },
    { "id": 416, "name": "Contact Adhesive - 1L", "price": 950, "desc": "Instant bonding", "category": "adhesives", "img": "🧴" },
    { "id": 417, "name": "Super Glue - 20g", "price": 150, "desc": "Instant adhesive", "category": "adhesives", "img": "🧴" },
    { "id": 418, "name": "Sealant Gun", "price": 450, "desc": "For silicone tubes", "category": "adhesives", "img": "🔫" },
    { "id": 419, "name": "Polyfilla - 500g", "price": 380, "desc": "Wall hole filler", "category": "adhesives", "img": "🧴" },
    { "id": 420, "name": "Polyfilla - 2kg", "price": 850, "desc": "Wall hole filler", "category": "adhesives", "img": "🧴" },
    { "id": 421, "name": "Crack Filler - 1kg", "price": 450, "desc": "For wall cracks", "category": "adhesives", "img": "🧴" },
    { "id": 422, "name": "Roof Sealant - 1L", "price": 650, "desc": "Waterproof roofing", "category": "adhesives", "img": "💧" },
    { "id": 423, "name": "Construction Adhesive - 500ml", "price": 580, "desc": "Heavy duty", "category": "adhesives", "img": "🧴" },
    { "id": 424, "name": "Floor Leveling Compound - 20kg", "price": 1200, "desc": "Self-leveling", "category": "adhesives", "img": "🧴" }
]

all_products = set(
    [item['id'] for item in indoorProducts + outdoorProducts + toolsProducts + electricalProducts + adhesivesProducts]
)

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY, name TEXT, price REAL, desc TEXT, category TEXT, img TEXT)''')
    
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, order_number TEXT, customer_phone TEXT, items TEXT, total_amount REAL, payment_method TEXT, status TEXT, created_at TEXT)''')
    
    # Check if products already inserted
    c.execute('SELECT count(*) FROM products')
    count = c.fetchone()[0]
    if count == 0:
        products_to_insert = indoorProducts + outdoorProducts + toolsProducts + electricalProducts + adhesivesProducts
        for p in products_to_insert:
            c.execute('INSERT INTO products (id, name, price, desc, category, img) VALUES (?, ?, ?, ?, ?, ?)',
                      (p['id'], p['name'], p['price'], p['desc'], p['category'], p['img']))
        conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")
