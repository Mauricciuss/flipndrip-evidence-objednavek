-- SQLite database export
PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "Sklad" (
    "id_Sklad" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT,
    "adresa" INTEGER,
    "spravce" INTEGER,
    FOREIGN KEY("adresa") REFERENCES "Adresa"("id_Adresa"),
    FOREIGN KEY("spravce") REFERENCES "Uzivatel"("id_Uzivatel")
);


CREATE TABLE IF NOT EXISTS "Vyrobce" (
    "id_Vyrobce" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT
);


CREATE TABLE IF NOT EXISTS "Role" (
    "id_Role" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT
);


CREATE TABLE IF NOT EXISTS "Objednavka" (
    "id_Objednavka" INTEGER PRIMARY KEY NOT NULL,
    "zakaznik" INTEGER,
    "datumVytvoreni" TEXT,
    "stav" INTEGER,
    "celkovaCena" INTEGER,
    "adresaDoruceni" INTEGER,
    "platba" INTEGER UNIQUE,
    FOREIGN KEY("adresaDoruceni") REFERENCES "Adresa"("id_Adresa"),
    FOREIGN KEY("platba") REFERENCES "Platba"("id_Platba"),
    FOREIGN KEY("stav") REFERENCES "StavObjednavky"("id_StavObjednavky"),
    FOREIGN KEY("zakaznik") REFERENCES "Zakaznik"("id_Zakaznik")
);


CREATE TABLE IF NOT EXISTS "Zakaznik" (
    "id_Zakaznik" INTEGER PRIMARY KEY NOT NULL,
    "jmeno" TEXT,
    "prijmeni" TEXT,
    "email" TEXT,
    "telefon" TEXT,
    "fakturacniAdresa" INTEGER,
    FOREIGN KEY("fakturacniAdresa") REFERENCES "Adresa"("id_Adresa")
);


CREATE TABLE IF NOT EXISTS "Doruceni" (
    "id_Doruceni" INTEGER PRIMARY KEY NOT NULL,
    "objednavka" INTEGER UNIQUE,
    "poslicek" INTEGER,
    "datumVyzvednuti" TEXT,
    "datumDoruceni" TEXT,
    FOREIGN KEY("objednavka") REFERENCES "Objednavka"("id_Objednavka"),
    FOREIGN KEY("poslicek") REFERENCES "Poslicek"("id_Poslicek")
);


CREATE TABLE IF NOT EXISTS "Naskladneni" (
    "id_Naskladneni" INTEGER PRIMARY KEY NOT NULL,
    "sklad" INTEGER,
    "produkt" INTEGER,
    "datumNaskladneni" TEXT,
    "mnozstvi" INTEGER,
    "nakupniCena" INTEGER,
    FOREIGN KEY("produkt") REFERENCES "Produkt"("id_Produkt"),
    FOREIGN KEY("sklad") REFERENCES "Sklad"("id_Sklad")
);


CREATE TABLE IF NOT EXISTS "Platba" (
    "id_Platba" INTEGER PRIMARY KEY NOT NULL,
    "castka" INTEGER,
    "mena" INTEGER,
    "datum" TEXT,
    FOREIGN KEY("mena") REFERENCES "Mena"("id_Mena")
);


CREATE TABLE IF NOT EXISTS "Objednavka_Produkt" (
    "id_Objednavka" INTEGER NOT NULL,
    "id_Produkt" INTEGER NOT NULL,
    "mnozstvi" INTEGER DEFAULT 1,
    "cenaZaKus" INTEGER,
    PRIMARY KEY ("id_Objednavka", "id_Produkt"),
    FOREIGN KEY("id_Objednavka") REFERENCES "Objednavka"("id_Objednavka"),
    FOREIGN KEY("id_Produkt") REFERENCES "Produkt"("id_Produkt")
);


CREATE TABLE IF NOT EXISTS "Mena" (
    "id_Mena" INTEGER PRIMARY KEY NOT NULL,
    "mena" TEXT
);


CREATE TABLE IF NOT EXISTS "Kategorie" (
    "id_Kategorie" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT
);


CREATE TABLE IF NOT EXISTS "Lokalita" (
    "id_Lokalita" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT
);


CREATE TABLE IF NOT EXISTS "Produkt" (
    "id_Produkt" INTEGER PRIMARY KEY NOT NULL,
    "nazev" TEXT,
    "kategorie" INTEGER,
    "vyrobce" INTEGER,
    "velikost" TEXT,
    "cena" INTEGER,
    FOREIGN KEY("kategorie") REFERENCES "Kategorie"("id_Kategorie"),
    FOREIGN KEY("vyrobce") REFERENCES "Vyrobce"("id_Vyrobce")
);


CREATE TABLE IF NOT EXISTS "StavObjednavky" (
    "id_StavObjednavky" INTEGER PRIMARY KEY NOT NULL,
    "stav" TEXT
);


CREATE TABLE IF NOT EXISTS "Poslicek" (
    "id_Poslicek" INTEGER PRIMARY KEY NOT NULL,
    "jmeno" TEXT,
    "prijmeni" TEXT,
    "lokalita" INTEGER,
    "zatizeni" INTEGER,
    "uzivatel" INTEGER UNIQUE,
    FOREIGN KEY("lokalita") REFERENCES "Lokalita"("id_Lokalita"),
    FOREIGN KEY("uzivatel") REFERENCES "Uzivatel"("id_Uzivatel"),
    FOREIGN KEY("zatizeni") REFERENCES "Zatizeni"("id_zatizeni")
);


CREATE TABLE IF NOT EXISTS "Zatizeni" (
    "id_zatizeni" INTEGER PRIMARY KEY NOT NULL,
    "zatizeni" TEXT
);


CREATE TABLE IF NOT EXISTS "Uzivatel" (
    "id_Uzivatel" INTEGER PRIMARY KEY NOT NULL,
    "username" TEXT UNIQUE,
    "password" TEXT,
    "role" INTEGER,
    FOREIGN KEY("role") REFERENCES "Role"("id_Role")
);


CREATE TABLE IF NOT EXISTS "Adresa" (
    "id_Adresa" INTEGER PRIMARY KEY NOT NULL,
    "ulice" TEXT,
    "mesto" TEXT,
    "PSC" TEXT
);


COMMIT;
