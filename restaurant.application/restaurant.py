
tables = {
    "Table-1": {"status": "F", "customer_count": 0, "orders": []},
    "Table-2": {"status": "F", "customer_count": 0, "orders": []},
    "Table-3": {"status": "F", "customer_count": 0, "orders": []},
    "Table-4": {"status": "F", "customer_count": 0, "orders": []},
    "Table-5": {"status": "F", "customer_count": 0, "orders": []}
}

soups = {"Lentil Soup": 7, "Ezogelin Soup": 7, "Yayla Soup": 6, "Tarhana Soup": 8, "Vegetable Soup": 6}
fish = {"Whiting": 27, "Bonito": 32, "Sea Bream": 40, "Sea Bass": 45, "Salmon": 50}
meat = {"Chop": 56, "Steak": 60, "Chicken Kebab": 35, "Meatballs": 28, "Roast Beef": 65}
pasta = {"Spaghetti": 25, "Fettuccine": 30, "Lasagna": 35, "Four Cheese Pasta": 28, "Penne": 26}
salads = {"Caesar": 20, "Mediterranean": 18, "Shepherd": 15, "Green": 12, "Tuna Salad": 25}
drinks = {"Cola": 7, "Ayran": 7, "Turnip Juice": 7, "Water": 2, "Fanta": 7}

menu = {
    "Soups": soups,
    "Fish": fish,
    "Meat": meat,
    "Pasta": pasta,
    "Salads": salads,
    "Drinks": drinks
}

group_size = 0

def show_tables(tables):
    for table, information in tables.items():
        print(f"{table}: {'Empty' if information['status']=='F' else 'Occupied'}")

def select_table(tables, group_size):
    available_tables = [table for table, information in tables.items() if information['status']=='F' and information['customer_count'] == 0]
    if not available_tables:
        print("All tables are full!")
        return None
    
    chosen_table = available_tables[0]
    tables[chosen_table]['status'] = 'D'
    tables[chosen_table]['customer_count'] = group_size
    print(f"{chosen_table} assigned to your group.")
    return chosen_table

def show_menu(menu):
    for category, items in menu.items():
        print(f"\n{category}:")
        for name, price in items.items():
            print(f"- {name}: {price}")
            
def take_order(menu,table_info):
    for i in range(table_info['customer_count']):
        print(f"\nCustomer {i+1}'s turn to order:")
        while True:
            category = input("Choose a category: ").title()
            if category not in menu:
                print("Invalid category. Try again.")
                continue
            show_menu({category: menu[category]})
            item = input("Choose a product (or type 'done' to finish): ").title()
            if item.lower() == 'done':
                break
            if item not in menu[category]:
                print("Invalid item. Try again.")
                continue
            table_info['orders'].append({item: menu[category][item]})
            print(f"{item} added to your order.")
    
def calculate_bill(table_info):
    total = sum(price for order in table_info['orders'] for price in order.values())
    if total > 1000:
        discount = total * 0.1
        print(f"Total: {total} $ | Discounted: {total - discount} $")
    else:
        print(f"Total: {total} $")
    
    
    
while True:
    new_customer = input("Has a new customer arrived?(Yes/No)\n").lower()
    if new_customer == "yes":
        group_size = int(input("How many people have been arrived?"))
        show_tables(tables)
        chosen_table = select_table(tables, group_size)
        if chosen_table:
            take_order(menu, tables[chosen_table])
            calculate_bill(tables[chosen_table])
        
    elif new_customer == "no":   
        print("Waiting for new customers...")
    else:
        print("Please answer 'yes' or 'no'.")