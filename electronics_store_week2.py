#Week 2 Assignment: [Checkout system for Electronics Strore]
#Variant: [1.1]
#Student Name: [O'g'iljon Otajanova]
#Date: [15.10.2025]
#Description: [This chechkout system asks for user to enter the items, prices and quantity of all items they bought from store. Then, it calculates if users have eligibility for discounts(membership, bulk buying, loyalty)]
 
print("="*40)
print('Checkout system for Electronics Strore')
print('='*40)
print("\nEnter details for 3 electronic items:")
item1_name = input('Enter the name of 1st item: ')
item1_quantity = int(input('Enter 1st item quantity: '))
item1_price = float(input('Enter the price of 1st item: '))
print('------')
item2_name = input('Enter the name of 2nd item: ')
item2_quantity = int(input('Enter 2nd item quantity: '))
item2_price = float(input('Enter the price of 2nd item: '))
print('------')
item3_name = input('Enter the name of 3rd item: ')
item3_quantity = int(input('Enter 3rd item quantity: '))
item3_price = float(input('Enter the price of 3rd item: '))
print('------')
item1_total = item1_quantity * item1_price
item2_total = item2_quantity * item2_price
item3_total = item3_quantity * item3_price

subtotal = item1_price + item2_price + item3_price
total_items = item1_quantity + item2_quantity + item3_quantity

print('*' * 40)
print('CUSTOMER INFORMATION:')
print('*' * 40)
name = str(input('Enter your name: '))
total_previous_purchases = float(input('Enter your total previous purchases: '))
is_member = input('Are you member?(yes/no): ').lower() == 'yes'

member_eligible = is_member
bulk_eligible = total_items > 5
loyalty_eligible = total_previous_purchases>=1000000

member_discount = member_eligible * 0.10 * subtotal
bulk_discount = bulk_eligible * 0.05 * (subtotal - member_discount)
loyalty_discount = loyalty_eligible * 0.03 * (subtotal - member_discount - bulk_discount)
total_discounts = member_discount + bulk_discount + loyalty_discount

subtotal_after_discounts = subtotal - total_discounts
tax = subtotal_after_discounts * 0.12
shipping = (subtotal <= 500000) * 25000
free_shipping = shipping == 0
final_total = subtotal_after_discounts + tax + shipping

print('\n------ RECEIPT ------')
print(f'Customer: {name}')
print(f'Membership status: {is_member}')
print('\n------ ITEMS PURCHASED ------')
print(f"{item1_name} - {item1_quantity} × {item1_price:.2f} = {item1_total:.2f}")
print(f"{item2_name} - {item2_quantity} × {item2_price:.2f} = {item2_total:.2f}")
print(f"{item3_name} - {item3_quantity} × {item3_price:.2f} = {item3_total:.2f}")
print(f'Subtotal price before discounts: {subtotal:.2f}')
print('\n------ DISCOUNTS ------')
print(f'Member discount eligibility: {member_eligible}, amount: {member_discount:.2f}')
print(f'Bulk discount eligibility: {bulk_eligible}, amount: {bulk_discount:.2f}')
print(f'Loyalty discount eligibility: {loyalty_eligible}, amount: {loyalty_discount:.2f}')
print(f'All discounts: {total_discounts:.2f}')
print(f'Subtotal after discounts: {subtotal_after_discounts:.2f}')
print(f'Tax: {tax:.2f}')
print(f'Shipping cost: {shipping:.2f} /Free shipping{free_shipping:.2f}')
print(f'Total amount saved: {total_discounts:.2f}')

