from service import check

N1, N2 = 7, 12
N = N1 + N2          # N = 19
K = 8 + N % 5        # вместимость пакета: K = 12


def report(case, expected, actual):
    status = "PASS" if actual == expected else "FAIL"
    print(case, expected, actual, status, sep=" | ")


cases = [([0, 60], "OK"), ([30] * K, "OK"), (None, "TYPE"),
         ([], "EMPTY"), ([30, True], "BAD_ITEM"), ([61], "BAD_ITEM"),
         ([-1], "BAD_ITEM"), ([None] * (K + 1), "OVERLOAD")]
for i, (values, expected) in enumerate(cases, 1):
    report(f"Б-{i:02}", expected, check(values, K))

# Б-09: стресс (1000 * K отсчётов), затем обычный пакет [30]
actual = (check([30] * (1000 * K), K), check([30], K))
report("Б-09", ("OVERLOAD", "OK"), actual)

# Б-10 (испытание 2, восстановление): после перегрузки отправляем ровно K допустимых отсчётов
check([30] * (1000 * K), K)
report("Б-10", "OK", check([30] * K, K))
