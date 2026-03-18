from random import *
from math import *
def p(z):
    while True:
        if 1 <= int(z) <= n and s == 1:
            print('Ну что ж, приступим.')
            return z
        elif 1 <= int(z) <= n and s != 1:
            return z
        else:
            z = int(input('Еблан?\n'))
f = True
while f == True:
    n = int(input('Привет, друг-долбаеб. Введи верхнюю границу, чтобы можно было сгенерировать случайное число от 1 до...'))
    s = 1
    m = ceil(log2(n + 1))
    x = randint(1, n)
    z = p(int(input('Число угадал быстро бля!\n')))
    while z != x:
        if z > x and s < m:
            s += 1
            z = p(int(input('Возьмие меньше.\n')))
        elif z < x and s < m:
            s += 1
            z = p(int(input('Возьмие больше.\n')))
        elif z > x and s < n - 1:
            s += 1
            z = p(int(input('Похоже, ты не особо умный человек. Попробуй взять меньше.\n')))
        elif z < x and s < n - 1:
            s += 1
            z = p(int(input('Похоже, ты не особо умный человек. Попробуй взять больше.\n')))
        else:
            print('Просто иди на хуй...')
            break
    if s == 1 and z == x:
        print('Ахуй, ты отгадал число с 1 попытки!')
    elif s <= m and z == x:
        print(f'Хороший результат, ты отгадал число с {s} попытки! Это на {m - s} меньше, чем требуется для получения гарантированного результата.')
    elif s > m and z == x:
        print(f'Хоть ты и придурок, но надо отдать тебе должное: ты все-таки отгадал число с {s} попытки.')
    d = input('Хочешь сыграть еще?\n')
    if d == 'да' or d == 'Да':
        f = True
    else:
        print('Ну и иди на хуй!')
        f = False