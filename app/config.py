# 4. Config and menu (prices typed from the official PDF; check them)
MODEL = 'gemini-3.5-flash-lite'
EMBED_MODEL = 'gemini-embedding-001'
SST = 0.15                       # printed on the menu
OPEN, LAST_SLOT = '16:30', '23:30'   # open 4:30 PM-1 AM; 90 min booking
# DEMO ASSUMPTIONS (not official Kababjees data)
DELIVERY_AREAS = ['dha', 'clifton']
DELIVERY_FEE = 200
TABLES = {1: 2, 2: 2, 3: 4, 4: 4, 5: 4, 6: 6, 7: 6, 8: 10}
POLICIES = """Restaurant: Kababjees Do Darya, Abdul Sattar Edhi Avenue (Sea View Road), DHA Phase 8, Karachi. Phone 021-111-666-111.

Hours: 4:30 PM to 1:00 AM daily (from web listings; confirm by phone). All menu prices exclude 15% SST.

DEMO delivery policy: delivery only in DHA and Clifton, fee Rs 200.

DEMO reservation policy: 90 minutes per booking, first slot 4:30 PM, last slot 11:30 PM. Tables seat up to 10.

DEMO cancellation and complaints: customers need their ID and email. This app is a university demo and is not connected to the restaurant.

Allergens: no verified allergen information is available; ask restaurant staff."""

# category: name=price ; a/b@X/Y means two sizes
MENU = """
Starters: Cheese Naan=990; Spicy Mexican Wings=1190; Honey Mustard Wings=1190; Dynamite Wings=1190; BBQ Wings=1190; Korean Wings=1190; Supreme Nachos=1990; Finger Fish=1500; Fish & Chips=1500; Dhaka Fish=1390; Dhaka Chicken=1290; Dynamite Chicken=1190; Dynamite Prawn=1450; Special Prawn Tempura=1590; Peri Bites=1090; Hummus=900; French Fries=550; Cheesy Fries=650; Masala Fries=550; Mayo Garlic Fries=550; Stuffed Chicken Strips=1090
Salads: Fresh Green Salad=375; Russian Salad=1290; Raita=375
Soups: Hot & Sour Soup Red=450; Hot & Sour Soup White=450; Chicken Corn Soup=450; Cream of Chicken Soup=550; Sea Food Chowder=690
Burgers and Sandwiches: Zinger Burger=1290; Beef Burger=1290; Chicken Burger=1290; Chicken BBQ Burger=1290; Club Sandwich=1490; Grilled Chicken Sandwich=1490
Beef Steaks: Moroccan Beef Steak=2850; Mushroom Beef Steak=2850; Tarragon Beef Steak=2850; Pepper Beef Steak=2850; Hawaiian Beef Steak=2850; American Beef Steak=2850; Kababjees Fire Beef Steak=2850
Chicken Steaks: Moroccan Chicken Steak=1990; Mushroom Chicken Steak=1990; Tarragon Chicken Steak=1990; Pepper Chicken Steak=1990; Hawaiian Chicken Steak=1990; American Chicken Steak=1990; Kababjees Fire Chicken Steak=1990
Chinese with Fried Rice: Chicken Chilli Dry=1920; Chicken Chilli Gravy=1920; Chicken Manchurian=1920; Kungpao Chicken=1920; Cashewnut Chicken=1920; Schezwan Chicken=1920; Honey Chicken=1920; Manglaion Chicken=1920; Korean Spicy Chicken=1920; Spicy Garlic Chicken=1920; Chicken with Oyster Sauce=1920; Sizzling Chicken=1920; Korean Red Sauce Chicken=1920; Chicken Shashlik=1920; Blackpepper Chicken=1920; Basil Chicken=1920; Thai Red Curry=1920; Thai Green Curry=1920; Beef Chilli Dry=2190; Kungpao Beef=2190; Sizzling Beef=2190; Bejing Beef=2190; Manglaion Beef=2190; Beef with Oyster Sauce=2190; Basil Prawn=2190; Kungpao Prawn=2190; Prawn Chilli Dry=2190; Thai Spicy Prawn=2190; Fish Chilli Dry=2190
Arabic: Chicken Mandi=1990/3690@Regular/Full; Mutton Mandi=3400/5990@Regular/Full; Chicken Madbee=1990/3690@Regular/Full; Mutton Madbee=3400/5990@Regular/Full
Rice and Noodles: Chicken Fried Rice=990; Egg Fried Rice=850; Vegetable Fried Rice=850; Masala Fried Rice=1190; Chicken Chowmein=1490; Vegetable Chowmein=1390; Special Chowmein=1590; Spicy Szechuan Chowmein=1590
Pasta: Chicken Alfredo=1690; Pesto Chicken Pasta=1690; Parmesan Chicken Pasta=1690; Spicy Shrimp Fettuccine=1690; Spicy Chicken Alfredo=1690
Afghani: Afghani Boti=1590/3090@6 Seekh/12 Seekh
Barbecue: Chicken Behari Boti=1550; Karachi Malai Boti=1550; Lahori Malai Boti=1550; Chicken Tikka=790; Chicken Malai Tikka=850; Chicken Bihari Tikka=750; Tandoori Chicken Boti=1490; Chicken Afghani Boti=1390; Chicken Chargha BBQ=2750; Beef Behari Boti=1600; Mutton Chops Namkeen=2750; Mutton Chops Masala=2750; Mutton Ribs=2950/5290@Half/Full; Fish Tikka=1590; Grilled BBQ Fish=3690; Red Snapper BBQ=4890; Red Snapper Fried=4890; Lebanese Boneless Boti=1490; Turk Tikkah Boti=1490
Kabab: Mutton Rango Kabab=1690; Mutton Cheese Kabab=1790; Mutton Sizzling Kabab=1990; 1 Meter Rango Kabab=3700; 1 Meter Reshmi Kabab=3500; Chicken Turkish Kabab=1500; Beef Seekh Kabab=1500; Beef Gola Kabab=1500; Beef Chullu Kabab=1690; Chicken Spicy Kabab=1500; Chicken Reshmi Kabab=1500; Chicken Malai Kabab=1500; Chicken Cheese Kabab=1500
Platters: Family Platter=19990; BBQ Kabab Platter=4900; Turk Boti Kabab Platter=3900; BBQ Mix Platter=10590
Karahi and Tawa: Chicken Peshawari Karahi=2350/3350@Half/Full; Chicken White Karahi=2350/3350@Half/Full; Chicken Shinwari Karahi=2350/3350@Half/Full; Mutton Peshawari Karahi=3200/5200@Half/Full; Mutton White Karahi=3200/5200@Half/Full; Mutton Shinwari Karahi=3200/5200@Half/Full; Brain Tawa Masala=2150; Mutton Tawa Qeema=1890; Mix Kata Kat=2240; Chicken Tawa Qeema=1490
Handi: Paneer Reshmi Handi=2890; Prawn Handi=2890; Palak Paneer=1890; Chicken Makhni Handi=2590; Daal Makhni Handi=1690; Mix Vegetable Handi=1690
Tandoor: Plain Naan=95; Roghni Naan=195; Puri Paratha=195; Garlic Naan=195; Whole Wheat Naan=145; Chapatti=90; Kandhari Naan=395
Mojitos: Kiwi Kiss Mojito=750; Tipsy Tiki Mojito=750; Pineapple Express Mojito=750; Ocean Breeze Mojito=750; Peachy Keen Mojito=750; Strawberry Fields Mojito=750; Blackberry Mojito=750; Passion Madness Mojito=750; Red Bull Moctail=900
Slush: Red and White Slush=690; Lemon Mint Slush=690; Ginger Mint Slush=690; Green Apple Slush=690; Mint Margarita Slush=750; Ocean Blue Slush=690; Kiss on Beach Slush=750; Kababjees Special Slush=900
Shakes: Lotus Cheese Shake=950; Chocolate Shake=860; Strawberry Cheese Shake=860; Kit Kat Shake=900; Pina Colada=700; Mix Berry Smoothie=900; Strawberry Smoothie=750; Banana Smoothie=750
Iced Tea: Passion Iced Tea=650; Peach Iced Tea=650; Lemon Iced Tea=650; Strawberry Iced Tea=650
Coffee: Cappuccino=550; Latte=550; Americano=495; Macchiato=560; Cafe Moccha=590; Spanish Latte=560; Black Coffee=375; Espresso=450; Iced Latte=590; Iced Moccha=740; Iced Vanilla Latte=740; Iced Caramel Latte=740; Iced Spanish Latte=740; Lotus Iced Latte=740; Coffee Moccha=750; Vanilla Frappe=760; Caramel Frappe=750; Lotus Frappe=1040; Moccha Frappe=860; Salted Caramel Frappe=750
Drinks: Soft Drink=190; Soft Drink Diet=190; Fresh Lime=280; Mineral Water Small=100; Mineral Water Large=170; Lemon Grass Tea=370; Elaichi Tea=370; Doodh Patti Tea=370; Kashmiri Tea=550; Lassi=450
Desserts: Chocolate Cake Slice=525; Nutella Brownie=450; Ferrero Rocher Cake Slice=525; Ice Cream=375; Molten Lava with Ice Cream=590; Red Velvet Cake Slice=525; New York Cheese Cake Slice=525; Kulfi=320; Kunafa=990
Juices: Apple Juice=550; Orange Juice=550; Grape Fruit Juice=550; Pomegranate Juice=550; Sugarcane Juice=550; Watermelon Juice=550; Falsa Juice=550
"""
