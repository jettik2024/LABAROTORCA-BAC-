from random import randint

random_num = randint(1, 100)
guess = 0

while guess != random_num:
    guess = int(input("Введите число: "))
    
    if guess > random_num:
        print("Меньше")
    elif guess < random_num:
        print("Больше")
    else:
        print("Угадал!")
