import os
from collections import defaultdict

def build_longest_chain(numbers):
    numbers = [str(n) for n in numbers]
#####################
    # ---------- Построение графа соединений ----------
    graph = defaultdict(list)
    for a in numbers:
        for b in numbers:
            if a != b and a[-2:] == b[:2]:
                graph[a].append(b)

######################
    best_chain = []

    def dfs(chain, remaining):
        nonlocal best_chain
##########
        # ОТСЕЧЕНИЕ: если даже все оставшиеся числа + текущая цепочка не длиннее лучшей
        if len(chain) + len(remaining) <= len(best_chain):
            return
#########

        # Якщо цей ланцюг довший — запам’ятовуємо
        if len(chain) > len(best_chain):
            best_chain = chain.copy()

        last = chain[-1]

        # for num in remaining:
        #     if last[-2:] == num[:2]:
        #         new_remaining = remaining.copy()
        #         new_remaining.remove(num)
        #         dfs(chain + [num], new_remaining)
###############
        for num in graph[last]:
            if num in remaining:
                new_remaining = remaining.copy()
                new_remaining.remove(num)
                dfs(chain + [num], new_remaining)
############
    # Пробуємо кожне число як початок
    for start in numbers:
        rem = numbers.copy()
        rem.remove(start)
        dfs([start], rem)

    return best_chain

#читаемо завдання
INPUT_DIR = "input"
INPUT_FILE = "numbers.txt"

input_path = os.path.join(INPUT_DIR, INPUT_FILE)

with open(input_path, "r", encoding="utf-8") as f:
    content = f.read()

numbers = [int(x) for x in content.split()]

nums = [608017, 248460, 962282, 994725, 177092]

chain = build_longest_chain(numbers)

result = chain[0]
for n in chain[1:]:
    result += n[2:]  # додаємо без перших 2 цифр

print("Ланцюг:", " -> ".join(chain))
print("Відповідь:", result)
print("Довжина:", len(result))

# папка для результатiв
RESULT_DIR = "result"
FILE_NAME = "puzzle_result.txt"

# робим папку, якщо ii нема
os.makedirs(RESULT_DIR, exist_ok=True)

# повний путь до файлу
file_path = os.path.join(RESULT_DIR, FILE_NAME)


# запис у файл
with open(file_path, "w", encoding="utf-8") as f:
    f.write("Chain: " + " -> ".join(chain) + "\n")
    f.write("Result: " + result)

print(f"Результат сохранён в {file_path}")