
DROP TABLE IF EXISTS employe;
DROP TABLE IF EXISTS departement_usine;


CREATE TABLE departement_usine (
    id_departement INT AUTO_INCREMENT PRIMARY KEY,
    nom_departement VARCHAR(255) NOT NULL,
    logo VARCHAR(255) NOT NULL
);


CREATE TABLE employe (
    id_employe INT AUTO_INCREMENT PRIMARY KEY,
    nom_employe VARCHAR(255) NOT NULL,
    ville_dept VARCHAR(255) NOT NULL,
    date_embauche DATE NOT NULL,
    indice INT NOT NULL,
    salaire DECIMAL(10,2) NOT NULL,
    photo VARCHAR(255) DEFAULT 'no_photo.jpg',
    departement_id INT NOT NULL
);

INSERT INTO departement_usine (id_departement, nom_departement, logo)
VALUES
(NULL, 'Production','logo_production.png'),
(NULL, 'Marketing','logo_marketing.png'),
(NULL, 'Méthode','logo_methode.png'),
(NULL, 'Recherche et développement','logo_recherche_et_developpement.png');



INSERT INTO employe (id_employe, nom_employe, ville_dept, date_embauche, indice, salaire, photo, departement_id) VALUES
(NULL,'Gauthier', 'Belfort', '2011-09-06', 395, 2500 ,'employe1.png', 2),
(NULL,'Peslier', 'Valdoie', '2009-02-01', 375, 2800 ,'employe2.png', 1),
(NULL,'Rousselet', 'Savoyeux', '2010-05-15', 295, 2000 ,'employe3.png', 3),
(NULL,'Perez', 'Besançon', '2009-02-01', 255, 1500 ,'employe4.png', 1),
(NULL,'Benatti', 'Pont-de-Planches', '2011-09-06', 285, 1900 ,'employe5.png', 3),
(NULL,'Thiebaud', 'Frotey', '2011-09-06', 295, 2000 ,'employe6.png', 1),
(NULL,'Gauthier', 'Valdoie', '2007-04-02', 285, 1900 ,'employe7.png', 3),
(NULL,'Lambert', 'Belfort', '2012-03-01', 345, 2200 ,'employe8.png', 2),
(NULL,'Dupond', 'Besancon', '2011-02-04', 275, 1800 ,'employe9.png', 1),
(NULL,'Durand', 'Vesoul', '2011-02-04', 205, 1200 ,'no_photo.jpg', 1),
(NULL,'Lapierre', 'Valdoie', '2012-07-25', 295, 2000 ,'employe10.png', 1),
(NULL,'Philippe', 'Belfort', '2011-03-21', 345, 2200 ,'employe11.png', 2);
