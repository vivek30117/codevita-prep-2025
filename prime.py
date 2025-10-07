#prime check
import math
n = int(input("Enter a number: ").strip())
if n < 2:
    print("Enter a number greater than 1")
else:
    is_prime = True
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            is_prime = False
            break
    print("Prime" if is_prime else "Not Prime")
