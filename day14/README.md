# Day 14 · Coffee Machine

## Project overview

Build a coffee machine program that can serve espresso, latte, and cappuccino. The machine should keep track of its ingredients and money while it serves multiple customers.

## Requirements

1. **Prompt for a drink**
   - Ask: `What would you like? (espresso/latte/cappuccino):`
   - Use the customer's choice to decide what the machine should do.
   - Show the prompt again after each completed action so the next customer can order.

2. **Turn off the machine**
   - Entering `off` at the prompt should stop the program.
   - Treat `off` as a maintenance command.

3. **Print a resource report**
   - Entering `report` should display the current resources and money.

   Example:

   ```text
   Water: 100ml
   Milk: 50ml
   Coffee: 76g
   Money: $2.5
   ```

4. **Check available resources**
   - Before making a drink, check that the machine has enough of every required ingredient.
   - If an ingredient is insufficient, do not make the drink. Print a message such as `Sorry, there is not enough water.`
   - Apply the same check to milk and coffee.

5. **Process coins**
   - If there are enough ingredients, ask the customer to insert coins.
   - Coin values:
     - Quarter: `$0.25`
     - Dime: `$0.10`
     - Nickel: `$0.05`
     - Penny: `$0.01`
   - Add the value of all inserted coins.

   Example: 1 quarter, 2 dimes, 1 nickel, and 2 pennies total `$0.52`.

6. **Check the payment**
   - If the customer has not paid enough, print `Sorry, that's not enough money. Money refunded.`
   - If the payment is enough, add the drink's price to the machine's money.
   - If the customer paid too much, return the difference as change, rounded to two decimal places.

   Example: `Here is $2.45 in change.`

7. **Make the coffee**
   - After a successful payment, subtract the drink's ingredients from the machine's resources.
   - Then tell the customer which drink was made, for example: `Here is your latte. Enjoy!`

   Example resource report before and after buying a latte:

   ```text
   Before:
   Water: 300ml
   Milk: 200ml
   Coffee: 100g
   Money: $0

   After:
   Water: 100ml
   Milk: 50ml
   Coffee: 76g
   Money: $2.5
   ```

## Project files

- [`main.py`](project/main.py) — starts the program.
- [`logic.py`](project/logic.py) — handles the menu, orders, payments, and machine settings.
- [`data.py`](project/data.py) — drink recipes and starting resources.
- [`art.py`](project/art.py) — coffee machine ASCII art.

## Run the project

From the repository's root folder, run:

```bash
python day14/project/main.py
```
