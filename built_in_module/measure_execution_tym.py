import time

start = time.time()

# Example: calculate sum
total = 0
for i in range(1000000):
    total += i

end = time.time()
print("Execution Time:", end - start, "seconds")
