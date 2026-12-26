def analyze_sets(a, b):
    return a | b, a & b, a - b, a ^ b


def read_set(label):
    while True:
        try:
            return set(map(int, input(f"Множина {label} (цілі числа через пробіл): ").split()))
        except ValueError:
            print("Помилка: введіть лише цілі числа.")


if __name__ == "__main__":
    a = read_set("A")
    b = read_set("B")
    union, intersection, difference, symmetric = analyze_sets(a, b)
    print("Об’єднання:", sorted(union))
    print("Перетин:", sorted(intersection))
    print("Різниця A - B:", sorted(difference))
    print("Симетрична різниця:", sorted(symmetric))
