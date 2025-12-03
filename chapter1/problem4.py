import os

# jis directory ki contents print karni ho
path = "."

# directory ke contents list me milte hain
items = os.listdir('Flastask')

print("Directory ke contents:")
for item in items:
    print(item)
