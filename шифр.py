eng_up = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
eng_low = 'abcdefghijklmnopqrstuvwxyz'
ru_up = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
ru_low = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
f = True
def p(a):
    while a != 'д' and a != 'Д' and a != 'ш' and a != 'Ш':
        if a != 'д' and a != 'Д' and a != 'ш' and a != 'Ш':
            a = input('Ты дебил?\n')
    return a
def d(x, y, z):
    s = ''
    if z == 'ru' or z == 'ру':
        for i in range(len(x)):
            if x[i] in ru_up:
                s += ru_up[ru_up.index(x[i]) - y]
            elif x[i] in ru_low:
                s += ru_low[ru_low.index(x[i]) - y]
            else:
                s += x[i]
    elif z == 'en' or z == 'ан':
        for i in range(len(x)):
            if x[i] in eng_up:
                s += eng_up[eng_up.index(x[i]) - y]
            elif x[i] in eng_low:
                s += eng_low[eng_low.index(x[i]) - y]
            else:
                s += x[i]
    return s
def s(x, y, z):
    s = ''
    if z == 'ru' or z == 'ру':
        for i in range(len(x)):
            if x[i] in ru_up:
                if ru_up.index(x[i]) + y > len(ru_up) - 1:
                    s += ru_up[ru_up.index(x[i]) + y - len(ru_up)]
                else:
                    s += ru_up[ru_up.index(x[i]) + y]
            elif x[i] in ru_low:
                if ru_low.index(x[i]) + y > len(ru_low) - 1:
                    s += ru_low[ru_low.index(x[i]) + y - len(ru_low)]
                else:
                    s += ru_low[ru_low.index(x[i]) + y]
            else:
                s += x[i]
    elif z == 'en' or z == 'ан':
        for i in range(len(x)):
            if x[i] in eng_up:
                if eng_up.index(x[i]) + y > len(eng_up) - 1:
                    s += eng_up[eng_up.index(x[i]) + y - len(eng_up)]
                else:
                    s += eng_up[eng_up.index(x[i]) + y]
            elif x[i] in eng_low:
                if eng_low.index(x[i]) + y > len(eng_low) - 1:
                    s += eng_low[eng_low.index(x[i]) + y - len(eng_low)]
                else:
                    s += eng_low[eng_low.index(x[i]) + y]
            else:
                s += x[i]
    return s          
while f == True:
    a = p(input('Тебе надо шифрануть или дешифрануть? Напиши первую букву нужного слова\n'))
    if a == 'д' or a == 'Д':
        x = input('Окей, давай сюда текст, который надо дешифровать.\n')
        y = int(input('Шаг на базу.\n'))
        z = input('Какой язык (напиши первые 2 буквы)?\n')
        print(d(x, y, z))
        a = input('Что-то еще?\n')
    elif a == 'ш' or a == 'Ш':
        x = input('Окей, давай сюда текст, который надо зашифровать.\n')
        y = int(input('Шаг на базу.\n'))
        z = input('Какой язык (напиши первые 2 буквы)?\n')
        print(s(x, y, z))
        a = input('Что-то еще?\n')
    if a == 'нет' or a == 'Нет' or a == 'не' or a == 'Не':
        print('Ну так и пиздуй отсюда.')
        f = False