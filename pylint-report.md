# Pylint-raportti

Sovelluksen lopullinen Python-koodi tarkastettiin Pylintin versiolla 4.0.7
komennolla:

```bash
python3 -m pylint *.py
```

Pylint antoi seuraavan palautteen:

```text
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:27:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:36:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:45:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:50:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:76:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:118:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:130:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:137:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:146:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:156:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:174:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:206:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:217:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:225:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:234:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:255:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:268:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:293:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:310:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:345:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:365:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:405:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:429:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module config
config.py:1:0: C0114: Missing module docstring (missing-module-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:13:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:23:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:27:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module reports
reports.py:1:0: C0114: Missing module docstring (missing-module-docstring)
reports.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
reports.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
reports.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
reports.py:30:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module routes
routes.py:1:0: C0114: Missing module docstring (missing-module-docstring)
routes.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:21:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:33:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:47:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:55:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:61:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:76:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:95:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:104:0: C0116: Missing function or method docstring (missing-function-docstring)
routes.py:112:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module seed
seed.py:1:0: C0114: Missing module docstring (missing-module-docstring)
seed.py:13:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:25:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:40:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:55:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:62:0: C0116: Missing function or method docstring (missing-function-docstring)
seed.py:72:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:37:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:43:0: C0116: Missing function or method docstring (missing-function-docstring)

-----------------------------------
Your code has been rated at 8.60/10
```

## Docstring-ilmoitukset

Kaikki Pylintin ilmoitukset ovat tyyppiä `missing-module-docstring` tai
`missing-function-docstring`. Ne tarkoittavat, että moduulien ja funktioiden
alussa ei ole docstring-kuvauksia.

Docstringejä ei lisätty, koska niitä ei edellytetä tällä kurssilla. Sovelluksen
moduulit ovat melko lyhyitä, ja funktioiden nimet sekä niiden vastuut on pyritty
pitämään selkeinä. Tällöin lyhyet docstringit lähinnä toistaisivat koodista jo
ilmenevän asian. Kaikki muut Pylintin aiemmin osoittamat rakenteelliset
huomautukset korjattiin ennen tämän lopullisen raportin tekemistä.
