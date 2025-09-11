class MyContext:
    def __enter__(self):
        print("Entering context...")
        return "Resource ready"
    
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context... Cleanup done!")

# Usage
with MyContext() as res:
    print(res)
