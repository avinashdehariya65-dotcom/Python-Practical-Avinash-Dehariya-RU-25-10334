#File Handling – Count Words and Characters
with open("data.txt", "w") as f:
    f.write("Python is an easy programming language")

with open("data.txt", "r") as f:
    data = f.read()

print("Content:", data)
print("Words:", len(data.split()))
print("Characters:", len(data))