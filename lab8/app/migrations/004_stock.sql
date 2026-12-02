ALTER TABLE products ADD COLUMN owner INTEGER REFERENCES users(id);
ALTER TABLE products ADD COLUMN available INTEGER NOT NULL DEFAULT 1 CHECK(available >= 0);
UPDATE products SET available=0 WHERE id IN (SELECT product FROM orders);
