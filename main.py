history = []


def add(a, b):
    return a + b


def sub(a, b):
    return a - b

    
def mul(a, b):
    return a * b

    
def div(a, b):
    return a / b

    
def power(a, b):
    return a ** b

    
while True:
    print("\n===== Calculator 2.0 =====")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("5. Степень")
    print("6. История")
    print("7. Очистить историю")
    print("8. Сохранить историю")
    print("9. Выход")


    choice = input("Выберите операцию: ")
    
    
    if choice not in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
        print("Ошибка: Неверный выбор !")
        continue
    
    
    if choice == "6":
        if not history:
            print("История пуста !")
        else:
            print("\nИстория вычислений")
        
            for i in history:
                print(i)
            
        continue
    
    
    if choice == "7":
        history.clear()
        print("История очищена")
        continue
    
    
    if choice == "8":
        if not history:
            print("История пуста, нечего сохранять!")
            continue

        with open("history.txt", "w") as file:
            for item in history:
                file.write(item + "\n")
                
        print("История сохранена!")
        continue
    
    
    if choice == "9":
        print("Выход")
        break
    
    
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
    except ValueError:
        print("Ошибка: Введите числовые значения")
        continue
        

    
    
    if choice == "1":
        result = add(num1, num2)
        print("Результат: ", result)
        history.append(f"{num1} + {num2} = {result}")
    
    
    elif choice == "2":
        result = sub(num1, num2)
        print("Результат: ", result)
        history.append(f"{num1} - {num2} = {result}")
    
    
    elif choice == "3":
        result = mul(num1, num2)
        print("Результат: ", result)
        history.append(f"{num1} * {num2} = {result}")
    
    
    elif choice == "4":
        if num2 == 0:
            print("Ошибка: Деление на ноль")
        else:
            result = div(num1, num2)
            print("Результат: ", result)
            history.append(f"{num1} / {num2} = {result}")
    
    
    elif choice == "5":
        result = power(num1, num2)
        print("Результат: ", result)
        history.append(f"{num1} ** {num2} = {result}")
        
        
    
    
    
    