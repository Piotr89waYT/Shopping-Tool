# Shopping Tool v1

basket = {
    1: {"Płatne": 0, "Gratis": 0},
    2: {"Płatne": 0, "Gratis": 0},
}

# Select day 1-7 = mon to sun
def dayselect():
    print(' Witam Klienta')
    daychoice = int(input(" Jaki mamy dzien?: (Od 1-7) "))
    return daychoice >= 6
        
 
# Ability to add as many products to the basket as the customer wants.
def basketLogic(is_weekend, basket):
    while True:
        
        #Global cos when I return it comes as undefind

        #lists the products that can be added to the basket    
        print('''
    Produkty:

    1: Pomarańcze: 2.00 zł za sztukę
    2: Pomidory: 0.57 zł za sztukę
        ''')

        # Checks if it's weekend and then prints offer and that days promotion
        print("Dzisiejsza oferta: ")
        if is_weekend:
            print("Pomidory 1+1, kup 1, drugi gratis")
        else:
            print("Pomarańcze 5+2, Kup 5 dostań 2 gratis")
        

        # Asks for product    
        basket_input = (input("Jaki chcesz product?: (1, 2 or koniec): ")).strip().lower()

        if basket_input == "koniec":
            showBasket(basket)
            return # exit function

        try:
            product_id = int(basket_input)
        except ValueError:
            print('''
    Podaj numer produktu:
    1: Pomarańcze: 2.00 zł za sztukę
    2: Pomidory: 0.57 zł za sztukę
    Koniec: 
                ''')
            continue
                
    # Error handle: If the user inputs a invalid option then the program is ment to inform him of the error and allow the user for a extra input
        qty = int(input("Ile sztuk?: "))
        if qty <= 0:
            print("Ilość musi być większa od 0")
            continue
                
        # Limit for how many extra items can be taken
        promo_limit = 0
               
        # Checks what promotion is on and then sets the limits and promotion match accordingly
        if is_weekend and product_id == 2:
            promo_limit = 10
            free = min(qty, promo_limit)
        elif not is_weekend and product_id == 1:
            promo_limit = 6
            free = (qty // 7)* 2
            free = min(qty, promo_limit)
        else:
            free = 0

        # Stores the free items
        free = min(free, promo_limit)
        # Stores paid items
        paid_qty = qty
        total_items = qty + free
        # total items
        total_items = qty + free

        # Update the basket
        basket[product_id]["Płatne"] += qty
        basket[product_id]["Gratis"] += free
        
        
        print(f"W koszyku znajduje sie {total_items} produktów")
        print(basket[product_id])

        # Puts the dict into variable so we can access in receipt
        basket_promo = basket[product_id]
        
def showBasket(basket):
    print("\n=== ZAWARTOŚĆ KOSZYKA ===")

    #Makes sure basket is not empty, if it is ERROR
    if not basket:
        print("Koszyk jest pusty")
        return

    #Defines all the product IDs to names
    product_name = {
        1: "Pomarańcze",
        2: "Pomidory"
    }

    total_items = 0

    for product_id, data in basket.items():
        paid = data["Płatne"]
        free = data["Gratis"]
        total = paid + free

        total_items += total
    
        print(f"\n{product_name[product_id]}:")
        print(f"  Płatne: {paid}")
        print(f"  Gratis: {free}")
        print(f"  Razem:  {total}")

    print(f"\nŁącznie produktów w koszyku: {total_items}")
    print("=" * 25)

    printRecepit = input("Wydrukować paragon?: [Y/N] ").lower()

    if printRecepit == 'y':
        recepit(basket)
    elif printRecepit == 'n':
        print("aha")

# Recepit

def recepit(basket):

    #Information on the products and how much they cost
    product_info = {
        1: {"name": "Pomarańcze", "price": 2.00},
        2: {"name": "Pomidory", "price": 0.57}
    }

    total_items = 0
    total_cost = 0

    for product_id, data in basket.items():
        paid = data["Płatne"]
        free = data["Gratis"]
        total = paid + free

        if paid == 0 and free == 0:
            continue # Skip products not bought

        #Gets prices and names of the product
        price = product_info[product_id]["price"]
        name = product_info[product_id]["name"]

        #Calculates the price of the paid products
        line_cost = paid * price
        total_cost += line_cost

        print(f"\n{name}")
        print(f"  Płatne: {paid}")
        print(f"  Gratis: {free}")
        print(f"  Cena: {price:.2f} zł")
        print(f"  Wartość: {line_cost:.2f} zł")

    print("\n-------------------")
    print(f"DO ZAPŁATY: {total_cost:.2f} zł")
    print("===================")

def run_app():
    is_weekend = dayselect()
    basketLogic(is_weekend, basket)
    showBasket(basket)
    recepit(basket)

if __name__ == "__main__":
    run_app()