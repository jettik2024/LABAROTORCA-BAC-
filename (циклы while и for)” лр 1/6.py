symbol = input("Введите символ для рисования: ")
height = int(input("Введите высоту прямоугольника: "))
width = int(input("Введите ширину прямоугольника: "))

row = 0
while row < height:
    print(symbol * width)
    row += 1
