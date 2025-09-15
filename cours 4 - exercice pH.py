def description_niveau_acidite(pH):
    if pH == 7:
        return "neutre"
    elif pH < 7:
        return "acide"
    else:
        return "basique"


print(f"Une solution avec un Ph de 5 est : {nom_de_votre_fonction(5)}")
print(f"Une solution avec un Ph de 7 est : {nom_de_votre_fonction(7)}")
print(f"Une solution avec un Ph de 10 est : {nom_de_votre_fonction(10)}")