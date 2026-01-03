procces = ''
while procces != 'stop':
    try:
        n1 = float(input('Первое число : '))
    except ValueError:
        print('Это не число!')
        continue  # Переход к следующей итерации цикла, если ошибка

    znak = input('Действие с числом (+, -, *, /, **): ')
    
    while True:  # Вложенный цикл для повторного запроса второго числа
        try:
            n2 = float(input('Второе число : '))
            break  # Если всё прошло успешно, выходим из циклопа
        except ValueError:
            print('Это не число! Пожалуйста, введите снова.')
    
    print('Ваш результат :')
    if znak == '+':
        print(n1 + n2)
    elif znak == '-':
        print(n1 - n2)
    elif znak == '*':
        print(n1 * n2)
    elif znak == '/':
        if n2 == 0:
            print('На 0 делить нельзя!')  # ZeroDivisionError — деление числа на ноль.
        else:
            print(n1 / n2)
    elif znak == '**':
        print(n1 ** n2)
    else:
        print('Неизвестная операция')
    
    procces = input('Напишите "stop", чтобы остановить, или нажмите "Enter" для продолжения: ')
