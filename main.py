number = int(input("Введіть тризначне число: "))

if 100 <= abs(number) <= 999:
    sign = -1 if number < 0 else 1
    n = abs(number)

    reverse = (n % 10) * 100 + (n // 10 % 10) * 10 + n // 100

    reverse = reverse * sign

    print("Обернене число:", reverse)
else:
    print("Помилка: число має бути тризначним.")