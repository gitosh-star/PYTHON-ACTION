print("Welcome to mama mboga's fresh vegetable stalls")

shop = "mama mboga's fresh vegetable stalls"

sukuma_wiki = 30
tomatoe = 20
onion = 10
potatoes = 50
carrot = 40

print(f"sukuma KES: {sukuma_wiki}")
print(f"tomatoes KES: {tomatoe}")
print(f"onions KES: {onion}")
print(f"potatoes KES: {potatoes}")
print(f"carrot KES: {carrot}")

customer_name = input("what's your name?")
print(f"karibu, {customer_name}")

prices = {
    "sukama": 30,
    "tomatoes": 20,
    "onions": 10,
    "potatoes": 50,
    "carrot": 40
}

item = input("Which item would you like?").lower()
quantity = int(input("How many do you want? "))

price = prices[item]
total = price * quantity

print(f"Your total is KES {total}")

