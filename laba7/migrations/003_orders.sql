CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    buyer INTEGER NOT NULL REFERENCES users(id),
    product INTEGER NOT NULL REFERENCES products(id) ON DELETE RESTRICT,
    price INTEGER NOT NULL,
    request_key TEXT NOT NULL,
    UNIQUE(buyer, request_key)
);
CREATE INDEX orders_buyer_id ON orders(buyer, id DESC);
