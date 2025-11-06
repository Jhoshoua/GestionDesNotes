create database Cyber
use Cyber
CREATE TABLE Client (
    ID INT IDENTITY(1,1) PRIMARY KEY,  -- Identifiant unique auto-incrémenté
    Nom NVARCHAR(50) NOT NULL,         -- Nom du client
    Prenom NVARCHAR(50),               -- Prénom du client
    Email NVARCHAR(100) UNIQUE,        -- Email unique
    Telephone NVARCHAR(20),            -- Numéro de téléphone
    DateCreation DATETIME DEFAULT GETDATE()  -- Date de création du client
);
select * from Client

INSERT INTO Client (Nom, Prenom, Email, Telephone)
VALUES
('Rakoto', 'Jean', 'jean.rakoto@example.com', '0321234567'),
('Randria', 'Marie', 'marie.randria@example.com', '0337654321'),
('Rabe', 'Antoine', 'antoine.rabe@example.com', '0349876543'),
('Andrianina', 'Sonia', 'sonia.andrianina@example.com', '0325678901'),
('Rasoa', 'Patrick', 'patrick.rasoa@example.com', '0331112233');

CREATE TABLE etudiants (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nom VARCHAR(100),
    note FLOAT,
    coefficient FLOAT
);
alter table etudiants (
    modify nom nvarchar(300),
);
select * from etudiants 