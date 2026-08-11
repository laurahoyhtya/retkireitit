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

## Projektin nykytila

Projekti on edistetty välipalautuksen 3 tasolle.

Välipalautuksesta 2 saadun palautteen perusteella lomakkeiden
virheilmoituksia on selkeytetty, virhetilanteille on lisätty omat sivut ja
retkiraportin vapaamuotoiset havainnot on muutettu vapaaehtoisiksi.

Välipalautuksen 3 toiminnot eli käyttäjäsivut, tietokantaan tallennetut
luokittelut ja retkiraportit on toteutettu. Lopulliseen palautukseen jäävät
vielä suuren tietomäärän testaus, sivutus ja sitä tukeva indeksi sekä
lopulliselle versiolle tehtävä Pylint-tarkastus ja sen raportti.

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
