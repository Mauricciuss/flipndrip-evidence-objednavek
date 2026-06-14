# FlipnDrip Evidence Objednavek

Minimalni zaklad interni aplikace pro evidenci objednavek, skladu a dorucovani FlipnDrip.

## Stack

- FastAPI
- Jinja2 sablony
- SQLAlchemy ORM
- SQLite
- Docker a Docker Compose

Alembic migrace, testy a databazova struktura zatim nejsou soucasti tohoto zakladu.

## Spusteni

```bash
sudo apt install python3
sudo snap install docker
```

```bash
sudo docker compose up --build web
```

Aplikace potom bezi na:

```text
http://localhost:8000
```

Frontend bezi na:

```text
GET /
GET /dashboard
GET /objednavky
GET /objednavky/{id}
GET /zbozi
```

Stranky `/zbozi` a `/objednavky` jsou napojene na existujici business a persistence
vrstvy. Login pouziva uzivatele ulozene v databazi; seed obsahuje napr.
`admin_pavel` / `hash123`.

Zakladni endpoint pro objednavky:

```text
GET /api/orders
```

Ten vraci seznam objednavek ulozenych v SQLite databazi naplnene daty z databazoveho
skriptu `database/seed.sql`.

Zakladni endpoint pro zbozi na sklade:

```text
GET /api/stock
```

Ten vraci produkty ze skladove databaze vcetne kategorie, vyrobce, velikosti, ceny a
aktualne secteneho naskladneneho mnozstvi.

Kompatibilni endpointy z mainu:

```text
GET /api/objednavky
GET /api/zbozi
POST /api/login
```

Endpointy `/api/objednavky` a `/api/zbozi` pouzivaji stejne service vrstvy jako
`/api/orders` a `/api/stock`.

Health endpoint:

```text
GET /api/health
```

Soucasne je dostupny Swagger na 

```text
http://localhost:8000/docs
```

## Konfigurace

Vychozi promenne prostredi jsou popsane v `.env.example`.
Docker Compose pouziva SQLite databazi ulozenou v Docker volume `flipndrip-data`.
Lokalne je runtime databaze v adresari `data/`, ktery neni verzovany v gitu. V gitu
zustavaji pouze databazove skripty ve slozce `database/`.

## Dokumentace

Staticka HTML dokumentace se generuje pres `pdocs` ze zdrojoveho kodu v `app/`.
CI pipeline automaticky vytvori artefakt `docs/` ktery obsahuje kompletni dokumentaci
rozhrani, trid a metod pouzitych v pripadech uziti


```bash
pip install -r requirements.txt
python -m pdocs --html --force --output-dir docs app
```

## Vrstvy

Projekt je rozdeleny na tri jasne vrstvy:

- `app/presentation` - HTTP vrstva ve FastAPI. Resi endpointy a response schemata.
- `app/business` - logicka vrstva. Obsahuje business objekty a service tridy.
- `app/persistence` - datova vrstva se SQLAlchemy implementacemi repository trid.
- `app/interfaces.py` - kontrakty mezi vrstvami. Jsou mimo konkretni vrstvy, aby jedna
  implementacni vrstva nevlastnila rozhrani druhe.

Hranice vrstev jsou oddelene rozhranimi v `app/interfaces.py`:

- `AuthenticationServiceInterface`, `OrderServiceInterface` a `InventoryServiceInterface`
  pouziva presentation vrstva.
- `AuthenticationRepositoryInterface`, `OrderRepositoryInterface` a
  `InventoryRepositoryInterface` implementuje persistence vrstva a pouziva business vrstva.
