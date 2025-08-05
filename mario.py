height = 0

while height < 1 or height > 8:
    try:
        height = int(input("What is the height? "))
    except ValueError:
        print("Enter a valid height")

for i in range(1, height + 1):
    print(" " * (height - i) + "#" * i)
