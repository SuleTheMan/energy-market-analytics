CREATE TABLE electricity_prices (
    timestamp TIMESTAMPTZ NOT NULL,
    bidding_zone TEXT NOT NULL,
    price DOUBLE PRECISION NOT NULL,
    PRIMARY KEY (timestamp, bidding_zone)
);

INSERT INTO electricity_prices
    (timestamp, bidding_zone, price)
VALUES
    ('2026-12-01 00:00:00+01', 'DE-LU', 100),
    ('2026-12-01 00:15:00+01', 'DE-LU', -20),
    ('2026-12-02 00:00:00+01', 'DE-LU', 220),
    ('2026-12-01 00:00:00+01', 'FR', 90);