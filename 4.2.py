n = int(input())
if n % 2 == 0 and n > 0 and 1 <= n <= 67:
    print("верхнее")
elif n % 2 != 0 and n > 0 and 1 <= n <= 67:
    print("нижнее")
if 1 <= n <= 33:
    print("в купе")
elif 34 <= n <= 67:
    print("боковое")
else:
    print ("такого места несуществует")