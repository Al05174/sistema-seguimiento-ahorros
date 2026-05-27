CREATE DATABASE IF NOT EXISTS seguimiento_ahorros
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE seguimiento_ahorros;

CREATE TABLE IF NOT EXISTS usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  correo VARCHAR(180) NOT NULL UNIQUE,
  fecha_registro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS metas_ahorro (
  id INT AUTO_INCREMENT PRIMARY KEY,
  usuario_id INT NOT NULL,
  nombre VARCHAR(160) NOT NULL,
  monto_objetivo DECIMAL(12, 2) NOT NULL,
  balance_actual DECIMAL(12, 2) NOT NULL DEFAULT 0.00,
  fecha_inicio DATE NOT NULL,
  fecha_limite DATE NOT NULL,
  CONSTRAINT fk_metas_usuario
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    ON DELETE CASCADE,
  CONSTRAINT chk_meta_monto_objetivo CHECK (monto_objetivo > 0),
  CONSTRAINT chk_meta_balance CHECK (balance_actual >= 0)
);

CREATE TABLE IF NOT EXISTS aportes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  meta_id INT NOT NULL,
  monto DECIMAL(12, 2) NOT NULL,
  fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  descripcion VARCHAR(255),
  CONSTRAINT fk_aportes_meta
    FOREIGN KEY (meta_id) REFERENCES metas_ahorro(id)
    ON DELETE CASCADE,
  CONSTRAINT chk_aporte_monto CHECK (monto > 0)
);

CREATE TABLE IF NOT EXISTS retiros (
  id INT AUTO_INCREMENT PRIMARY KEY,
  meta_id INT NOT NULL,
  monto DECIMAL(12, 2) NOT NULL,
  fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  motivo VARCHAR(255),
  CONSTRAINT fk_retiros_meta
    FOREIGN KEY (meta_id) REFERENCES metas_ahorro(id)
    ON DELETE CASCADE,
  CONSTRAINT chk_retiro_monto CHECK (monto > 0)
);

