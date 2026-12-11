from os import system
import random
import json
import time
import sys


konto = 500

BETALNING_BAS = 100

LISTA_NAMN = []

LISTA_ÖNSKNINGAR = []

dag = 1

utbud = {
    "Snö": 25,
    "Magi": 25,
    "Trä": 25,
}

önskelistor = [
    {"namn": "Test", "önskning": "Leksaksbil"},
    {"namn": "Cornelius", "önskning": "Leksaksbil"},
]

recept = {
    "Leksaksbil": ["Snö", "Magi"]
}

julklappslager = {
    "Leksaksbil": 0,
}

material = {
    "Snö": 0,
    "Magi": 0,
    "Trä": 0,
}

def kolla_önskelistor():
    """Skriver ut alla sparade önskelistor"""
    system("clear||cls")
    for i in önskelistor:
        print(f"{i["namn"]} vill ha: {i["önskning"]}")
    time.sleep(3)

def materialaffär(konto):
    """Visar materialaffären och låter användaren välja vad hen ska köpa. Anropas med konto = materialaffär(konto)"""
    system("clear||cls")
    print(f"\nMATERIALAFFÄR\nDu har: {konto} kr\n")
    for vara, pris in utbud.items():
        print(f"{vara}: {pris} kr")

    val = input("\nKöp:\n").strip().capitalize()

    if val not in utbud:
        system("clear||cls")
        print("Affären säljer inte det!")
        time.sleep(3)
    elif utbud[val] > konto:
        system("clear||cls")
        print("Du har inte råd med det!")
        time.sleep(3)
    else:
        system("clear||cls")
        pris = utbud[val]
        konto -= pris
        material[val] += 1
        print(f"\nDu köpte {val} för {pris} kr!")
        time.sleep(3)
    return konto

def tillverka_julklappar():
    system("clear||cls")
    print("VERKSTAD\n")

    print("DU HAR:")
    for i in material:
        print(f"{i}: {material[i]}")
    print()
    for julklapp, kostnad in recept.items():
        print(f"{julklapp}: {", ".join(kostnad)}")

    val = input("\nTillverka: ").strip().capitalize()

    if val not in recept:
        system("clear||cls")
        print("Du kan inte tillverka det!")
        time.sleep(3)
        return
    
    ingredienser = recept[val]

    for i in ingredienser:
        if material[i] == 0:
            system("clear||cls")
            print("Du har inte tillräckligt med material!")
            time.sleep(3)
            return

    for i in ingredienser:
        material[i] -= 1
    
    julklappslager[val] += 1
    system("clear||cls")
    print(f"Du tillverkade {val}!")
    time.sleep(3)

def leverera_julklappar(önskelistor, konto):
    betalning = 0
    levererade_julklappar = 0

    nya_önskelistor = []
    for i in önskelistor:
        if julklappslager[i["önskning"]] > 0:
            julklappslager[i["önskning"]] -= 1
            betalning += 100
            levererade_julklappar += 1
            print(f"Du levererade {i["önskning"]} till {i["namn"]}!")
        else:
            nya_önskelistor.append(i)
    
    system("clear||cls")
    if levererade_julklappar == 0:
        print("Du kunde inte leverera några julklappar!")
    elif levererade_julklappar == 1:
        print(f"Du levererade 1 julklapp och fick {betalning} kronor!")
    else:
        print(f"Du levererade {levererade_julklappar} julklappar och fick {betalning} kronor!")
    time.sleep(3)

    return nya_önskelistor, (konto + betalning)

def avsluta_dag(dag):
    if dag == 10:
        print("10 dagar har gått!")
        score = {
            "name": input("ANGE NAMN: "),
            "score": konto
        }
        json_str = json.dumps(score, indent=4)
        with open("highscores.json", "w") as f:
            f.write(json_str)
        time.sleep(5)
        sys.exit() 
    else:
        dag += 1
        for i in utbud:
            utbud[i] = round(utbud[i] * random.uniform(0.75, 1.4))
        for i in range(3):
            önskelistor.append({"namn": random.choice(LISTA_NAMN), "önskning": random.choice(LISTA_ÖNSKNINGAR)})

        print(f"\nDAG {dag}\n")
        return dag
    
while True:
    try:
        system("clear||cls")
        print("1) Kolla önskelistor")
        print("2) Materialaffär")
        print("3) Tillverka julklappar")
        print("4) Leverera julklappar")
        print("5) Nissekasino (WIP)")
        print("6) Avsluta dag")

        val = input()
        if val == "1":
            kolla_önskelistor()
        elif val == "2":
            konto = materialaffär(konto)
        elif val == "3":
            tillverka_julklappar()
        elif val == "4":
            önskelistor, konto = leverera_julklappar(önskelistor, konto)
        elif val == "6":
            dag = avsluta_dag(dag)
        else:
            print("Ogiltigt menyval, försök igen")
    except (ValueError, IndexError, KeyError) as fel:
        felmeddelande = str(fel).strip("\"'")
        print(f"FEL: {felmeddelande}")
    except OverflowError:
        print("FEL: Angivna tal är för stora")
