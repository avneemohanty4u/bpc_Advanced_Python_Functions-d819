
# 1) Create store item data.
#    a) Create a list named `items` to store item names.
#    b) Create a list named `stock_counts` to store stock quantity for each item.
print("School Supplies Stock Checker")
print("*"*40)
items=["pencils","erasers","sharpeners","notebooks"]
stock_counts=[12,23,0,33]
# 2) Build the inventory dictionary.
#    a) Use `zip()` to pair each item with its stock count.
#    b) Use dictionary comprehension to create `inventory`.
#    c) Print the full inventory.
inventory={item:count for item,count in zip(items,stock_counts)}
print(inventory)
# 3) Filter items that are in stock.
#    a) Use list comprehension to check each item.
#    b) Keep only items whose stock count is greater than 0.
#    c) Print the available items.
available_items=[item for item in inventory if inventory[item] !=0]
print(available_items)
# 4) Ask the shopper for an item.
#    a) Use `input()` to ask which item the shopper wants to buy.
#    b) Store the answer in `chosen_item`.
chosen_items=input("what do you want to buy? : ").split(",")
# 5) Check stock availability.
#    a) Check if the item is not in the inventory.
#    b) Check if the item stock is 0.
#    c) Print an out-of-stock message.
#    d) Use `exit()` to stop the program early.
# 6) Create prices and markup.
#    a) Create a list named `prices`.
#    b) Ask the user to enter a markup amount.
#    c) Convert the markup input into an integer.
print("*"*20)
prices=[20,10,15,30]
markup=int(input("What is your markup?"))
# 7) Apply markup using `map()`.
#    a) Use `map()` to update every price.
#    b) Use a lambda function to add the markup.
#    c) Convert the result into a list.
#    d) Print the marked-up prices.
result=list(map(lambda p:p+(markup),prices))
print(result)
# 8) Find the selected item price.
#    a) Use `items.index()` to find the chosen item's position.
#    b) Use the same index to get the marked-up price.
#    c) Print the final price of the chosen item.
final_price=0
for chosen_item in chosen_items:
   if chosen_item not in inventory or inventory[chosen_item]==0:
      print("Sorry!We are out of stock of",chosen_item,"!")
   else:
      index=items.index(chosen_item)
      final_price=result[index]
      inventory[chosen_item]-=1
      stock_counts[index]-=1
print(final_price)
# 9) Update the inventory.
#    a) Reduce the chosen item's stock count by 1.
#    b) Print the remaining stock after purchase.
print("*"*20)
print("items bought : ",chosen_items)
print("price paid",final_price)
print("*"*20)
print(inventory)
# 10) Print the final store summary.
#    a) Print the school store inventory checker heading.
#    b) Show the item bought and price paid.
#    c) Show the updated inventory.
#    d) Print a closing line to complete the summary.
print("Thank You!")
print("*"*40)