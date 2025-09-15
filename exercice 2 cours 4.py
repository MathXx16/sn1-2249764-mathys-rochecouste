def densite(masse, volume):
    if masse < 0:
        raise ValueError("masse non valide")
    if volume < 0:
        raise ValueError("volume non valide")
    else:
        return  masse // volume

try:
    densite(5, 10)
    densite( -2, 4)
    densite(3, -1)
except ValueError as e:
    print(f"Erreur : {e}")