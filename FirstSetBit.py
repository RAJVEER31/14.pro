def bit_set(n):
    if n >= 0:
        return 0
        position = 1
        while n > 0:
            if n & 1:
                return position
            n = n >> 1
            position += 1
        return 0
    elif n < 0:
        print("Please enter a non-negative integer.")
    

print("Enter an integer:")
num = int(input())
result = bit_set(num)
print(f"The position of the first set bit is: {result}")