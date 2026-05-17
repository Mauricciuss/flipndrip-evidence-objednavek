PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

INSERT INTO "Role" VALUES (1, 'Admin'), (2, 'Poslíček'), (3, 'Zákazník');
INSERT INTO "Mena" VALUES (1, 'CZK'), (2, 'EUR');
INSERT INTO "StavObjednavky" VALUES (1, 'Přijata'), (2, 'Expedována'), (3, 'Doručena'), (4, 'Zrušena');
INSERT INTO "Zatizeni" VALUES (1, 'Volný'), (2, 'Na cestě'), (3, 'Plně vytížen');
INSERT INTO "Kategorie" VALUES (1, 'Trička'), (2, 'Mikiny'), (3, 'Doplňky');
INSERT INTO "Lokalita" VALUES (1, 'Praha'), (2, 'Brno'), (3, 'Plzeň');
INSERT INTO "Vyrobce" VALUES (1, 'Gildan'), (2, 'Fruit of the Loom'), (3, 'Vlastní výroba');

INSERT INTO "Adresa" VALUES 
(1, 'Hlavní 123', 'Praha', '110 00'),
(2, 'Vedlejší 45', 'Brno', '602 00'),
(3, 'Náměstí Svobody 1', 'Plzeň', '301 00'),
(4, 'U Potoka 8', 'Ostrava', '700 30'),
(5, 'Krátká 12', 'Liberec', '460 01');

INSERT INTO "Uzivatel" VALUES 
(1, 'admin_pavel', 'hash123', 1),
(2, 'poslicek_jan', 'pass456', 2),
(3, 'poslicek_petr', 'pass789', 2),
(4, 'poslicek_lucie', 'pass101', 2),
(5, 'poslicek_marek', 'pass202', 2),
(6, 'poslicek_alena', 'pass303', 2),
(7, 'test', 'test', 1);

INSERT INTO "Poslicek" VALUES 
(1, 'Jan', 'Novák', 1, 1, 2),
(2, 'Petr', 'Svoboda', 1, 2, 3),
(3, 'Lucie', 'Dvořáková', 2, 1, 4),
(4, 'Marek', 'Černý', 3, 1, 5),
(5, 'Alena', 'Kučerová', 1, 3, 6);

INSERT INTO "Sklad" VALUES (1, 'Centrální sklad Praha', 1, 1);
INSERT INTO "Sklad" VALUES (2, 'Venkovský sklad Brno', 2, 1);

INSERT INTO "Produkt" VALUES 
(1, 'Tričko "Kód je život" černé', 1, 1, 'L', 499),
(2, 'Tričko "Kód je život" bílé', 1, 1, 'M', 499),
(3, 'Mikina s logem "Binary"', 2, 3, 'XL', 1299),
(4, 'Plátěná taška "Eco-Dev"', 3, 2, 'Univerzální', 250),
(5, 'Tričko "I Love SQL"', 1, 2, 'S', 450);

INSERT INTO "Naskladneni" (id_Naskladneni, sklad, produkt, datumNaskladneni, mnozstvi, nakupniCena) VALUES
(1, 1, 1, '2026-05-07', 40, 280),
(2, 1, 2, '2026-05-07', 35, 280),
(3, 1, 3, '2026-05-07', 20, 760),
(4, 1, 4, '2026-05-08', 60, 110),
(5, 1, 5, '2026-05-08', 30, 250);

INSERT INTO "Zakaznik" VALUES 
(1, 'Martin', 'Beneš', 'martin.benes@email.cz', '+420 777 111 222', 4),
(2, 'Jana', 'Veselá', 'jana.vesela@seznam.cz', '+420 606 333 444', 5),
(3, 'Karel', 'Marný', 'karel.marny@seznam.cz', '+420 111 222 333', 1),
(4, 'Petra', 'Rychlá', 'petra.rychla@gmail.com', '+420 444 555 666', 2),
(5, 'Ondřej', 'Skočdopole', 'ondra.skoc@email.cz', '+420 777 888 999', 3),
(6, 'Eva', 'Malá', 'eva.mala@volny.cz', '+420 222 333 444', 4);

INSERT INTO "Platba" (id_Platba, castka, mena, datum) VALUES 
(1, 499, 1, '2026-05-08'), (2, 1299, 1, '2026-05-08'), (3, 499, 1, '2026-05-09'), 
(4, 1299, 1, '2026-05-09'), (5, 250, 1, '2026-05-10'), (6, 949, 1, '2026-05-10'), 
(7, 499, 1, '2026-05-11'), (8, 450, 1, '2026-05-11'), (9, 1798, 1, '2026-05-12'), 
(10, 499, 1, '2026-05-12'), (11, 1299, 1, '2026-05-13'), (12, 250, 1, '2026-05-13'), 
(13, 749, 1, '2026-05-14'), (14, 450, 1, '2026-05-14'), (15, 499, 1, '2026-05-15'), 
(16, 1299, 1, '2026-05-15'), (17, 250, 1, '2026-05-16'), (18, 949, 1, '2026-05-16'), 
(19, 499, 1, '2026-05-17'), (20, 450, 1, '2026-05-17'), (21, 1549, 1, '2026-05-18'), 
(22, 2048, 1, '2026-05-18');

INSERT INTO "Objednavka" (id_Objednavka, zakaznik, datumVytvoreni, stav, celkovaCena, adresaDoruceni, platba) VALUES 
(1, 1, '2026-05-08', 2, 499, 4, 1),    (2, 2, '2026-05-08', 1, 1299, 5, 2),
(3, 3, '2026-05-09', 3, 499, 1, 3),    (4, 4, '2026-05-09', 2, 1299, 2, 4),
(5, 5, '2026-05-10', 1, 250, 3, 5),    (6, 6, '2026-05-10', 3, 949, 4, 6),
(7, 1, '2026-05-11', 2, 499, 4, 7),    (8, 2, '2026-05-11', 4, 450, 5, 8),
(9, 3, '2026-05-12', 3, 1798, 1, 9),   (10, 4, '2026-05-12', 1, 499, 2, 10),
(11, 5, '2026-05-13', 2, 1299, 3, 11), (12, 6, '2026-05-13', 3, 250, 4, 12),
(13, 1, '2026-05-14', 1, 749, 4, 13),  (14, 2, '2026-05-14', 2, 450, 5, 14),
(15, 3, '2026-05-15', 3, 499, 1, 15),  (16, 4, '2026-05-15', 4, 1299, 2, 16),
(17, 5, '2026-05-16', 1, 250, 3, 17),  (18, 6, '2026-05-16', 2, 949, 4, 18),
(19, 1, '2026-05-17', 3, 499, 4, 19),  (20, 2, '2026-05-17', 1, 450, 5, 20),
(21, 3, '2026-05-18', 2, 1549, 1, 21), (22, 4, '2026-05-18', 1, 2048, 2, 22);

INSERT INTO "Objednavka_Produkt" VALUES 
(1, 1, 1, 499), (2, 3, 1, 1299), (3, 1, 1, 499), (4, 3, 1, 1299), (5, 4, 1, 250), 
(6, 2, 1, 499), (6, 5, 1, 450), (7, 1, 1, 499), (8, 5, 1, 450), (9, 1, 2, 499), 
(9, 2, 1, 499), (9, 5, 1, 450), (10, 2, 1, 499), (11, 3, 1, 1299), (12, 4, 1, 250), 
(13, 1, 1, 499), (13, 4, 1, 250), (14, 5, 1, 450), (15, 1, 1, 499), (16, 3, 1, 1299), 
(17, 4, 1, 250), (18, 2, 1, 499), (18, 5, 1, 450), (19, 2, 1, 499), (20, 5, 1, 450), 
(21, 3, 1, 1299), (21, 4, 1, 250), (22, 3, 1, 1299), (22, 1, 1, 499), (22, 4, 1, 250);

INSERT INTO "Doruceni" VALUES 
(1, 1, 1, '2026-05-08 10:00', NULL),
(2, 3, 2, '2026-05-09 08:00', '2026-05-09 14:00'),
(3, 4, 3, '2026-05-10 09:00', NULL),
(4, 6, 1, '2026-05-11 10:00', '2026-05-11 11:30'),
(5, 7, 4, '2026-05-12 12:00', NULL);

COMMIT;
