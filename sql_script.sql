
CREATE DATABASE bd_py_mysql;
use bd_py_mysql;

-- crear la tabla de usuarios id,username,name,password
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL
);


-- insertar un usuario
INSERT INTO users (id, username, name, password) VALUES (10, 'usuario_pruebax@gmail.com', 'Usuario Pruebaxx', 'test_123');

-- actualizar el usuario nombre y clave 
UPDATE users SET name = 'Nuevo NombreFFF', password = 'nueva_clave' WHERE id = 10;

UPDATE users 
SET name = 'Otro Nombre' 
WHERE id = 10;

-- consulta
select * from users;

--Almacenado 
DELIMITER //

CREATE PROCEDURE sp_create_user(
    IN p_username VARCHAR(255),
    IN p_name VARCHAR(255),
    IN p_password VARCHAR(255)
)
BEGIN
    INSERT INTO users (username, name, password)
    VALUES (p_username, p_name, p_password);
END //

DELIMITER ;


--ejecutar 
CALL sp_create_user('correonuevodelbien@test.com', 'JuanJuanJuan', 'correonJuan123456');