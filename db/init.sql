CREATE TABLE IF NOT EXISTS puntos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    categoria ENUM('cultural', 'gastronomico', 'natural', 'otros') NOT NULL,
    ubicacion POINT NOT NULL SRID 4326, 
    SPATIAL INDEX(ubicacion)
);

-- Seeding: 5 puntos iniciales de Guatemala
INSERT INTO puntos (nombre, descripcion, categoria, ubicacion) VALUES 
('Tikal', 'Sitio arqueológico Maya', 'cultural', ST_GeomFromText('POINT(17.2220 -89.6234)', 4326)),
('Antigua Guatemala', 'Ciudad colonial histórica', 'cultural', ST_GeomFromText('POINT(14.5573 -90.7332)', 4326)),
('Lago de Atitlán', 'Lago rodeado de volcanes', 'natural', ST_GeomFromText('POINT(14.6907 -91.2025)', 4326)),
('Mercado Central', 'Comida típica y artesanías', 'gastronomico', ST_GeomFromText('POINT(14.6418 -90.5132)', 4326)),
('Semuc Champey', 'Piscinas naturales de piedra caliza', 'natural', ST_GeomFromText('POINT(15.5583 -89.9611)', 4326));