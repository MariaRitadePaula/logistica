from sqlalchemy import (
    Column, Integer, String, ForeignKey, DateTime, Text, Enum, BigInteger
)
from sqlalchemy.orm import declarative_base, relationship
import enum

Base = declarative_base()

# -----------------------------
# ENUMS
# -----------------------------

class TipoEvento(enum.Enum):
    Movimentação = "Movimentação"
    Tentativa = "Tentativa"
    Ocorrencia = "Ocorrencia"
    Atualização = "Atualização"

class TipoOcorrencia(enum.Enum):
    Atraso = "Atraso"
    Avaria = "Avaria"
    DestinatarioAusente = "Destinatário ausente"
    EnderecoIncorreto = "Endereço incorreto"

class StatusOcorrencia(enum.Enum):
    Aberta = "Aberta"
    EmAnalise = "Em análise"
    Resolvida = "Resolvida"


# -----------------------------
# TABELA CLIENTE
# -----------------------------
class Cliente(Base):
    __tablename__ = "cliente"

    ID_cliente = Column(Integer, primary_key=True, autoincrement=True)
    Nome = Column(String(100))
    telefone = Column(String(15))

    # relacionamento com veículos
    veiculos = relationship("Veiculo", back_populates="cliente")


# -----------------------------
# TABELA ENDEREÇO
# -----------------------------
class Endereco(Base):
    __tablename__ = "endereço"

    endereço_id = Column(Integer, primary_key=True, autoincrement=True)
    rua = Column(String(100), nullable=False)
    numero = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)
    estado = Column(String(100), nullable=False)
    cep = Column(String(100), nullable=False)


# -----------------------------
# TABELA FUNCIONARIO
# -----------------------------
class Funcionario(Base):
    __tablename__ = "funcionario"

    ID_Funcionario = Column(Integer, primary_key=True, autoincrement=True)
    Nome = Column(String(100))
    telefone = Column(String(15))
    cargo = Column(String(15))


# -----------------------------
# TABELA HISTÓRICO DE ENTREGAS
# -----------------------------
class HistoricoEntregas(Base):
    __tablename__ = "historico_entregas"

    historico_id = Column(BigInteger, primary_key=True)
    entrega_id = Column(BigInteger, nullable=False)
    tipo_evento = Column(Enum(TipoEvento))
    descricao = Column(Text)
    origem = Column(String(100))
    data_evento = Column(DateTime)


# -----------------------------
# TABELA OCORRÊNCIA ENTREGA
# -----------------------------
class OcorrenciaEntrega(Base):
    __tablename__ = "ocorrenciaentrega"

    ID = Column(Integer, primary_key=True, autoincrement=True)
    codigo_entrega = Column(Integer)
    nome_cliente = Column(String(100))
    tipo_ocorrencia = Column(Enum(TipoOcorrencia))
    data_registro = Column(DateTime, nullable=False)
    status = Column(Enum(StatusOcorrencia))


# -----------------------------
# TABELA VEÍCULOS
# -----------------------------
class Veiculo(Base):
    __tablename__ = "veículos"

    ID_veículo = Column(Integer, primary_key=True, autoincrement=True)
    placa = Column(String(100), unique=True, nullable=False)
    ID_cliente = Column(Integer, ForeignKey("cliente.ID_cliente"))

    # relacionamento
    cliente = relationship("Cliente", back_populates="veiculos")
