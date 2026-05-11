-- Ejecutar tras realizar las migraciones correspondientes

-- Insertamos todas las marcas de la tienda
INSERT INTO products_brand (id,name) VALUES
(1,'Domyos'),
(2,'Tunturi'),
(3,'Kraftboost'),
(4,'Corength'),
(5,'Maniak'),
(6,'E-series');


-- Insertamos todas las categorias de la tienda
INSERT INTO products_category (id, name, image) VALUES
(1,'Barras', 'images/productos/barras/barra_exagonal.webp'),
(2,'Bancos', 'images/productos/bancos/banco_multifuncion_domyos.webp'),
(3,'Discos', 'images/productos/discos/disco_20kg_domyos.webp'),
(4,'Mancuernas', 'images/productos/mancuernas/mancuerna_50kg_maniak.webp'),
(5,'Accesorios', 'images/productos/accesorios/cinturon_lastre_corength.webp'),
(6,'Bandas', 'images/productos/bandas elasticas/banda_60kg.webp'),
(7,'Kettlebells', 'images/productos/kettlebells/kettlebell_32kg_tunturi.webp'),
(8,'Estructuras', 'images/productos/estructuras/paralelas_kraftboost.webp');


-- Barras (categoria 1, todos marca domyos)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Agarre Abierto Neutro Domyos', 50, 24.99, 1, 1, 'Agarre abierto neutro de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_abierto_neutro.webp', true, 0, NOW()),
('Agarre con Cuerda Domyos', 50, 9.99, 1, 1, 'Agarre con cuerda. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_con_cuerda.webp', true, 0, NOW()),
('Agarre Estrecho Metal Domyos', 50, 19.99, 1, 1, 'Agarre estrecho de metal. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_estrecho_metal.webp', true, 0, NOW()),
('Agarre Gironda Domyos', 50, 19.99, 1, 1, 'Agarre gironda de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_gironda.webp', true, 0, NOW()),
('Agarre Medio Neutro Domyos', 50, 39.99, 1, 1, 'Agarre medio neutro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_medio_neutro.webp', true, 0, NOW()),
('Agarre Unilateral Metálico Domyos', 50, 4.99, 1, 1, 'Agarre unilateral metálico. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/agarre_unilateral_metalico.webp', true, 0, NOW()),
('Barra 10kg Exagonal Domyos', 50, 29.99, 1, 1, 'Barra exagonal de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/barra_exagonal.webp', true, 0, NOW()),
('Barra 20kg Olímpica Domyos', 50, 69.99, 1, 1, 'Barra Olímpica de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/barra_olimpica.webp', true, 0, NOW()),
('Barra 2kg para Mancuernas Domyos', 50, 9.99, 1, 1, 'Barra para mancuernas de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/barra_para_mancuernas.webp', true, 0, NOW()),
('Barra 8kg Z Domyos', 50, 29.99, 1, 1, 'Barra Z de hierro. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/barras/barra_z.webp', true, 0, NOW());


-- Bancos (categoria 2)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Banco Plano con Soportes Tunturi', 50, 99.99, 2, 2, 'Banco plano con soportes. Ideal para press de banca. Distribuido por la marca Tunturi.', 'images/productos/bancos/banco_con_soportes_tunturi.webp', true, 0, NOW()),
('Banco Inclinado Domyos', 50, 149.99, 2, 1, 'Banco inclinado. Ideal para press de banca inclinado. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/bancos/banco_inclinado_domyos.webp', true, 0, NOW()),
('Banco Inclinado Tunturi', 50, 99.99, 2, 2, 'Banco inclinado. Ideal para press de banca inclinado. Distribuido por la marca Tunturi.', 'images/productos/bancos/banco_inclinado_tunturi.webp', true, 0, NOW()),
('Banco Plano E-Series', 50, 199.99, 2, 6, 'Banco plano con soportes. Ideal para press de banca. Distribuido por la marca E-Series.', 'images/productos/bancos/banco_plano_e-series.webp', true, 0, NOW());


-- Discos (categoria 3)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Disco 1.25kg Goma Domyos', 50, 9.99, 3, 1, 'Disco de goma de 1.25 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_1.25kg_goma_domyos.webp', true, 0, NOW()),
('Disco 2.5kg Goma Domyos', 50, 14.99, 3, 1, 'Disco de goma de 2.5 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_2.5kg_goma_domyos.webp', true, 0, NOW()),
('Disco 5kg Goma Domyos', 50, 19.99, 3, 1, 'Disco de goma de 5 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_5kg_goma_domyos.webp', true, 0, NOW()),
('Disco 10kg Goma Domyos', 50, 24.99, 3, 1, 'Disco de goma de 10 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_10kg_goma_domyos.webp', true, 0, NOW()),
('Disco 20kg Goma Domyos', 50, 29.99, 3, 1, 'Disco de goma de 20 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_20kg_goma_domyos.webp', true, 0, NOW()),

('Disco 1kg Hierro Domyos', 50, 2.99, 3, 1, 'Disco de hierro de 1 kilogramo. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_1kg_domyos.webp', true, 0, NOW()),
('Disco 2kg Hierro Domyos', 50, 4.99, 3, 1, 'Disco de hierro de 2 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_2kg_domyos.webp', true, 0, NOW()),
('Disco 5kg Hierro Domyos', 50, 9.99, 3, 1, 'Disco de hierro de 5 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_5kg_domyos.webp', true, 0, NOW()),
('Disco 10kg Hierro Domyos', 50, 15.99, 3, 1, 'Disco de hierro de 10 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_10kg_domyos.webp', true, 0, NOW()),
('Disco 20kg Hierro Domyos', 50, 15.99, 3, 1, 'Disco de hierro de 20 kilogramos. Ideal para el entreno. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/discos/disco_20kg_domyos.webp', true, 0, NOW()),



('Disco 5kg Maniak', 50, 14.99, 3, 5, 'Disco de acero de 5 kilogramos. Ideal para el entreno. Distribuido por la marca Maniak.', 'images/productos/discos/disco_5kg_maniak.webp', true, 0, NOW()),
('Disco 10kg Maniak', 50, 19.99, 3, 5, 'Disco de acero de 10 kilogramos. Ideal para el entreno. Distribuido por la marca Maniak.', 'images/productos/discos/disco_10kg_maniak.webp', true, 0, NOW()),
('Disco 15kg Maniak', 50, 24.99, 3, 5, 'Disco de acero de 15 kilogramos. Ideal para el entreno. Distribuido por la marca Maniak.', 'images/productos/discos/disco_15kg_maniak.webp', true, 0, NOW()),
('Disco 20kg Maniak', 50, 34.99, 3, 5, 'Disco de acero de 20 kilogramos. Ideal para el entreno. Distribuido por la marca Maniak.', 'images/productos/discos/disco_20kg_maniak.webp', true, 0, NOW());






-- Mancuernas (categoria 4)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES

('Mancuerna 1kg Tunturi', 50, 0.99, 4, 2, 'Mancuerna de 1 kilogramo. Ideal para el entrenamiento casual. Distribuido por la marca Tunturi.', 'images/productos/mancuernas/mancuerna_1kg_tunturi.webp', true, 0, NOW()),
('Mancuerna 2kg Tunturi', 50, 1.99, 4, 2, 'Mancuerna de 2 kilogramos. Ideal para el entrenamiento casual. Distribuido por la marca Tunturi.', 'images/productos/mancuernas/mancuerna_2kg_tunturi.webp', true, 0, NOW()),
('Mancuerna 3kg Tunturi', 50, 2.99, 4, 2, 'Mancuerna de 3 kilogramos. Ideal para el entrenamiento casual. Distribuido por la marca Tunturi.', 'images/productos/mancuernas/mancuerna_3kg_tunturi.webp', true, 0, NOW()),
('Mancuerna 4kg Tunturi', 50, 3.99, 4, 2, 'Mancuerna de 4 kilogramos. Ideal para el entrenamiento casual. Distribuido por la marca Tunturi.', 'images/productos/mancuernas/mancuerna_4kg_tunturi.webp', true, 0, NOW()),
('Mancuerna 5kg Tunturi', 50, 4.99, 4, 2, 'Mancuerna de 5 kilogramos. Ideal para el entrenamiento casual. Distribuido por la marca Tunturi.', 'images/productos/mancuernas/mancuerna_5kg_tunturi.webp', true, 0, NOW()),



('Mancuerna 2.5kg Corength', 50, 4.99, 4, 4, 'Mancuerna de 2.5 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_2.5kg_corength.webp', true, 0, NOW()),
('Mancuerna 5kg Corength', 50, 9.99, 4, 4, 'Mancuerna de 5 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_5kg_corength.webp', true, 0, NOW()),
('Mancuerna 7.5kg Corength', 50, 14.99, 4, 4, 'Mancuerna de 7.5 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_7.5kg_corength.webp', true, 0, NOW()),
('Mancuerna 10kg Corength', 50, 19.99, 4, 4, 'Mancuerna de 10 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_10kg_corength.webp', true, 0, NOW()),
('Mancuerna 12.5kg Corength', 50, 24.99, 4, 4, 'Mancuerna de 12 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_12.5kg_corength.webp', true, 0, NOW()),
('Mancuerna 15kg Corength', 50, 29.99, 4, 4, 'Mancuerna de 15 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_15kg_corength.webp', true, 0, NOW()),
('Mancuerna 17.5kg Corength', 50, 34.99, 4, 4, 'Mancuerna de 17.5 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_17.5kg_corength.webp', true, 0, NOW()),
('Mancuerna 20kg Corength', 50, 39.99, 4, 4, 'Mancuerna de 20 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_20kg_corength.webp', true, 0, NOW()),
('Mancuerna 22.5kg Corength', 50, 44.99, 4, 4, 'Mancuerna de 22.5 kilogramos. Ideal para el entrenamiento serio. Distribuido por la marca Corength.', 'images/productos/mancuernas/mancuerna_22.5kg_corength.webp', true, 0, NOW()),

('Mancuerna 5kg Maniak', 50, 24.99, 4, 5, 'Mancuerna de 5 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_5kg_maniak.webp', true, 0, NOW()),
('Mancuerna 10kg Maniak', 50, 29.99, 4, 5, 'Mancuerna de 10 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_10kg_maniak.webp', true, 0, NOW()),
('Mancuerna 15kg Maniak', 50, 34.99, 4, 5, 'Mancuerna de 15 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_15kg_maniak.webp', true, 0, NOW()),
('Mancuerna 20kg Maniak', 50, 39.99, 4, 5, 'Mancuerna de 20 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_20kg_maniak.webp', true, 0, NOW()),
('Mancuerna 25kg Maniak', 50, 49.99, 4, 5, 'Mancuerna de 25 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_25kg_maniak.webp', true, 0, NOW()),
('Mancuerna 30kg Maniak', 50, 69.99, 4, 5, 'Mancuerna de 30 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_30kg_maniak.webp', true, 0, NOW()),
('Mancuerna 35kg Maniak', 50, 109.99, 4, 5, 'Mancuerna de 35 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_35kg_maniak.webp', true, 0, NOW()),
('Mancuerna 40kg Maniak', 50, 124.99, 4, 5, 'Mancuerna de 40 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_40kg_maniak.webp', true, 0, NOW()),
('Mancuerna 50kg Maniak', 50, 199.99, 4, 5, 'Mancuerna de 50 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_50kg_maniak.webp', true, 0, NOW());





-- Accesorios (categoria 5)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Cinturón Lastre Accesorio Corength', 50, 19.99, 5, 4, 'Cinturón de Lastre. Ideal para entrenar con peso lastrado. Distribuido por la marca Corength.', 'images/productos/accesorios/cinturon_lastre_corength.webp', true, 0, NOW()),
('Cinturón Lumbar Accesorio Corength', 50, 19.99, 5, 4, 'Cinturón Lumbar. Ideal para entrenar seguro y evitar lesiones lumbares y abdominales. Distribuido por la marca Corength.', 'images/productos/accesorios/cinturon_lumbar_corength.webp', true, 0, NOW()),
('Coderas Accesorio Corength', 50, 9.99, 5, 4, 'Coderas. Ideal para entrenar y evitar lesiones en los codos. Distribuido por la marca Corength.', 'images/productos/accesorios/coderas_corength.webp', true, 0, NOW()),
('Rodilleras Accesorio Corength', 50, 9.99, 5, 4, 'Cinturón de Lastre. Ideal para entrenar con peso lastrado. Distribuido por la marca Corength.', 'images/productos/accesorios/rodilleras_corength.webp', true, 0, NOW()),
('Straps Accesorio Tunturi', 50, 4.99, 5, 2, 'Straps. Ideal para que el agarre no limiten el entrenamiento. Distribuido por la marca Tunturi.', 'images/productos/accesorios/straps_tunturi.webp', true, 0, NOW()),
('Topes Accesorio Domyos', 50, 0.99, 5, 1, 'Topes. Ideales para evitar que los discos se salgan de la barra al entrenar. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/accesorios/topes_domyos.webp', true, 0, NOW());

-- Bandas Elásticas (categoria 6)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Banda 5kg Corength', 50, 4.99, 6, 4, 'Banda elástica de 5 kilogramos. Ideal para el calentamiento. Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_5kg.webp', true, 0, NOW()),
('Banda 15kg Corength', 50, 9.99, 6, 4, 'Banda elástica de 15 kilogramos. Ideal para entrenamientos dinámicos y calentamiento. Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_15kg.webp', true, 0, NOW()),
('Banda 25kg Corength', 50, 14.99, 6, 4, 'Banda elástica de 25 kilogramos. Ideal para entrenamientos dinámicos y calentamiento. Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_25kg.webp', true, 0, NOW()),
('Banda 35kg Corength', 50, 19.99, 6, 4, 'Banda elástica de 35 kilogramos. Ideal para entrenamientos dinámicos y de fuerza. Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_35kg.webp', true, 0, NOW()),
('Banda 45kg Corength', 50, 24.99, 6, 4, 'Banda elástica de 45 kilogramos. Ideal para entrenamientos dinámicos y de fuerza. Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_45kg.webp', true, 0, NOW());




-- Kettlebells (categoria 7)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Kettlebell 6kg Domyos', 50, 4.99, 7, 1, 'Kettlebell de 6 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_6kg_domyos.webp', true, 0, NOW()),
('Kettlebell 8kg Domyos', 50, 9.99, 7, 1, 'Kettlebell de 8 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_8kg_domyos.webp', true, 0, NOW()),
('Kettlebell 12kg Domyos', 50, 14.99, 7, 1, 'Kettlebell de 12 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_12kg_domyos.webp', true, 0, NOW()),
('Kettlebell 16kg Domyos', 50, 19.99, 7, 1, 'Kettlebell de 16 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_16kg_domyos.webp', true, 0, NOW()),
('Kettlebell 20kg Domyos', 50, 34.99, 7, 1, 'Kettlebell de 20 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_20kg_domyos.webp', true, 0, NOW()),
('Kettlebell 24kg Domyos', 50, 44.99, 7, 1, 'Kettlebell de 24 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_24kg_domyos.webp', true, 0, NOW()),
('Kettlebell 32kg Domyos', 50, 64.99, 7, 1, 'Kettlebell de 32 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Domyos.', 'images/productos/kettlebells/kettlebell_32kg_domyos.webp', true, 0, NOW()),

('Kettlebell 6kg Tunturi', 50, 4.99, 7, 2, 'Kettlebell de 6 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_6kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 8kg Tunturi', 50, 6.99, 7, 2, 'Kettlebell de 8 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_8kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 10kg Tunturi', 50, 9.99, 7, 2, 'Kettlebell de 10 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_10kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 12kg Tunturi', 50, 14.99, 7, 2, 'Kettlebell de 12 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_12kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 16kg Tunturi', 50, 19.99, 7, 2, 'Kettlebell de 16 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_16kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 20kg Tunturi', 50, 24.99, 7, 2, 'Kettlebell de 20 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_20kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 24kg Tunturi', 50, 29.99, 7, 2, 'Kettlebell de 24 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_24kg_tunturi.webp', true, 0, NOW()),
('Kettlebell 32kg Tunturi', 50, 39.99, 7, 2, 'Kettlebell de 32 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_32kg_tunturi.webp', true, 0, NOW());



-- Estructuras (categoria 8)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Barra Dominadas Estructura Kraftboost', 50, 99.99, 8, 3, 'Barra de dominadas. Ideal para hacer dominadas y muscle ups. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/barra_dominadas_kraftboost.webp', true, 0, NOW()),
('Máquina Poleas Estructura Kraftboost', 50, 299.99, 8, 3, 'Máquina de poleas. Ideal para hacer ejercicios aislados en polea. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/maquina_poleas_kraftboost.webp', true, 0, NOW()),
('Multiestación Estructura Kraftboost', 50, 149.99, 8, 3, 'Multiestación. Ideal para realizar todo tipo de ejercicios aislados en polea. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/multiestacion_kraftboost.webp', true, 0, NOW()),
('Multipower Estructura Kraftboost', 50, 344.99, 8, 3, 'Multipower. Ideal para hacer ejericios asistidos con barra multipower. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/multipower_kraftboost.webp', true, 0, NOW()),
('Paralelas Estructura Kraftboost', 50, 99.99, 8, 3, 'Paralelas. Ideal para hacer fondos y presses invertidos. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/paralelas_kraftboost.webp', true, 0, NOW());



-- Productos nuevos (Apareceran en la sección de productos nuevos del inicio)
INSERT INTO products_product (name, stock, price, category_id, brand_id, description, image, active, sales, created_at)
VALUES
('Banco Multifunción Domyos', 50, 174.99, 2, 1, 'Banco con multifunción. Ideal para todo tipo de ejercicios en banco o sentado. Fabricado en la fabrica de
Oxylane, distribuido por la marca Domyos.', 'images/productos/bancos/banco_multifuncion_domyos.webp', true, 0, NOW()),
('Torre Paralelas y Dominadas Estructura Kraftboost', 50, 149.99, 8, 3, 'Torre de paralelas y dominadas. Ideal para hacer dominadas, muscle ups, fondos y demás ejercicios. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/torre_paralelas_dominadas_kraftboost.webp', true, 0, NOW()),
('Kettlebell 28kg Tunturi', 50, 34.99, 7, 2, 'Kettlebell de 28 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Tunturi.', 'images/productos/kettlebells/kettlebell_28kg_tunturi.webp', true, 0, NOW()),
('Topes Rojos Accesorio Kraftboost', 50, 4.99, 5, 3, 'Topes rojos. Ideales para evitar que los discos se salgan de la barra al entrenar. Distribuido por la marca Kraft Boost.', 'images/productos/accesorios/topes_rojos_kraftboost.webp', true, 0, NOW()),
('Mancuerna 45kg Maniak', 50, 174.99, 4, 5, 'Mancuerna de 45 kilogramos. Ideal para el entrenamiento profesional. Distribuido por la marca Maniak.', 'images/productos/mancuernas/mancuerna_45kg_maniak.webp', true, 0, NOW()),
('Kettlebell Gorilla 40kg Kraftboost', 50, 99.99, 7, 3, 'Kettlebell de 40 kilogramos. Ideal para entrenamientos funcionales o CrossFit. Distribuido por la marca Kraft Boost.', 'images/productos/kettlebells/kettlebell_gorilla_40kg_kraftboost.webp', true, 0, NOW()),
('Megatron Estructura Kraftboost', 50, 399.99, 8, 3, 'Megatron. Ideal para realizar todo tipo de ejercicios aislados en polea. Distribuido por la marca Kraft Boost.', 'images/productos/estructuras/megatron_kraftboost.webp', true, 0, NOW()),
('Banda 60kg Corength', 50, 29.99, 6, 4, 'Banda elástica de 60 kilogramos. Ideal para entrenamientos dinámicos y de fuerza . Distribuido por la marca Corength.', 'images/productos/bandas elasticas/banda_60kg.webp', true, 0, NOW());


-- El correo inicial es centrokal29@gmail.com
-- La contraseña inicial es 123456789aA$ 
INSERT INTO accounts_user (
    password,
    last_login,
    is_superuser,
    email,
    username,
    first_name,
    last_name,
    is_staff,
    is_active,
    date_joined,
    role,
    address,
    city,
    postal_code,
    recuperation_token,
    door,
    phone,
    province
)
VALUES (
    'pbkdf2_sha256$1000000$0G83JLexMJH8JLh1pNfd8K$eBjhwFqnjTRclcwb3/mu0dIF/pBuND8vITguDG0R7Y4=',
    NULL,
    FALSE,
    'centrokal29@gmail.com',
    'superadmin1',
    'Super',
    'Admin',
    FALSE,
    TRUE,
    NOW(),
    'superadmin',
    '',
    '',
    NULL,
    '',
    NULL,
    NULL,
    ''
);


