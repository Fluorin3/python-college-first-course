# ДЗ 6, задача 7 «Повторные запросы» (средняя)
# Задачник, задача 3.6.7: https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p7
#
# Сервер записал номера шести запросов подряд. Подозрительным считается запрос, номер которого совпадает с предыдущим. 
# Вводятся шесть целых чисел. Выведите количество таких запросов в виде Повторов подряд: 2.
#
# Подсказка: Сравнивайте элемент со следующим. Тогда последний индекс в диапазон входить не должен.
#
# Примеры для проверки
#
# Пример 1
# Ввод:
#   4
#   4
#   7
#   7
#   7
#   2
# Вывод:
#   Повторов подряд: 3
#
# Пример 2
# Ввод:
#   1
#   2
#   3
#   4
#   5
#   6
# Вывод:
#   Повторов подряд: 0
#
# Пример 3
# Ввод:
#   9
#   9
#   9
#   9
#   9
#   9
# Вывод:
#   Повторов подряд: 5 <- ОШИБКА В УСЛОВИИ!

# Решение
requests = []
for _ in range(6):
    requests.append(int(input()))

max_repeat = 0
repeats = []
for i in range(len(requests)):
    if i == 0:
        pass
    else:
        if requests[i] == requests[i-1]:
            try:
                if requests[i] != repeats[-1]:
                    repeats.append(requests[i])
                    max_repeat = 2
                else:
                    max_repeat += 1
            except:
                if requests[i] not in repeats:
                    repeats.append(requests[i])
                    max_repeat = 2
                else:
                    max_repeat += 1
        else:
            pass

print(f"Повторов подряд: {max_repeat}")