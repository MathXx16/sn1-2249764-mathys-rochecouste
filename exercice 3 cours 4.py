def equation_quadratique(a,  b,  c):
    if delta > 0:
        return (-b + (delta) ** 1/2) / (2 * c) and (-b - (delta) ** 1/2) / (2 * c)
    elif delta == 0:
        return (-b / (2 * c))
    else:
        raise ValueError ("il n'y a pas de solution réelle")

delta = b ** 2 - 4 * a * c
  try:
     equation_quadratique(5, 2, 3)
     equation_quadratique(1, 3, 2)
     equation_quadratique(2, -3, -4)
  except ValueError as e:
    print(f"Erreur : {e}")