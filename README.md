# Retkireitit

## Sovelluksen toiminnot

- Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
- Käyttäjä pystyy lisäämään reittejä sekä muokkaamaan ja poistamaan
  lisäämiään reittejä.
- Käyttäjä näkee sekä itse lisäämänsä että muiden käyttäjien lisäämät reitit.
- Käyttäjä pystyy etsimään reittejä reitin nimen tai alueen perusteella.
- Käyttäjäsivu näyttää käyttäjän lisäämien reittien ja retkiraporttien määrät
  sekä listat käyttäjän lisäämistä reiteistä ja retkiraporteista.
- Käyttäjä valitsee reitille vaikeustason, maastotyypin ja saavutettavuuden.
  Luokittelujen vaihtoehdot on tallennettu tietokantaan.
- Käyttäjä pystyy lisäämään omiin ja muiden käyttäjien reitteihin
  retkiraportin, jossa hän antaa arvosanan, valitsee reitin kunnon ja voi
  kirjoittaa havaintoja.
- Reitin sivulla näytetään retkiraportit ja arvioiden keskiarvo.
- Käyttäjä pystyy poistamaan oman retkiraporttinsa.

## Projektin tila

Sovellus on valmis loppupalautukseen.

Välipalautuksesta 2 saadun palautteen perusteella lomakkeiden
virheilmoituksia on selkeytetty, virhetilanteille on lisätty omat sivut ja
retkiraportin vapaamuotoiset havainnot on muutettu vapaaehtoisiksi.

Välipalautuksesta 3 saadun palautteen perusteella tavallisten syötevirheiden
käsittelyä on parannettu ja reitin omistajuuden tarkistus on keskitetty yhteen
funktioon. Loppupalautusta varten reittilistoihin on lisätty sivutus,
tietokantaan tarvittavat indeksit ja suuren tietomäärän testiaineisto.
Lopulliselle versiolle on tehty myös Pylint-tarkastus.

## Sovelluksen asennus

Ohjeet toimivat macOS- ja Linux-ympäristöissä. Tarkista ensin, että Python ja
SQLite ovat käytettävissä:

```bash
python3 --version
sqlite3 --version
```

Kloonaa repositorio ja siirry sen hakemistoon:

```bash
git clone https://github.com/laurahoyhtya/retkireitit.git
cd retkireitit
```

Luo virtuaaliympäristö ja asenna Flask:

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install flask
```

Luo tietokannan taulut ja lisää luokittelujen vaihtoehdot:

```bash
sqlite3 database.db < schema.sql
sqlite3 database.db < init.sql
```

Käynnistä sovellus:

```bash
flask run
```

Sovellusta voi käyttää osoitteessa <http://127.0.0.1:5000>.

## Sovelluksen testaaminen

1. Luo kaksi eri käyttäjätunnusta.
2. Lisää ensimmäisellä tunnuksella reitti. Valitse jokaisesta luokittelusta
   vaihtoehto ja kuvaile reitin kulku esimerkiksi polkujen, katujen,
   risteysten tai maamerkkien avulla usealle riville.
3. Tarkista, että reitti ja sen luokittelut näkyvät reitin sivulla ja että
   kuvauksen rivinvaihdot säilyvät.
4. Avaa uuden reitin lomake uudelleen ja kokeile lähettää se siten, että nimi,
   alue, lähtöpaikka ja kuvaus sisältävät vain välilyönnin. Tarkista, että
   kaikki neljä virheilmoitusta näkyvät samalla kertaa lomakkeen yläpuolella.
5. Kokeile reitin etsimistä reitin nimellä ja alueella.
6. Muokkaa reitin tietoja ja luokitteluja.
7. Lisää reitille retkiraportti, jossa on arvosana ja reitin kunto. Jätä
   vapaaehtoiset havainnot tyhjiksi.
8. Kirjaudu toisella tunnuksella ja lisää ensimmäisen käyttäjän reitille
   retkiraportti, johon kirjoitat myös havaintoja.
9. Tarkista reitin sivulta raporttien määrä, arvioiden keskiarvo ja molemmat
   retkiraportit.
10. Avaa kummankin käyttäjän käyttäjäsivu käyttäjänimestä ja tarkista tilastot
    sekä käyttäjän lisäämät reitit ja retkiraportit.
11. Tarkista, ettei toisella käyttäjällä näy ensimmäisen käyttäjän reitin
    muokkaus- tai poistamislinkkejä.
12. Poista oma retkiraportti ja tarkista, että se poistuu reitin sivulta.
13. Avaa osoite <http://127.0.0.1:5000/route/999999> ja tarkista, että sovellus
    näyttää oman sivunsa puuttuvalle reitille.
14. Kirjaudu ulos, avaa osoite <http://127.0.0.1:5000/new_route> ja tarkista,
    että sovellus näyttää oman sivunsa estetylle toiminnolle.
15. Kirjaudu takaisin ensimmäisellä tunnuksella ja poista reitti.

## Suuren tietomäärän testaus

Tiedosto `seed.py` luo tietokantaan seuraavan testiaineiston:

- 1 000 käyttäjää
- 100 000 reittiä
- 300 000 reittiluokitusta
- 1 000 000 retkiraporttia

Testiaineisto luodaan vasta sen jälkeen, kun tietokanta on alustettu
asennusohjeen mukaisesti. Komento poistaa tietokannasta aiemmat käyttäjät,
reitit ja retkiraportit, joten sitä ei pidä suorittaa tietokannalle, jonka
sisältö halutaan säilyttää.

```bash
python3 seed.py
```

Testiaineistoon voi kirjautua tunnuksella `test_user_1` ja salasanalla
`salasana123`.

Sivutus näyttää kymmenen reittiä kerrallaan. Testiaineistolla etusivulle
muodostuu 10 000 sivua. Testissä avattiin etusivun ensimmäinen, keskimmäinen
ja viimeinen sivu, reittisivu, käyttäjäsivu sekä kaikkia reittejä vastaava
haku. Kaikki sivut avautuivat oikein, eikä selaimeen yritetty ladata koko
reittimäärää kerralla.

Alla olevat ajat ovat viiden sivupyynnön mediaaneja yhden lämmittelypyynnön
jälkeen. Indeksivertailua varten indeksit poistettiin vain paikallisesta
testitietokannasta mittauksen ajaksi ja luotiin sen jälkeen takaisin.
Mittauskoodia ei ole jätetty sovellukseen.

| Testattu sivu | Ilman indeksejä | Indeksien kanssa |
| --- | ---: | ---: |
| Etusivun ensimmäinen sivu | 0,0025 s | 0,0008 s |
| Etusivun viimeinen sivu | 0,0158 s | 0,0136 s |
| Yksittäinen reitti | 0,0729 s | 0,0007 s |
| Käyttäjäsivu | 0,1007 s | 0,0092 s |
| Reittihaku | 0,0091 s | 0,0088 s |

Indeksit nopeuttavat erityisesti yksittäisen reitin retkiraporttien ja
käyttäjän lisäämien tietojen hakemista. SQLite käytti mittauksessa indeksejä
sarakkeiden `routes.user_id`, `trip_reports.route_id` ja
`trip_reports.user_id` perusteella tehtyihin hakuihin. Reittihaun tavallinen
indeksi ei olisi hyödyllinen, koska haku etsii merkkijonoa myös nimen tai
alueen keskeltä.

## Pylint

Sovelluksen lopullinen Python-koodi tarkastettiin Pylintin versiolla 4.0.7.
Tarkastuksen muuttamaton tuloste ja ilmoitusten perustelut ovat tiedostossa
[pylint-report.md](pylint-report.md).

Tarkastuksen voi toistaa virtuaaliympäristössä komennoilla:

```bash
python3 -m pip install pylint==4.0.7
python3 -m pylint *.py
```

## Sovellus verkossa

[Retkireitit Renderissä](https://retkireitit.onrender.com/)
