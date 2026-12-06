# ER-диаграмма

Схема базы данных сайта. Сейчас реализована таблица `BOARD_GAME` (каталог), остальные сущности
добавляются по модулям согласно календарному плану. Описание полей: [database.md](database.md).

```mermaid
erDiagram
    USER ||--o{ REVIEW : "пишет"
    USER ||--o{ RENTAL : "арендует"
    USER ||--o{ BOOKING : "бронирует"
    USER ||--o{ VISIT : "планирует"
    USER ||--o{ PAYMENT : "оплачивает"
    USER }o--o{ BOARD_GAME : "избранное"
    USER }o--o{ ACHIEVEMENT : "получает"
    USER }o--o{ EVENT : "записывается"
    BOARD_GAME ||--o{ REVIEW : "имеет"
    BOARD_GAME ||--o{ RENTAL : "выдается"
    BOARD_GAME |o--o{ EVENT : "игра вечера"
    CONSOLE ||--o{ CONSOLE_GAME : "содержит"
    ROOM ||--o{ BOOKING : "бронируется"
    ROOM |o--o{ EVENT : "проходит в"
    EVENT_TEMPLATE ||--o{ EVENT : "оформляет"
    USER ||--o{ NEWS : "публикует"

    BOARD_GAME {
        int id PK
        string title
        string genre
        int players_min
        int players_max
        int play_time
        decimal price
        int copies
        int tesera_id UK
        bool is_expansion
    }
    USER {
        int id PK
        string username
        string phone
        int passes
    }
    RENTAL {
        int id PK
        string method
        date date_from
        date date_to
        date returned_at
        decimal amount
        bool paid
    }
    BOOKING {
        int id PK
        datetime start
        datetime end
        string purpose
        string status
    }
    ROOM {
        int id PK
        string name
        int capacity
        decimal price_hour
    }
    EVENT {
        int id PK
        string title
        datetime start
        int seats
    }
    PAYMENT {
        int id PK
        string purpose
        decimal amount
        string status
    }
```
