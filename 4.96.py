a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
c = int(input("Введите третье число: "))

if a > b and a > c:
    print("а) Самое большое: первое")
elif b > a and b > c:
    print("а) Самое большое: второе")
else:
    print("а) Самое большое: третье")

if a < b and a < c:
    print("б) Самое маленькое: первое")
elif b < a and b < c:
    print("б) Самое маленькое: второе")
else:
    print("б) Самое маленькое: третье")

if (b < a < c) or (c < a < b):
    print("в) Среднее: первое")
elif (a < b < c) or (c < b < a):
    print("в) Среднее: второе")
else:
    print("в) Среднее: третье")
