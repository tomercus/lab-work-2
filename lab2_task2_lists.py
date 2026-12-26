def process_list(numbers):
    if not numbers:
        raise ValueError("Список не може бути порожнім.")
    even = [number for number in numbers if number % 2 == 0]
    return even, sorted(numbers), sum(numbers), max(numbers)


if __name__ == "__main__":
    while True:
        try:
            numbers = [int(x) for x in input("Введіть цілі числа через пробіл: ").split()]
            even, ordered, total, largest = process_list(numbers)
            print("Парні числа:", even)
            print("Відсортований список:", ordered)
            print("Сума елементів:", total)
            print("Максимум:", largest)
            break
        except ValueError as error:
            print("Помилка:", error)
