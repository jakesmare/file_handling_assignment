
with open("input.txt", "r") as f:
    content = f.read()

modified = content.upper()

with open("output.txt", "w") as f:
    f.write(modified)

print("File has been read, modified, and saved to output.txt ✅")
