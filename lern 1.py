import random
def play():
    a = random.randint(1, 2)
    b = int(input("Введите число 1 либо 2"))
    if a == b:
        print("Победа!")
    else:
        print("Ты в жопе")
play()