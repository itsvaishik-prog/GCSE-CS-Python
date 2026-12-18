code = input("Enter shelf code: ")
position = 0
for char in code:
    position += 1
    print(f"Position {position}: {char}")
print(f"Characters: {len(code)}")