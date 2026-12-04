# ==========================================
# SPOTIFY ADMIN PANEL v0.1 (UNSTABLE)
# Skriven av: Linus (på semester)
# ==========================================

# --- TESTDATA ---
användare = ["Janne", "Linus", "Sara", "Alex"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm"
]
låt_längder = [200, 199, 230, 225]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0
}

def läs_heltal(fråga, felmeddelande):
    try:
        return int(input(fråga))
    except ValueError:
        raise ValueError(felmeddelande)

def inte_noll(tal, sträng):
    if tal == 0:
        raise ValueError(f"{sträng} får inte vara noll")

def inte_negativ(tal, sträng):
    if tal < 0:
        raise ValueError(f"{sträng} får inte vara negativ")

def validera_ny_användare(namn, ålder):
    if namn.strip() == "":
        raise ValueError("Namn får inte vara tomt")
    elif ålder < 13:
        raise ValueError("Ålder måste vara minst 13")
    
    användare.append(namn)
    användar_åldrar.append(ålder)

def beräkna_royalty(antal_spelningar, antal_artister, år):
    if år < 2006:
        raise ValueError("År måste vara 2006 eller senare")
    inte_negativ(antal_spelningar, "Antal spelningar")
    inte_negativ(antal_artister, "Antal artister")
    inte_noll(antal_artister, "Antal artister")
    
    total_pott = antal_spelningar * 0.04
    return total_pott / antal_artister


def visa_användare():
    print("\n--- Registrerade användare ---")
    for i in range(len(användare)):
        print(f"{i}: {användare[i]}")

    
    val = läs_heltal("Välj index för att se ålder: ", "Val måste vara ett heltal")
    if val < 0 or val > len(användare) - 1:
        raise IndexError("Index får inte vara utanför listan")
    
    print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")

def skapa_användare():
    namn = input("Ange namn på ny användare: ").strip()

    if namn == "":
        raise ValueError("Namn får inte vara tomt")
    ålder = läs_heltal("Ange ålder: ", "Ålder måste vara ett heltal")
    
    validera_ny_användare(namn, ålder)
    print(f"Användaren {namn} har lagts till!")

def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    for i in range(len(låtar)):
        print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")

    val = läs_heltal("Välj låtnummer att lägga till: ", "Val måste vara ett heltal")
    if val < 0 or val > len(låtar) - 1:
        raise IndexError("Index får inte vara utanför listan")
    
    min_spellista.append(låtar[val])
    min_spellista_längder.append(låt_längder[val])
    print(f"La till '{låtar[val]}' i din spellista.")

def visa_spellista():
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
        
    if not min_spellista_längder:
        print("Din spellista är tom!")
    else:
        snitt = sum(min_spellista_längder) / len(min_spellista_längder)
        print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")

def skapa_ny_låt():
    titel = input("Ange artist och låttitel: ").strip()
    if titel == "":
        raise ValueError("Titel får inte vara tom")


    sekunder = läs_heltal("Ange längd i sekunder: ", "Längd måste vara ett heltal")
    inte_negativ(sekunder, "Längd")
    inte_noll(sekunder, "Längd")
    
    låtar.append(titel)
    låt_längder.append(sekunder)
    print("Låten sparades!")

def köpa_premium():
    pris = 119
    kod = input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").strip().upper()
    
    try:
        slutpris = pris * rabattkoder[kod]
    except KeyError:
        raise KeyError("Felaktig rabattkod")
    
    print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")

def hantera_royalty():
    spelningar = läs_heltal("Antal spelningar: ", "Antal spelningar måste vara ett heltal")
    inte_negativ(spelningar, "Antal spelningar")
    
    artister = läs_heltal("Antal artister som delar på låten: ", "Antal artister måste vara ett heltal")
    inte_negativ(artister, "Antal artister")
    inte_noll(artister, "Antal artister")
    
    år = läs_heltal("Vilket år gäller utbetalningen? ", "År måste vara ett heltal")
    if år < 2006:
        raise ValueError("År måste vara 2006 eller senare")
    
    summa = beräkna_royalty(spelningar, artister, år)
    print(f"Utbetalning per artist: {summa:.2f} kr")

def main():
    try:
        while True:
            try:
                print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
                print("1. Visa användare")
                print("2. Registrera ny användare")
                print("3. Lägg till låt i spellista")
                print("4. Visa spellista & snittlängd")
                print("5. Lägg till ny låt i systemet")
                print("6. Köp Premium med rabattkod")
                print("7. Beräkna artist-royalty")
                print("0. Avsluta")
                
                val = input("\nVälj ett alternativ: ")
                
                if val == "1":
                    visa_användare()
                elif val == "2":
                    skapa_användare()
                elif val == "3":
                    lägg_till_i_spellista()
                elif val == "4":
                    visa_spellista()
                elif val == "5":
                    skapa_ny_låt()
                elif val == "6":
                    köpa_premium()
                elif val == "7":
                    hantera_royalty()
                elif val == "0":
                    print("Stänger ner systemet. Bra jobbat!")
                    break
                else:
                    print("Ogiltigt menyval, försök igen.")
            except (ValueError, IndexError, KeyError) as fel:
                felmeddelande = str(fel).strip("\"'")
                print(f"FEL: {felmeddelande}")
            except OverflowError:
                print("FEL: Angivna tal är för stora")
            
    except (KeyboardInterrupt, EOFError):
        print("\nStänger ner systemet. Bra jobbat!")
main()
