konto = 100

utbud = {
    "Snö": 10,
    "Magi": 11,
    "Trä": 12,
}

önskelistor = [
    {"namn": "Test", "önskning": "Leksaksbil"},
    {"namn": "Cornelius", "önskning": "Kontaktlinser"},
]

recept = {
    "Leksaksbil": ["Snö", "Magi"]
}

lager = {
    "Leksaksbil": 0,
}

material = {
    "Snö": 0,
    "Magi": 0,
    "Trä": 0,
}

def kolla_önskelistor():
    for i in önskelistor:
        print(f"{i["namn"]} vill ha: {i["önskning"]}")

def materialaffär(konto):
    print(f"MATERIALAFFÄR\nDu har: {konto} kr\n")
    for vara, pris in utbud.items():
        print(f"{vara}: {pris} kr")

    val = input("\nKöp:\n").strip().capitalize()

    if val not in utbud:
        print("Affären säljer inte det!")
    elif utbud[val] > konto:
        print("Du har inte råd med det!")
    else:
        pris = utbud[val]
        konto -= pris
        material[val] += 1
        print(f"Du köpte {val} för {pris} kr!")
    return konto

def tillverka_julklappar():
    print("VERKSTAD\n")
    for julklapp, kostnad in recept.items():
        print(f"{julklapp}: {", ".join(kostnad)}")

    val = input("\nTillverka:\n").strip().capitalize()

    if val not in recept:
        print("Du kan inte tillverka det!")
        return
    
    ingredienser = recept[val]

    for i in ingredienser:
        if material[i] == 0:
            print("Du har inte tillräckligt med material!")
            return

    for i in ingredienser:
        material[i] -= 1
    
    lager[val] += 1
    print(f"Du tillverkade {val}!")
