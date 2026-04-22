# 1) Input number
n = int(input("Enter a number: "))

# 2) Initialize sum
total = 0

# 3) Loop from 1 to n
for i in range(1, n + 1):
    total += i   # add current value to sum

    # 4) Print running total
    print(f"After adding {i}, sum = {total}")