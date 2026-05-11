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

Aktualne existuje jeden endpoint:

```text
GET /
```

Ten vraci jednoduchy textovy retezec.

Soucasne je dostupny Swagger na 

```text
http://localhost:8000/docs
```

## Konfigurace

Vychozi promenne prostredi jsou popsane v `.env.example`.
Docker Compose pouziva SQLite databazi ulozenou v Docker volume `flipndrip-data`.
