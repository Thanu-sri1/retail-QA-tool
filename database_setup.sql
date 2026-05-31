CREATE DATABASE IF NOT EXISTS tshirts_company;
USE tshirts_company;

-- Create t_shirts table
CREATE TABLE IF NOT EXISTS t_shirts (
    t_shirt_id INTEGER NOT NULL AUTO_INCREMENT,
    brand ENUM('Van Huesen','Levi','Nike','Adidas') NOT NULL,
    color ENUM('Red','Blue','Black','White') NOT NULL,
    size ENUM('XS','S','M','L','XL') NOT NULL,
    price INTEGER,
    stock_quantity INTEGER NOT NULL,
    PRIMARY KEY (t_shirt_id),
    CONSTRAINT t_shirts_chk_1 CHECK ((`price` between 10 and 50))
);

-- Create discounts table
CREATE TABLE IF NOT EXISTS discounts (
    discount_id INTEGER NOT NULL AUTO_INCREMENT,
    t_shirt_id INTEGER NOT NULL,
    pct_discount DECIMAL(5, 2),
    PRIMARY KEY (discount_id),
    CONSTRAINT discounts_ibfk_1 FOREIGN KEY(t_shirt_id) REFERENCES t_shirts (t_shirt_id),
    CONSTRAINT discounts_chk_1 CHECK ((`pct_discount` between 0 and 100))
);

-- Insert sample data into t_shirts
INSERT INTO t_shirts (brand, color, size, price, stock_quantity) VALUES
('Van Huesen', 'Blue', 'XL', 41, 94),
('Levi', 'Red', 'XS', 35, 70),
('Levi', 'Blue', 'XS', 28, 18),
('Nike', 'White', 'XS', 22, 91),
('Nike', 'Red', 'S', 25, 40),
('Adidas', 'Black', 'M', 30, 50),
('Adidas', 'White', 'L', 32, 60),
('Van Huesen', 'Red', 'S', 28, 30),
('Levi', 'Black', 'M', 35, 45),
('Nike', 'Blue', 'L', 29, 55);

-- Insert sample data into discounts
INSERT INTO discounts (t_shirt_id, pct_discount) VALUES
(1, 10.00),
(2, 15.00),
(3, 20.00),
(4, 5.00),
(5, 10.00);
