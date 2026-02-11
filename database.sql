CREATE TABLE links (
    short_code VARCHAR PRIMARY KEY,
    original_url TEXT NOT NULL,
    seller_id VARCHAR NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_seller_url UNIQUE (original_url, seller_id)
);

CREATE TABLE clicks (
    id SERIAL PRIMARY KEY,
    short_code VARCHAR REFERENCES links(short_code),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
