stack = []

enter = input("Enter a string")

for char in enter:
    stack.append(char)

reversedtext = ""

while len(stack)>0:
    reversedtext += stack.pop()

print("Reversed string",reversedtext)
