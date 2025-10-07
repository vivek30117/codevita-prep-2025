total = int(input("enter a number : "))
while total >= 10:
    sum_digits = 0
    while total > 0:
        sum_digits += total % 10
        total //= 10
    total = sum_digits
print(total)