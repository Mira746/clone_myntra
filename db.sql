CREATE DATABASE OnlineShoppingDB;
USE OnlineShoppingDB;

-- USER TABLE
CREATE TABLE User (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    date_joined DATE
);

-- ADMIN TABLE
CREATE TABLE Admin (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL
);

-- PRODUCT TABLE
CREATE TABLE Product (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    discount DECIMAL(5,2),
    stock INT,
    image_url VARCHAR(255),
    category VARCHAR(255)
);

-- ORDER TABLE
CREATE TABLE `Order` (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    total_amount DECIMAL(10,2),
    order_date DATE,
    status VARCHAR(50),
    FOREIGN KEY (user_id) REFERENCES User(user_id)
);

-- ORDER ITEM TABLE
CREATE TABLE OrderItem (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES `Order`(order_id),
    FOREIGN KEY (product_id) REFERENCES Product(product_id)
);

-- INSERT USERS
INSERT INTO User (name, email, password, phone, date_joined) VALUES
('Alice Sharma', 'alice@gmail.com', 'alice123', '9876543210', '2023-01-10'),
('Rohit Verma', 'rohit@gmail.com', 'rohit123', '9123456780', '2023-02-12'),
('Priya Singh', 'priya@gmail.com', 'priya123', '9988776655', '2023-03-05'),
('Manish Gupta', 'manish@gmail.com', 'manish123', '9876500011', '2023-04-15'),
('Sneha Kapoor', 'sneha@gmail.com', 'sneha123', '9112233445', '2023-05-20'),
('Vikas Jain', 'vikas@gmail.com', 'vikas123', '9822112233', '2023-06-01'),
('Neha Reddy', 'neha@gmail.com', 'neha123', '9776655443', '2023-07-03'),
('Kunal Mehta', 'kunal@gmail.com', 'kunal123', '9888877766', '2023-08-10'),
('Divya Patel', 'divya@gmail.com', 'divya123', '9556677889', '2023-09-05'),
('Arjun Nair', 'arjun@gmail.com', 'arjun123', '9665544332', '2023-10-01');

-- INSERT ADMINS
INSERT INTO Admin (name, email, password) VALUES
('Super Admin', 'admin1@gmail.com', 'admin123'),
('Content Moderator', 'admin2@gmail.com', 'mod123'),
('Finance Admin', 'finance@gmail.com', 'fin123'),
('Tech Admin', 'techadmin@gmail.com', 'tech123'),
('HR Admin', 'hr@gmail.com', 'hr123'),
('Sales Admin', 'sales@gmail.com', 'sales123'),
('Inventory Admin', 'inventory@gmail.com', 'inv123'),
('Customer Care', 'support@gmail.com', 'support123'),
('Legal Admin', 'legal@gmail.com', 'legal123'),
('Marketing Admin', 'marketing@gmail.com', 'market123');

-- INSERT PRODUCTS
INSERT INTO Product (name, price, discount, stock, image_url, category) VALUES
('Casual T-Shirt', 500.00, 15.00, 120, 'img/tshirt.jpg', 'Clothing'),
('Formal Shirt', 1200.00, 10.00, 80, 'img/formalshirt.jpg', 'Clothing'),
('Denim Jeans', 2000.00, 12.00, 60, 'img/jeans.jpg', 'Clothing'),
('Summer Dress', 1800.00, 8.00, 70, 'img/dress.jpg', 'Clothing'),
('Hoodie', 1500.00, 10.00, 90, 'img/hoodie.jpg', 'Clothing'),
('Jacket', 3500.00, 15.00, 50, 'img/jacket.jpg', 'Clothing'),
('Saree', 2500.00, 5.00, 40, 'img/saree.jpg', 'Clothing'),
('Kurta Set', 2200.00, 10.00, 55, 'img/kurta.jpg', 'Clothing'),
('Sneakers', 3000.00, 20.00, 100, 'img/sneakers.jpg', 'Footwear'),
('Sandals', 1200.00, 12.00, 75, 'img/sandals.jpg', 'Footwear');

-- INSERT ORDERS
INSERT INTO `Order` (user_id, order_date, total_amount, status) VALUES
(1, '2025-08-01', 1400.00, 'Completed'),
(2, '2025-08-02', 900.00, 'Pending'),
(3, '2025-08-03', 1800.00, 'Shipped'),
(1, '2025-08-04', 750.00, 'Completed'),
(4, '2025-08-05', 2100.00, 'Cancelled'),
(5, '2025-08-06', 1200.00, 'Completed'),
(2, '2025-08-07', 600.00, 'Shipped'),
(3, '2025-08-08', 3200.00, 'Completed'),
(4, '2025-08-09', 450.00, 'Pending'),
(5, '2025-08-10', 2750.00, 'Completed');

-- INSERT ORDER ITEMS
INSERT INTO OrderItem (order_id, product_id, quantity, price) VALUES
(1, 1, 2, 1400.00),
(2, 3, 1, 900.00),
(3, 5, 3, 1800.00),
(4, 7, 1, 750.00),
(5, 9, 2, 2100.00),
(6, 2, 2, 1200.00),
(7, 4, 1, 600.00),
(8, 6, 4, 3200.00),
(9, 8, 1, 450.00),
(10, 10, 5, 2750.00);
