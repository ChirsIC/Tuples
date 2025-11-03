red_primary = 204
green_primary = 100
blue_primary = 70
square_color = (red_primary, green_primary, blue_primary)

for index in range(len(square_color)):
    print(f"The primary at index {index} is {square_color[index]}")

print(len("Hello World 😍"))

for primary in square_color:
    print(f"The current primary is {primary}")

for index, primary in enumerate(square_color):
    if index == 0:
        print(f"The red primary is {primary}")
    elif index == 1:
        print(f"The green primary is {primary}")
    elif index == 2:
        print(f"The blue primary is {primary}")
    else:
        print(f"The alpha primary is {primary}")

#--------------------------------------------------------
print()
primary_names = ("red", "green", "blue", "alpha")
for index, primary in enumerate(square_color):
    print(f"The {primary_names[index]} primary is {primary}")