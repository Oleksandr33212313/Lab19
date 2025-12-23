import pandas as pd
numbers = []
with open("matrix.txt", "r") as f:
    for line in f:
        row = list(map(int, line.split()))
        s = pd.Series(row)
        numbers.extend(s.tolist())
series_all = pd.Series(numbers)
unique_numbers = series_all[series_all.map(series_all.value_counts()) == 1]
with open("un.txt", "w") as f:
    for num in unique_numbers:
        f.write(str(num) + "\n")
print("Унікальні числа записано у файл un.txt")
