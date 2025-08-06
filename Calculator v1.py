def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        return 'Деление на 0 невозможно'
    else:
        return x / y


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


print('Выберите операцию')
print('1. Деление')
print('2. Умножение')
print('3. Сложение')
print('4. Вычитание')

choice = input('Введите номер операции(1/2/3/4): ')

num1 = float(input('Введите первое число: '))
num2 = float(input('Введите второе число: '))

if choice == '1':
    print(f'Результат: {divide(num1,num2)}')
elif choice == '2':
    print(f'Результат: {multiply(num1,num2)}')
elif choice == '3':
    print(f'Результат: {add(num1,num2)}')
elif choice == '4':
    print(f'Результат: {sub(num1,num2)}')
else:
    print('Неверное значение')