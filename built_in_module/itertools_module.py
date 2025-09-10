import itertools

# 1. count()
print("Count Example:")
counter = itertools.count(start=10, step=2)
for _ in range(5):
    print(next(counter))

# 2. cycle()
print("\nCycle Example:")
colors = ["Red", "Green", "Blue"]
cycler = itertools.cycle(colors)
for _ in range(6):
    print(next(cycler))

# 3. repeat()
print("\nRepeat Example:")
for item in itertools.repeat("Hello", 3):
    print(item)

# 4. accumulate()
import operator
print("\nAccumulate Example:")
data = [1, 2, 3, 4]
print(list(itertools.accumulate(data)))  # sum
print(list(itertools.accumulate(data, operator.mul)))  # product

# 5. chain()
print("\nChain Example:")
list1 = [1, 2]
list2 = [3, 4]
print(list(itertools.chain(list1, list2)))

# 6. combinations()
print("\nCombinations Example:")
letters = ['A', 'B', 'C']
print(list(itertools.combinations(letters, 2)))

# 7. permutations()
print("\nPermutations Example:")
print(list(itertools.permutations(letters, 2)))

# 8. product()
print("\nProduct Example:")
print(list(itertools.product([1, 2], ['a', 'b'])))
