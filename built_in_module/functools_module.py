import functools
import operator

# 1. reduce()
print("Reduce Example:")
data = [1, 2, 3, 4, 5]
result = functools.reduce(operator.mul, data)  # multiply all numbers
print("Product:", result)

# 2. lru_cache()
print("\nLRU Cache Example:")

@functools.lru_cache(maxsize=3)
def factorial(n):
    print(f"Calculating factorial({n})")
    return 1 if n == 0 else n * factorial(n-1)

print(factorial(5))
print(factorial(5))  # cached, so no recalculation

# 3. partial()
print("\nPartial Example:")
def power(base, exp):
    return base ** exp

square = functools.partial(power, exp=2)  # fix exp = 2
cube = functools.partial(power, exp=3)   # fix exp = 3
print("Square:", square(5))
print("Cube:", cube(5))

# 4. wraps() with decorator
print("\nWraps Example:")

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    """This function says hello"""
    print(f"Hello, {name}")

say_hello("Noor")
print(say_hello.__name__)  # thanks to wraps, still "say_hello"
print(say_hello.__doc__)   # metadata preserved
