numbers = [10, 20, 30]   # iterable

it = iter(numbers)       # iterator bana diya

print(next(it))   # 10
print(next(it))   # 20
print(next(it))   # 30

#string iterator
name = "NOOR"
it = iter(name)

print(next(it))   # N
print(next(it))   # O
print(next(it))   # O
print(next(it))   # R

# stop iteration error
number = [1,2]
it = iter(number)

print(next(it))
print(next(it))
print(next(it)) #error after this