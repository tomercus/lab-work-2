import re


def analyze_sentence(sentence):
    words = re.findall(r"[^\W_]+(?:['’][^\W_]+)*", sentence, flags=re.UNICODE)
    if len(words) < 7:
        raise ValueError("Речення має містити щонайменше 7 слів.")
    longest = max(words, key=len)
    return words, longest, len(set(word.casefold() for word in words))


if __name__ == "__main__":
    while True:
        sentence = input("Введіть речення (не менше 7 слів): ").strip()
        try:
            words, longest, unique_count = analyze_sentence(sentence)
            print("Кількість слів:", len(words))
            print("Найдовше слово:", longest)
            print("Слова у зворотному порядку:", " ".join(reversed(words)))
            print("Кількість різних слів:", unique_count)
            break
        except ValueError as error:
            print("Помилка:", error)
