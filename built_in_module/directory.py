import os
print("Path:", os.environ.get("PATH"))

print("Current Directory:", os.getcwd())

files = os.listdir(".")   # current directory ke files/folders
print("Files:", files)

'''if(not os.path.exists("data_handling")):
    os.mkdir("data_handling")

for i in range(0,4):
    os.mkdir(f"data_handling/day{i+1}")'''