import json
import re

text = """
🍵 Oriental Soups (6)
Table
#	Item	Price	Type	Customizable
1	Veg Classy Soup	₹299	🟢 Veg	No
2	Veg Hot & Pot Soup	₹310	🟢 Veg	No
3	Cream Of Mushroom Soup	₹350	🟢 Veg	No
4	Broccoli & Almond Soup	₹370	🟢 Veg	No
5	Non-Veg Hot & Pot Soup	₹350	🔴 Non-Veg	No
6	Cream Of Chicken Soup	₹390	🔴 Non-Veg	No
🥗 Healthy Salads (5)
Table
#	Item	Price	Type	Customizable
1	Babka Veg Caesar Salad	₹450	🟢 Veg	✅ Yes
2	Veg Warm Pesto	₹450	🟢 Veg	✅ Yes
3	Fruit Salad	₹420	🟢 Veg	No
4	Babka Non-Veg Caesar Salad	₹499	🔴 Non-Veg	✅ Yes
5	Non-Veg Warm Pesto	₹550	🔴 Non-Veg	✅ Yes
🥢 Pan Asian Starters (9)
Table
#	Item	Price	Type	Customizable
1	Tempura Fried Chilli Mushroom	₹450	🟢 Veg	No
2	Chilli Paneer	₹475	🟢 Veg	No
3	Paneer 65	₹475	🟢 Veg	No
4	Chilli Egg	₹410	🟡 Egg	No
🍳 Egg Starter (3)
Table
#	Item	Price	Type	Customizable
1	Plain Omelette	₹340	🟡 Egg	No
2	Masala Omelette	₹380	🟡 Egg	No
3	Scrambled Eggs	₹410	🟡 Egg	No
🥬 Veg Appetizers (6)
Table
#	Item	Price	Type	Customizable
1	Garlic Bread	₹240	🟢 Veg	✅ Yes
2	Broccoli & Cheder Croquet	₹420	🟢 Veg	✅ Yes
🍗 Non Veg Appetizers (7)
Table
#	Item	Price	Type	Customizable
1	Chicken & Cheese Garlic Bread	₹450	🔴 Non-Veg	✅ Yes
2	Crispy Fried Chicken Chips	₹499	🔴 Non-Veg	✅ Yes
3	Jamaican Grill Chicken	₹520	🔴 Non-Veg	✅ Yes
4	Peri Peri Chicken Supreme	₹499	🔴 Non-Veg	✅ Yes
5	Masala Fish Fingers	₹499	🔴 Non-Veg	No
🍔 Burgers (3)
Table
#	Item	Price	Type	Customizable
1	Crunchy Paneer Burger	₹470	🟢 Veg	✅ Yes
2	Veg Smashed Burger	₹430	🟢 Veg	✅ Yes
3	Spicy Crispy Chicken Burger	₹470	🔴 Non-Veg	✅ Yes
🍕 Pizzas (8)
Table
#	Item	Price	Type	Customizable
1	Margherita Pizza [Regular]	₹430	🟢 Veg	✅ Yes
2	Four Cheese Pizza [Regular]	₹480	🟢 Veg	✅ Yes
3	Exotic Veg Pizza	₹470	🟢 Veg	✅ Yes
4	Spicy Paneer Pizza [Regular]	₹470	🟢 Veg	✅ Yes
5	Chicken 65 Pizza	₹470	🔴 Non-Veg	✅ Yes
6	Puff Pizza Keema [Regular]	₹560	🔴 Non-Veg	✅ Yes
🍝 Pasta & Lasagna (2)
Table
#	Item	Price	Type	Customizable
1	Penne Veg Pasta	₹450	🟢 Veg	✅ Yes
2	Penne - Non-Veg Pasta	₹499	🔴 Non-Veg	✅ Yes
🥪 Between The Bread (7)
Table
#	Item	Price	Type	Customizable
1	Grilled Veg Sandwich	₹390	🟢 Veg	✅ Yes
2	High Protien Veg Sandwich (Spinach & Corn)	₹390	🟢 Veg	✅ Yes
3	Spicy Panner Grilled Sandwich	₹399	🟢 Veg	✅ Yes
4	Veg Avocado Toast	₹390	🟢 Veg	✅ Yes
5	Grilled Cheese & Egg Sandwich	₹310	🟡 Egg	✅ Yes
🍜 Pan Asian Maincourse (8)
Table
#	Item	Price	Type	Customizable
1	Veg Fried Rice	₹390	🟢 Veg	✅ Yes
2	Veg Noodles	₹400	🟢 Veg	✅ Yes
3	Chilli Chicken Wet	₹420	🔴 Non-Veg	✅ Yes
4	Egg Fried Rice	₹400	🟡 Egg	✅ Yes
5	Chicken Fried Rice	₹450	🔴 Non-Veg	✅ Yes
6	Chicken Noodles	₹450	🔴 Non-Veg	✅ Yes
🥩 Protein + Main Course (7)
Table
#	Item	Price	Type	Customizable
1	Cottage Cheese Steak	₹550	🟢 Veg	✅ Yes
2	Andhra Veg Pulao	₹470	🟢 Veg	✅ Yes
3	Grilled Chicken Fillet	₹550	🔴 Non-Veg	✅ Yes
4	Mutton Kheema Pulao	₹520	🔴 Non-Veg	✅ Yes
5	Sesame Chicken Rice Bowl	₹550	🔴 Non-Veg	No
🍰 Desserts (1)
Table
#	Item	Price	Type	Customizable
1	Brownie	₹220	🟢 Veg	No
🫖 Hot Teas
Table
#	Item	Price	Type	Customizable
1	Masala Black Tea	₹220	🟢 Veg	No
🍫 Hot Chocolate (2)
Table
#	Item	Price	Type	Customizable
1	Melted Hot Chocolate	₹240	🟢 Veg	✅ Yes
2	Belgian Hot Chocolate Rush	₹420	🟢 Veg	✅ Yes
☕ Hot Beverages (12)
Table
#	Item	Price	Type	Customizable
1	Espresso	₹150	🟢 Veg	No
2	Americano	₹200	🟢 Veg	No
3	Cappuccino	₹230	🟢 Veg	✅ Yes
4	Latte	₹240	🟢 Veg	✅ Yes
5	Mocha	₹260	🟢 Veg	✅ Yes
6	Affogato	₹260	🟢 Veg	✅ Yes
7	Spanish Latte	₹260	🟢 Veg	✅ Yes
8	Pour Over Coffee	₹290	🟢 Veg	✅ Yes
9	Nutella Cappuccino	₹270	🟢 Veg	✅ Yes
🧊 Cold Brews By Roast (14)
Table
#	Item	Price	Type	Customizable
1	Vietnamese Latte	₹300	🟢 Veg	✅ Yes
2	Plain Cold Brew	₹270	🟢 Veg	✅ Yes
3	Berry Cream Cold Brew	₹300	🟢 Veg	✅ Yes
4	Lemon Iced Tea	₹199	🟢 Veg	✅ Yes
5	Peach Iced Tea	₹199	🟢 Veg	✅ Yes
6	Iced Americano	₹200	🟢 Veg	✅ Yes
7	Iced Cappuccino	₹250	🟢 Veg	✅ Yes
8	Iced Latte	₹270	🟢 Veg	✅ Yes
9	Iced Mocha	₹300	🟢 Veg	✅ Yes
10	Cold Frappe	₹310	🟢 Veg	✅ Yes
11	Irish Mocha Frappe	₹330	🟢 Veg	✅ Yes
12	Iced Tiramisu Latte	₹340	🟢 Veg	✅ Yes
13	Browine Cold Frappe	₹340	🟢 Veg	✅ Yes
14	Biscoff Cold Frappe	₹320	🟢 Veg	✅ Yes
🥤 Cold-Pressed Juices (4)
Table
#	Item	Price	Type	Customizable
1	Abc(Apple,Beetroot,Carrot Juice	₹270	🟢 Veg	✅ Yes
2	Beetroot Ginger Kombucha	₹229	🟢 Veg	✅ Yes
3	Carrot Orange Ginger Juice	₹270	🟢 Veg	✅ Yes
4	Fresh Watermelon Juice	₹250	🟢 Veg	✅ Yes
🌅 Refreshing Coffee (4)
Table
#	Item	Price	Type	Customizable
1	Sunrise Espresso	₹330	🟢 Veg	✅ Yes
2	Blue Monster Espresso	₹350	🟢 Veg	✅ Yes
3	Cranberry Espresso	₹330	🟢 Veg	✅ Yes
4	Tonic Espreso	₹330	🟢 Veg	✅ Yes
🥤 Shakes (6)
Table
#	Item	Price	Type	Customizable
1	Belgium Dark Chocolate Shake	₹330	🟢 Veg	✅ Yes
2	Oreo Shake	₹360	🟢 Veg	✅ Yes
3	Strawberry Cookie Shake	₹330	🟢 Veg	✅ Yes
4	Protein Shake	₹330	🟢 Veg	✅ Yes
5	Fresh Blue Berry Milk Shake	₹310	🟢 Veg	✅ Yes
6	American Brownee Shake	₹350	🟢 Veg	✅ Yes
🍧 Slush & Smoothies (4)
Table
#	Item	Price	Type	Customizable
1	Mango Slush	₹250	🟢 Veg	✅ Yes
2	Berry Slush	₹250	🟢 Veg	✅ Yes
3	Mix Berry Smoothie	₹280	🟢 Veg	✅ Yes
4	Mango Smoothie	₹280	🟢 Veg	✅ Yes
🍹 Mocktails (17)
Table
#	Item	Price	Type	Customizable
1	First Love	₹300	🟢 Veg	✅ Yes
2	Kala Jamun Mojito	₹299	🟢 Veg	✅ Yes
3	Fresh Lime Soda (Salt)	₹90	🟢 Veg	✅ Yes
4	Fresh Lime Soda - Sweet Salt Both	₹90	🟢 Veg	✅ Yes
5	Fresh Lime Soda (Sweet)	₹90	🟢 Veg	✅ Yes
6	Green Apple Mojito	₹290	🟢 Veg	✅ Yes
7	Mango Mojito	₹290	🟢 Veg	✅ Yes
8	Blue Lagoon	₹250	🟢 Veg	✅ Yes
9	Blueberry Mojito	₹290	🟢 Veg	✅ Yes
10	Cranberry Cooler	₹290	🟢 Veg	✅ Yes
11	Cucumber Cooler	₹290	🟢 Veg	✅ Yes
12	Fruit Punch	₹300	🟢 Veg	✅ Yes
13	Virgin Mojito	₹290	🟢 Veg	✅ Yes
14	Virgin Pinnacolada	₹290	🟢 Veg	✅ Yes
15	Watermelon Cooler	₹290	🟢 Veg	✅ Yes
16	Desi Tangi Twist	₹330	🟢 Veg	✅ Yes
🥤 Aerated Drinks (4)
Table
#	Item	Price	Type	Customizable
1	Vedica Himalayan Spring Water	₹30	🟢 Veg	No
2	Bottled Water	₹25	🟢 Veg	No
3	Coke Can [330ml]	₹90	🟢 Veg	No
4	Red Bull [250ml]	₹180	🟢 Veg	No
🥭 Mango Mania (1)
Table
#	Item	Price	Type	Customizable
1	Mango Smoothie	₹299	🟢 Veg	No
"""

lines = text.strip().split('\n')
menu_data = []
current_category = None

image_placeholders = [
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=200&q=80",
    "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?auto=format&fit=crop&w=200&q=80",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=200&q=80",
    "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?auto=format&fit=crop&w=200&q=80",
    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?auto=format&fit=crop&w=200&q=80",
    "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=200&q=80"
]
img_idx = 0

for line in lines:
    line = line.strip()
    if not line: continue
    
    if line.startswith('Table') or line.startswith('#'):
        continue
        
    # Check if category
    # Format: "🍵 Oriental Soups (6)"
    if re.match(r'^.+ \(\d+\)?$', line) or 'Hot Teas' in line:
        # Category
        name_part = re.sub(r'\(\d+\)', '', line).strip()
        # Remove emoji from start if exists
        name_clean = re.sub(r'^[^\w\s]+', '', name_part).strip()
        cat_id = name_clean.lower().replace(' ', '-')
        
        current_category = {
            "id": cat_id,
            "name": name_clean,
            "itemCount": 0,
            "items": []
        }
        menu_data.append(current_category)
    else:
        # Item line
        # Format: "1 Veg Classy Soup ₹299 🟢 Veg No"
        parts = line.split('\t')
        if len(parts) >= 5:
            # try to parse
            index = parts[0]
            name = parts[1]
            price_str = parts[2].replace('₹', '').strip()
            price = float(price_str) if price_str.isdigit() else 0
            type_str = parts[3]
            customizable_str = parts[4]
            
            is_veg = 'Veg' in type_str and 'Non-Veg' not in type_str
            is_egg = 'Egg' in type_str
            is_custom = 'Yes' in customizable_str
            
            item_id = name.lower().replace(' ', '-').replace('[', '').replace(']', '')
            item_id = re.sub(r'[^a-z0-9\-]', '', item_id)
            
            img = image_placeholders[img_idx % len(image_placeholders)]
            img_idx += 1
            
            item_obj = {
                "id": item_id,
                "name": name,
                "price": price,
                "description": name + " with fresh ingredients, prepared to perfection.",
                "isVeg": is_veg,
                "isEgg": is_egg,
                "image": img,
                "isCustomizable": is_custom
            }
            
            current_category["items"].append(item_obj)
            current_category["itemCount"] = len(current_category["items"])

js_content = "export const menuData = " + json.dumps(menu_data, indent=2) + ";"

with open('src/data/menuData.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
    
print("Menu generated successfully!")
