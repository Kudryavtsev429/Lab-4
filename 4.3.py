n = int(input())
if n % 4 == 0 and n % 100 != 0 or n % 400 == 0:
    print('Год',n,'Високосный')
else:
    print('Этот год не високосный')


