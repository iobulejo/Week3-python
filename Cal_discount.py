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
    # Apply discount only if it is 20% or higher
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        # No discount applied if below threshold
        return price


# --- Main program execution ---

# Prompt the user to enter the original price
price = float(input("Enter the original price: "))

# Prompt the user to enter the discount percentage
discount_percent = float(input("Enter the discount percentage: "))

# Calculate the final price using the calculate_discount function
final_price = calculate_discount(price, discount_percent)

# Display the result to the user
if final_price != price:
    # Discount applied
    print(f"Final price after discount: {final_price}")
else:
    # No discount applied
    print(f"No discount applied. Original price: {price}")