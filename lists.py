import random


""" print (f"We have {len(grocery_list)} items to buy.") """

""" grocery_list.extend(["flour", "sugar", "baking powder"]) """

""" grocery_list.remove("cheese") """

""" for item in grocery_list:
    if item == "cheese":
        grocery_list.remove(item) """

""" n = grocery_list.count("cheese")

apple_index = grocery_list.index("apples")
grocery_list[apple_index] = "bananas"


found = False
for item in grocery_list:
    if item == "milk":
        found = True
        break

if found:
    print("milk is in the list")
else:
    print("milk is not in the list") """




""" print (f"there are {n} cheeses in the list") """

""" print (f"We have {len(grocery_list)} items to buy.") """

""" print (grocery_list)
grocery_list.sort(reverse=True)
print (grocery_list)
 """

""" print (grocery_list)
grocery_list.reverse()
print (grocery_list) """

grocery_list = ["apples", "bread", "cheese", "milk", "eggs"]

random_item = random.choice(grocery_list)

print (f"Random item: {random_item}")
