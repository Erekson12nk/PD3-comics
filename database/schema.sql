-- SQL-скрипт создания таблиц каталога (сгенерирован командой: python manage.py sqlmigrate games 0001)
-- Диалект SQLite (база для разработки). На сервере используется PostgreSQL, таблицы создаются миграциями Django.

BEGIN;
--
-- Create model BoardGame
--
CREATE TABLE "games_boardgame" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "title" varchar(150) NOT NULL, "description" text NOT NULL, "genre" varchar(60) NOT NULL, "players_min" smallint unsigned NOT NULL CHECK ("players_min" >= 0), "players_max" smallint unsigned NOT NULL CHECK ("players_max" >= 0), "play_time" smallint unsigned NOT NULL CHECK ("play_time" >= 0), "age_min" smallint unsigned NULL CHECK ("age_min" >= 0), "year" smallint unsigned NULL CHECK ("year" >= 0), "image_url" varchar(200) NOT NULL, "price" decimal NOT NULL, "copies" smallint unsigned NOT NULL CHECK ("copies" >= 0), "tesera_id" integer unsigned NULL UNIQUE CHECK ("tesera_id" >= 0), "is_expansion" bool NOT NULL);
COMMIT;
