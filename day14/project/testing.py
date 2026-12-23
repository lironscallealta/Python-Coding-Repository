from data import resources, MENU
def updating_resources(coffee_selection: str):
    #discount_resources = MENU[coffee_selection]["ingredients"]
    water = resources["water"] 
    coffe = resources["coffee"]
    milk = resources["milk"]

    resources_selection = list(MENU[coffee_selection]["ingredients"].keys())
    print("------",resources_selection)
    #print(water, coffee, milk)
    for i in MENU:
        
        #discount_resources = MENU[coffee_selection]["ingredients"].get("coffee")
        
        print(i)

updating_resources("latte")
