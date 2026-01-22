BEGIN TRANSACTION;
CREATE TABLE demo_bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
INSERT INTO "demo_bookings" VALUES(1,'Pragati Wale','walepragati05@gmail.com','7249190543','hi','2026-01-21 09:36:35');
CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        );
INSERT INTO "users" VALUES(1,'admin','password');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('users',1);
INSERT INTO "sqlite_sequence" VALUES('demo_bookings',1);
COMMIT;
