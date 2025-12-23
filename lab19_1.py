import pandas as pd
df = pd.read_csv("mark.csv")
df["Average"] = df.iloc[:, 1:].mean(axis=1)
surname = input("Введіть прізвище студента: ")
student = df[df["Surname"] == surname]
if not student.empty:
    print("Середня оцінка:", float(student["Average"]))
else:
    print("Студента з таким прізвищем не знайдено")
