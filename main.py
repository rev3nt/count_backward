def count_backward(n):
    while n != -1:
        print(n)
        n -= 1


try:
    n = int(input("Введите целое положительное число число: "))
except ValueError:
    print("Число введено некорректно!")
else:
    if n > 0:
        count_backward(n)
    else:
        print("Число не является положительным")