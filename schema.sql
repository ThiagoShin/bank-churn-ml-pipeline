-- Deleta a tabela se já existir
DROP TABLE IF EXISTS customers;

-- Cria a tabela
CREATE TABLE customers (
    customer_id      INT PRIMARY KEY,
    credit_score     INT,
    country          VARCHAR(20),
    gender           VARCHAR(6),
    age              INT,
    tenure           INT,
    balance          FLOAT,
    products_number  INT,
    credit_card      INT,
    active_member    INT,
    estimated_salary FLOAT,
    churn            INT
);