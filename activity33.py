items = ["pencil", "eraser", "notebook", "sharpener", "glue"]
stock_counts = [12, 0, 8, 5, 3]

inventary = {item: count for item, count in zip(items, stock_counts)}
print("full inventory:", inventary)

in_stock_items = [item for item in items if inventary[item] > 0]

chosen_item = input("which item do you want to buy? ")

if chosen_item not in inventary or inventary[chosen_item] == 0:
    print(chosen_item, "is out of stock! stopping the cheaker.")
    exit()

price = [10, 5, 40, 15, 20]
markup = int(input("enter the markup amount to add to every price: "))


marked_up_prices = list(map(lambda p : p + markup, price))
print("marked up prices:", marked_up_prices)

item_index = items.index(chosen_item)
chosen_price = marked_up_prices[item_index]
print("price of", chosen_item, "after makup:", chosen_price)

inventary[chosen_item] = inventary[chosen_item] - 1
print(chosen_item, "purchased! remaing stock:", inventary[chosen_item])

print("")
print("=====school store inventary cheker ====")
print("item brought:", chosen_item)
print("price paid:", chosen_price)
print("update inventary:", inventary)
