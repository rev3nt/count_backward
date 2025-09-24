def count_backward(num):
    while num != -1:
        print(num)
        num -= 1


try:
    n = int(input("Введите целое положительное число: "))
    if n <= 0:
        print("Число не является положительным")
    else:
        count_backward(n)
except ValueError:
    print("Число введено некорректно!")
