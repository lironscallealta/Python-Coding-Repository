from data import resources, MENU
def updating_resources(coffee_selection: str):

    water = resources["water"] 
    coffe = resources["coffee"]
    milk = resources["milk"]

    resources_selection = list(MENU[coffee_selection]["ingredients"].keys())
    print(MENU[coffee_selection]["ingredients"]["water"])
    print("------",resources_selection)
    
    #print(water, coffee, milk)
    iteration = 0
    for resource in resources:
        
        
        resources[resource] = resources[resource] - resources_selection[iteration]

    print(resources)
        
        

updating_resources("latte")
