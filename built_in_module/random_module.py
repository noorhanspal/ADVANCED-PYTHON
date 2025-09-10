import random
# 0 aur 1 ke beech ek floating point number return karta hai.
print(random.random())   

print(random.randint(1, 10))  # 1 se 10 ke beech koi bhi integer

names = ["Noor", "Aman", "Simran", "Raj"]
print(random.choice(names))   # print one random name from list

numbers = list(range(1, 50))
print(random.sample(numbers, 6))  # e.g., [7, 22, 35, 48, 2, 14]

cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print(cards)  # e.g., ['Q', '10', 'A', 'K', 'J']

random.seed(5)
print(random.randint(1, 100))  # hamesha same number aayega


