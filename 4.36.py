t = float(input("Введите время t в минутах: "))

r = t % 5
if r < 3:
    print("Зеленый")
else:
    print("Красный")
