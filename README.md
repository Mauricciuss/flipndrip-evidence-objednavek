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

Frontend z mainu bezi na:

```text
GET /
GET /dashboard
GET /zbozi
GET /objednavky
```

Stranky `/zbozi` a `/objednavky` jsou napojene na existujici business a persistence
vrstvy.

Zakladni endpoint pro objednavky:

```text
GET /orders
```

Ten vraci seznam objednavek ulozenych v SQLite databazi naplnene daty z databazoveho
skriptu `database/seed.sql`.

Zakladni endpoint pro zbozi na sklade:

```text
GET /stock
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
`/orders` a `/stock`. Login je zatim jen puvodni frontendova kostra.

Health endpoint:

```text
GET /health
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

## Vrstvy

Projekt je rozdeleny na tri jasne vrstvy:

- `app/presentation` - HTTP vrstva ve FastAPI. Resi endpointy, dependency injection a response schemata.
- `app/business` - logicka vrstva. Obsahuje business objekty, service tridy a rozhrani mezi vrstvami.
- `app/persistence` - datova vrstva. Obsahuje SQLAlchemy modely, session a repository implementace.

Hranice vrstev jsou oddelene rozhranimi v `app/business/interfaces.py`:

- `OrderServiceInterface` pouziva presentation vrstva.
- `OrderRepositoryInterface` implementuje persistence vrstva a pouziva business vrstva.
