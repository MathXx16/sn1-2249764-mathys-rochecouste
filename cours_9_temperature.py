temperatures = [23.5, 25.4, 27.6, 24.9, 26.7, 24.6]

min = temperatures[0]
max = temperatures[0]
somme = 0
compteur = 0

for t in temperatures:
    somme += t
    compteur += 1
    if t < min:
        min = t
    if t > max:
        max = t

moyenne = somme / compteur
print(f"Températures : {temperatures}")
print(f"min: {min}")
print(f"max: {max}")
print(f"moyenne: {moyenne}")
print(f"nb.mesure : {compteur}")
...

