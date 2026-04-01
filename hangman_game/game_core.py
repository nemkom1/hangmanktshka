import random
import os


WORDS = {}
MAX_MISTAKES = 6


def get_path(filename):
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)


def load_words():
    global WORDS

    try:
        with open(get_path("data/words.txt"), 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                parts = line.find('|')
                if parts == -1:
                    continue

                word = line[:parts].strip()
                desc = line[parts + 1:].strip()

                if word and desc:
                    WORDS[word] = desc
    except:
        pass


def load_gallows(step):
    try:
        with open(get_path(f"gallows/stage_{step}"), 'r', encoding='utf-8') as f:
            return f.read()
    except:
        try:
            with open(get_path(f"gallows/stage_{step}.txt"), 'r', encoding='utf-8') as f:
                return f.read()
        except:
            return ""


def get_word():
    if not WORDS:
        load_words()

    if not WORDS:
        return "", ""

    words_list = list(WORDS.keys())
    chosen = words_list[random.randint(0, len(words_list) - 1)]

    return chosen, WORDS[chosen]


def show_game(gallows, word_state, used, mistakes, hint):
    print(gallows)
    print()
    print(f"Подсказка: {hint}")
    print()
    print(" ".join(word_state))
    print()

    if used:
        print(f"Буквы: {' '.join(sorted(used))}")
    else:
        print("Буквы: нет")

    print()
    print(f"Ошибок осталось: {MAX_MISTAKES - mistakes}")
    print("-" * 50)


def update_word(word, current, letter):
    new_state = list(current)
    found = False

    for i in range(len(word)):
        if word[i] == letter:
            new_state[i] = letter
            found = True

    return "".join(new_state), found


def check_input(guess, used):
    if len(guess) != 1:
        return False, "Надо одну букву!"

    if not guess.isalpha():
        return False, "Это не буква!"

    guess = guess.upper()

    if guess in used:
        return False, f"Буква '{guess}' уже была!"

    return True, guess


def play():
    word, hint = get_word()

    if not word:
        print("Нет слов в файле data/words.txt")
        return False

    word = word.upper()
    state = "_" * len(word)
    used = set()
    mistakes = 0
    playing = True

    while playing:
        gallows = load_gallows(mistakes)
        show_game(gallows, state, used, mistakes, hint)

        inp = input("Ваша буква: ")

        ok, result = check_input(inp, used)

        if not ok:
            print(result)
            print()
            continue

        letter = result
        used.add(letter)

        new_state, found = update_word(word, state, letter)
        state = new_state

        if not found:
            mistakes += 1
            print(f"Буквы '{letter}' нет!")
            print()
        else:
            print(f"Есть буква '{letter}'!")
            print()

        if "_" not in state:
            print(load_gallows(mistakes))
            print()
            print(" ".join(state))
            print()
            print(f"ПОБЕДА! Слово: {word}")
            print(f"Подсказка: {hint}")
            playing = False

        if mistakes >= MAX_MISTAKES:
            print(load_gallows(MAX_MISTAKES))
            print()
            print(f"ПОРАЖЕНИЕ! Слово: {word}")
            print(f"Подсказка: {hint}")
            playing = False

    return True


def main():
    load_words()

    print("=" * 50)
    print("ВИСЕЛИЦА НА ПОЛЕ ЧУДЕС")
    print("=" * 50)
    print()

    running = True

    while running:
        play()
        print()
        answer = input("Ещё раз? (да/нет): ")

        if answer.lower() != "да":
            running = False
            print()
            print("Пока!")
        else:
            print()
            print("=" * 50)
            print("НОВЫЙ РАУНД!")
            print()


if __name__ == "__main__":
    main()