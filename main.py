"""
AutoAssari: autoliikkeen myyntiassistentti.

Tekstipohjainen, interaktiivinen Python-sovellus, jolla voi selata
autovarastoa, hakea autoja, laskea rahoituksen kuukausierän, arvioida
vaihtoauton hinnan ja varata koeajon.

Tekijä: Toni Toivanen
Käynnistys: python main.py
"""

from datetime import date

# Tiedosto, johon koeajovaraukset tallennetaan
KOEAJOTIEDOSTO = "koeajot.txt"

# Autovarasto: lista, jonka jokainen alkio on yhtä autoa kuvaava sanakirja
autovarasto = [
    {"merkki": "Toyota", "malli": "Corolla", "vuosi": 2020, "km": 65000, "hinta": 18900},
    {"merkki": "Skoda", "malli": "Octavia", "vuosi": 2019, "km": 98000, "hinta": 16500},
    {"merkki": "Volkswagen", "malli": "Golf", "vuosi": 2021, "km": 42000, "hinta": 22400},
    {"merkki": "Volvo", "malli": "V60", "vuosi": 2018, "km": 135000, "hinta": 19900},
    {"merkki": "Kia", "malli": "Niro", "vuosi": 2022, "km": 30000, "hinta": 26900},
    {"merkki": "Toyota", "malli": "RAV4", "vuosi": 2019, "km": 88000, "hinta": 27500},
]


def kysy_luku(kehote, tyyppi=float):
    """
    Kysyy käyttäjältä luvun ja toistaa kysymyksen, kunnes syöte on kelvollinen.

    Parametrit:
        kehote: teksti, joka näytetään käyttäjälle
        tyyppi: float (desimaaliluku) tai int (kokonaisluku)
    Palauttaa:
        käyttäjän antaman luvun
    """
    while True:
        syote = input(kehote).replace(",", ".")  # sallitaan myös pilkku desimaalina
        try:
            luku = tyyppi(syote)
            if luku < 0:
                print("Luku ei voi olla negatiivinen.")
                continue
            return luku
        except ValueError:
            print("Virheellinen syöte, anna luku.")


def tulosta_auto(numero, auto):
    """Tulostaa yhden auton tiedot yhdelle riville numeroituna."""
    # Tuhaterottimeksi välilyönti suomalaiseen tapaan (65 000 eikä 65,000)
    km = f"{auto['km']:,}".replace(",", " ")
    hinta = f"{auto['hinta']:,}".replace(",", " ")
    print(f"{numero:>2}. {auto['merkki']} {auto['malli']} ({auto['vuosi']}), {km} km, {hinta} €")


def nayta_valikko():
    """Tulostaa ohjelman päävalikon."""
    print("\n===== AutoAssari =====")
    print("1) Näytä autovarasto")
    print("2) Hae autoja")
    print("3) Rahoituslaskuri")
    print("4) Vaihtoauton hinta-arvio")
    print("5) Varaa koeajo")
    print("0) Lopeta")


def nayta_autovarasto(autot):
    """Listaa kaikki varaston autot for-silmukalla."""
    print("\n--- Myynnissä olevat autot ---")
    for i, auto in enumerate(autot, start=1):
        tulosta_auto(i, auto)


def hae_autoja(autot):
    """
    Hakee autoja joko merkin tai hintahaarukan perusteella
    ja tulostaa hakuehtoihin sopivat autot.
    """
    print("\nHae: 1) merkin mukaan  2) hintahaarukan mukaan")
    tapa = input("Valinta: ")

    tulokset = []  # tähän listaan kerätään hakuun sopivat autot

    if tapa == "1":
        merkki = input("Anna merkki: ").strip().lower()
        for auto in autot:
            if auto["merkki"].lower() == merkki:
                tulokset.append(auto)
    elif tapa == "2":
        alin = kysy_luku("Alin hinta (€): ")
        ylin = kysy_luku("Ylin hinta (€): ")
        for auto in autot:
            if alin <= auto["hinta"] <= ylin:
                tulokset.append(auto)
    else:
        print("Tuntematon hakutapa.")
        return

    # Tulostetaan hakutulokset tai ilmoitus, jos mitään ei löytynyt
    if tulokset:
        print(f"\nLöytyi {len(tulokset)} autoa:")
        for i, auto in enumerate(tulokset, start=1):
            tulosta_auto(i, auto)
    else:
        print("Hakuehtoihin sopivia autoja ei löytynyt.")


def laske_kuukausiera(lainasumma, vuosikorko, kuukaudet):
    """
    Laskee lainan kuukausierän annuiteettikaavalla.

    Parametrit:
        lainasumma: lainattava summa euroina
        vuosikorko: vuosikorko prosentteina (esim. 4.9)
        kuukaudet: laina-aika kuukausina
    Palauttaa:
        kuukausierän kahden desimaalin tarkkuudella
    """
    kk_korko = vuosikorko / 100 / 12
    if kk_korko == 0:
        # Korottomassa lainassa summa jaetaan tasan kuukausille
        return round(lainasumma / kuukaudet, 2)
    era = lainasumma * kk_korko / (1 - (1 + kk_korko) ** -kuukaudet)
    return round(era, 2)


def rahoituslaskuri():
    """Kysyy rahoituksen tiedot käyttäjältä ja tulostaa kuukausierän."""
    print("\n--- Rahoituslaskuri ---")
    hinta = kysy_luku("Auton hinta (€): ")
    kasiraha = kysy_luku("Käsiraha (€): ")
    if kasiraha >= hinta:
        print("Käsiraha kattaa koko hinnan, rahoitusta ei tarvita.")
        return
    korko = kysy_luku("Vuosikorko (%): ")
    kuukaudet = kysy_luku("Laina-aika (kk): ", int)
    if kuukaudet == 0:
        print("Laina-ajan pitää olla vähintään 1 kuukausi.")
        return

    lainasumma = hinta - kasiraha
    era = laske_kuukausiera(lainasumma, korko, kuukaudet)
    yhteensa = era * kuukaudet

    print(f"\nLainasumma: {lainasumma:.2f} €")
    print(f"Kuukausierä: {era:.2f} €")
    print(f"Maksat yhteensä: {yhteensa:.2f} € (korkoja {yhteensa - lainasumma:.2f} €)")


def arvioi_vaihtoauto():
    """
    Antaa suuntaa-antavan hinta-arvion vaihtoautolle.
    Arvo laskee 15 % vuodessa, ja jokainen ajettu kilometri vähentää 3 senttiä.
    """
    print("\n--- Vaihtoauton hinta-arvio ---")
    uushinta = kysy_luku("Auton hinta uutena (€): ")
    vuosimalli = kysy_luku("Vuosimalli: ", int)
    km = kysy_luku("Ajetut kilometrit: ", int)

    ika = date.today().year - vuosimalli
    if ika < 0:
        print("Vuosimalli ei voi olla tulevaisuudessa.")
        return

    arvo = uushinta * (0.85 ** ika)  # arvonalennus vuosien mukaan
    arvo -= km * 0.03                # arvonalennus kilometrien mukaan
    arvo = max(arvo, 500)            # alin hinta-arvio on 500 €

    print(f"\nAuton ikä: {ika} vuotta")
    print(f"Arvioitu vaihtohinta: noin {round(arvo, -2):.0f} €")
    print("(Arvio on suuntaa-antava, lopullinen hinta tarkistetaan liikkeessä.)")


def varaa_koeajo(autot):
    """Varaa koeajon valitulle autolle ja tallentaa varauksen tiedostoon."""
    nayta_autovarasto(autot)
    numero = kysy_luku("\nValitse auton numero: ", int)

    # Tarkistetaan, että numero on listan rajoissa
    if numero < 1 or numero > len(autot):
        print("Virheellinen auton numero.")
        return

    auto = autot[numero - 1]
    nimi = input("Nimesi: ").strip()
    puhelin = input("Puhelinnumero: ").strip()
    paiva = input("Toivottu päivä (pp.kk.vvvv): ").strip()

    if not nimi or not puhelin or not paiva:
        print("Kaikki tiedot ovat pakollisia, varausta ei tehty.")
        return

    rivi = f"{paiva}; {nimi}; {puhelin}; {auto['merkki']} {auto['malli']} ({auto['vuosi']})\n"

    # Lisätään varaus tiedoston loppuun ("a" = append)
    with open(KOEAJOTIEDOSTO, "a", encoding="utf-8") as tiedosto:
        tiedosto.write(rivi)

    print(f"\nKoeajo varattu: {auto['merkki']} {auto['malli']}, {paiva}. Tervetuloa!")


def main():
    """Pääohjelma: näyttää valikon while-silmukassa, kunnes käyttäjä lopettaa."""
    print("Tervetuloa AutoAssariin!")
    while True:
        nayta_valikko()
        valinta = input("Valinta: ").strip()

        if valinta == "1":
            nayta_autovarasto(autovarasto)
        elif valinta == "2":
            hae_autoja(autovarasto)
        elif valinta == "3":
            rahoituslaskuri()
        elif valinta == "4":
            arvioi_vaihtoauto()
        elif valinta == "5":
            varaa_koeajo(autovarasto)
        elif valinta == "0":
            print("Kiitos käynnistä!")
            break
        else:
            print("Virheellinen valinta, yritä uudelleen.")


# Ohjelma käynnistyy vain, kun tiedosto ajetaan suoraan (ei importattaessa)
if __name__ == "__main__":
    main()
