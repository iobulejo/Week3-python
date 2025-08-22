# Week3-python
# Discount Calculator

This Python program calculates the final price of an item after applying a discount.  
The discount is only applied if it is **20% or higher**; otherwise, the original price is returned.

---

## Features
- Accepts user input for the **original price** and **discount percentage**.
- Applies the discount only if the percentage is `>= 20%`.
- Outputs either:
  - The **discounted final price**, or
  - A message stating that no discount has been applied.

---

## How It Works
1. The program prompts the user for:
   - Original price of the item
   - Discount percentage
2. It calls the `calculate_discount` function:
   - If the discount is **20% or more**, the final price is calculated.
   - If the discount is less than 20%, the original price is kept.
3. The result is displayed to the user.

---

## Code Overview

```python
def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Parameters:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage to apply.

    Returns:
        float: The final price after applying the discount if 
               the discount is 20% or more, otherwise returns the original price.
    """
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price
