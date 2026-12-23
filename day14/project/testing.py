from data import resources, MENU
def updating_resources(coffee_selection: str):

    order_ingredients = list(MENU[coffee_selection]["ingredients"].keys())
    # for x in MENU:
    #     pass
        #print(MENU[coffee_selection]["ingredients"][i])


    for index in range(len(order_ingredients)):
   
        ingredient = order_ingredients[index]
        
        print(f"{ingredient} - {resources[ingredient]} - {MENU[coffee_selection]["ingredients"][ingredient]} ")
        index += 1

        
        

updating_resources("espresso")
