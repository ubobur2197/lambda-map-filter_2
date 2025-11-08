# 1
satrlar = ["apple", "banana", "kiwi"]

uzunliklar = list(map(lambda s: len(s), satrlar))

print(uzunliklar)


# 2
sonlar = [1, 2, 3, 4, 5, 6, 7]

toq_sonlar = list(filter(lambda x: x % 2 != 0, sonlar))

kvadratlar = list(map(lambda x: x**2, toq_sonlar))
print(kvadratlar)


# 3
royxat = input("Röyxat elementlarini kiriting: ").split(',')

natija = list(map(lambda x: x[1] * x[0], enumerate(royxat)))

print(natija)


# 4
satrlar = ["level", "python", "madam", "racecar"]

palindrom = list(map(lambda s: s == s[::-1], satrlar))

print(palindrom)


# 5
sonlar = [1, 4, 6, 8, 10, 12]

tanlangan = list(filter(lambda x: 5 < x < 10, sonlar))

natija = list(map(lambda x: x * 3, tanlangan))
print(natija)
