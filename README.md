# 🚗 AutoAssari – autoliikkeen myyntiassistentti

## Tekijä
Toni Toivanen

## Ideointi

### Mistä on kysymys?
AutoAssari on tekstipohjainen, interaktiivinen Python-sovellus, joka toimii
autoliikkeen myyjän ja asiakkaan apuna. Käyttäjä voi selata myynnissä olevia
autoja, hakea sopivaa autoa, laskea rahoituksen kuukausierän, saada
hinta-arvion omalle vaihtoautolleen ja varata koeajon.

Idea pohjautuu omaan työkokemukseeni autokaupasta: samat kysymykset
("paljonko tämä maksaa kuukaudessa?", "paljonko saan vanhasta autostani?")
toistuvat asiakkaiden kanssa päivittäin.

### Mitä ohjelma tekee?
Ohjelma näyttää päävalikon, josta käyttäjä valitsee toiminnon:

| Valinta | Toiminto | Kuvaus |
|---|---|---|
| 1 | Autovarasto | Listaa kaikki myynnissä olevat autot |
| 2 | Hae autoja | Hakee autoja merkin tai hintahaarukan perusteella |
| 3 | Rahoituslaskuri | Laskee kuukausierän käsirahan, koron ja laina-ajan perusteella |
| 4 | Vaihtoauton arvio | Antaa suuntaa-antavan hinta-arvion vuosimallin ja kilometrien perusteella |
| 5 | Varaa koeajo | Tallentaa koeajovarauksen tiedostoon |
| 0 | Lopeta | Sulkee ohjelman |

### Miten ohjelma toteutetaan?
- **Kieli:** Python 3
- **Tietorakenteet:** autovarasto on lista, jonka jokainen auto on sanakirja
  (merkki, malli, vuosimalli, kilometrit, hinta)
- **Aliohjelmat:** jokainen valikon toiminto on oma funktionsa
- **Silmukat:** päävalikko pyörii `while`-silmukassa, ja autolistat käydään
  läpi `for`-silmukalla
- **Virheenkäsittely:** käyttäjän syötteet tarkistetaan `try/except`-rakenteella,
  jotta ohjelma ei kaadu väärään syötteeseen
- **Tiedostot:** koeajovaraukset tallennetaan tiedostoon `koeajot.txt`
- **Kommentointi:** koodi kommentoidaan ja funktioille kirjoitetaan
  docstringit, joista luodaan PyDoc-dokumentti

## Suunnittelu
![AutoAssarin vuokaavio](vuokaavio.png)

## Käynnistysohje
1. Asenna Python 3 osoitteesta https://www.python.org
2. Lataa projekti: vihreä **Code**-nappi → **Download ZIP** (tai `git clone`)
3. Avaa terminaali projektikansiossa ja aja:
   ```
   python main.py
   ```

## Videodemo
[Katso videodemo YouTubessa](https://youtu.be/XpkIrnqymTo)
## Dokumentaatio

PyDoc-dokumentti: [main.html](main.html)