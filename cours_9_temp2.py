temperatures = [23.5, 25.4, 27.6, 24.9, 26.7, 24.6]

min = min(temperatures)
max = max(temperatures)
moyenne = sum(temperatures) / len(temperatures)
compteur = len(temperatures)



print(f"Températures : {temperatures}")
print(f"min: {min}")
print(f"max: {max}")
print(f"moyenne: {moyenne}")
print(f"nb.mesure : {compteur}")
...