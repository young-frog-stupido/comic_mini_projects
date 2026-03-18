from random import *
x = int(input('Настолько обленился, что я должен за тебя пароли теперь придумывать? -.-'
          '\nЛадно, сколько символов должно быть?\n'))
y  = ''
digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'
for i in range(x):
    z = randint(1, 4)
    if z == 1:
        y += digits[randint(0, len(digits) - 1)]
    elif z == 2:
        y += lowercase_letters[randint(0, len(lowercase_letters) - 1)]
    elif z == 3:
        y += uppercase_letters[randint(0, len(uppercase_letters) - 1)]
    elif z == 4:
        y += punctuation[randint(0, len(punctuation) - 1)]
print(f'Твой новый пароль, ленивая жопа: {y}')