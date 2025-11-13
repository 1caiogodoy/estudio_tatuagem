CREATE DATABASE bd_estudioTatuagem;
USE bd_estudioTatuagem;

CREATE TABLE tb_clientes (
  cpf_cliente VARCHAR(11) PRIMARY KEY,
  nome VARCHAR(100),
  telefone VARCHAR(20),
  email VARCHAR(100)
);

CREATE TABLE tb_tatuadores (
  matricula_tatuador INT PRIMARY KEY,
  nome VARCHAR(100),
  especialidade VARCHAR(100)
);

CREATE TABLE tb_agendamentos (
  id_agendamento INT AUTO_INCREMENT PRIMARY KEY,
  cpf_cliente VARCHAR(11),
  matricula_tatuador INT,
  data DATE,
  horario TIME,
  descricao TEXT,
  FOREIGN KEY (cpf_cliente) REFERENCES tb_clientes(cpf_cliente),
  FOREIGN KEY (matricula_tatuador) REFERENCES tb_tatuadores(matricula_tatuador)
);
select * from tb_clientes;
select * from tb_tatuadores;
select * from tb_agendamentos;



