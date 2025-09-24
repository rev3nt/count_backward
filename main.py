def count_backward(num):
    while num != -1:
        print(num)
        num -= 1


try:
    n = int(input("Введите целое положительное число число: "))
    if n > 0:
        count_backward(n)
    else:
        print("Число не является положительным")
except ValueError:
    print("Число введено некорректно!")
