import os
from datetime import datetime
from database import SessionLocal
from models import (
    Cliente, Veiculo, Funcionario, Endereco,
    OcorrenciaEntrega, HistoricoEntregas,
    TipoOcorrencia, StatusOcorrencia, TipoEvento
)

session = SessionLocal()

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def listar(model, campos):
    clear()
    registros = session.query(model).all()

    if not registros:
        print("Nenhum registro encontrado.\n")
        input("Pressione ENTER para continuar...")
        clear()
        return

    print(f"--- LISTA DE {model.__tablename__.upper()} ---\n")

    for r in registros:
        texto = " | ".join(f"{c}: {getattr(r, c)}" for c in campos)
        print(texto)

    print()
    input("Pressione ENTER para continuar...")
    clear()

def remover(model, id_field):
    listar(model, [id_field])

    _id = input(f"ID para remover ({id_field}): ")

    if not _id.isdigit():
        print("ID inválido.\n")
        input("Pressione ENTER para continuar...")
        clear()
        return

    obj = session.query(model).get(int(_id))

    if obj:
        session.delete(obj)
        session.commit()
        print("Removido com sucesso!\n")
    else:
        print("ID não encontrado.\n")

    input("Pressione ENTER para continuar...")
    clear()

def cadastrar_cliente():
    clear()
    print("--- CADASTRAR CLIENTE ---")
    session.add(Cliente(
        Nome=input("Nome: "),
        telefone=input("Telefone: ")
    ))
    session.commit()
    print("Cliente cadastrado!\n")
    input("ENTER para continuar...")
    clear()

def cadastrar_veiculo():
    clear()
    print("--- CADASTRAR VEÍCULO ---")
    session.add(Veiculo(
        placa=input("Placa: "),
        ID_cliente=input("ID do cliente: ")
    ))
    session.commit()
    print("Veículo cadastrado!\n")
    input("ENTER para continuar...")
    clear()

def cadastrar_funcionario():
    clear()
    print("--- CADASTRAR FUNCIONÁRIO ---")
    session.add(Funcionario(
        Nome=input("Nome: "),
        telefone=input("Telefone: "),
        cargo=input("Cargo: ")
    ))
    session.commit()
    print("Funcionário cadastrado!\n")
    input("ENTER para continuar...")
    clear()

def cadastrar_endereco():
    clear()
    print("--- CADASTRAR ENDEREÇO ---")
    session.add(Endereco(
        rua=input("Rua: "),
        numero=input("Número: "),
        cidade=input("Cidade: "),
        estado=input("Estado: "),
        cep=input("CEP: ")
    ))
    session.commit()
    print("Endereço cadastrado!\n")
    input("ENTER para continuar...")
    clear()

def cadastrar_ocorrencia():
    clear()
    print("--- CADASTRAR OCORRÊNCIA ---")

    print("\nTipos disponíveis:")
    for t in TipoOcorrencia:
        print(f"- {t.value}")

    print("\nStatus disponíveis:")
    for s in StatusOcorrencia:
        print(f"- {s.value}")

    session.add(OcorrenciaEntrega(
        codigo_entrega=int(input("Código da entrega: ")),
        nome_cliente=input("Nome do cliente: "),
        tipo_ocorrencia=TipoOcorrencia(input("Tipo: ")),
        status=StatusOcorrencia(input("Status: ")),
        data_registro=datetime.now()
    ))
    session.commit()
    print("Ocorrência cadastrada!\n")
    input("ENTER para continuar...")
    clear()

def cadastrar_historico():
    clear()
    print("--- CADASTRAR HISTÓRICO ---")

    print("\nTipos disponíveis:")
    for t in TipoEvento:
        print(f"- {t.value}")

    session.add(HistoricoEntregas(
        historico_id=int(input("ID histórico: ")),
        entrega_id=int(input("ID entrega: ")),
        tipo_evento=TipoEvento(input("Tipo: ")),
        descricao=input("Descrição: "),
        origem=input("Origem: "),
        data_evento=datetime.now()
    ))
    session.commit()
    print("Histórico cadastrado!\n")
    input("ENTER para continuar...")
    clear()

def submenu_cadastrar():
    clear()
    print("--- CADASTRAR ---")
    print("1 - Cliente")
    print("2 - Veículo")
    print("3 - Funcionário")
    print("4 - Endereço")
    print("5 - Ocorrência")
    print("6 - Histórico de Entrega")
    print("0 - Voltar")

    op = input("Escolha: ")

    if op == "1": cadastrar_cliente()
    elif op == "2": cadastrar_veiculo()
    elif op == "3": cadastrar_funcionario()
    elif op == "4": cadastrar_endereco()
    elif op == "5": cadastrar_ocorrencia()
    elif op == "6": cadastrar_historico()

def submenu_listar():
    clear()
    print("--- LISTAR ---")
    print("1 - Clientes")
    print("2 - Veículos")
    print("3 - Funcionários")
    print("4 - Endereços")
    print("5 - Ocorrências")
    print("6 - Históricos")
    print("0 - Voltar")

    op = input("Escolha: ")

    if op == "1": listar(Cliente, ["ID_cliente", "Nome", "telefone"])
    elif op == "2": listar(Veiculo, ["ID_veículo", "placa", "ID_cliente"])
    elif op == "3": listar(Funcionario, ["ID_Funcionario", "Nome", "cargo"])
    elif op == "4": listar(Endereco, ["endereço_id", "rua", "cidade", "estado"])
    elif op == "5": listar(OcorrenciaEntrega, ["ID", "nome_cliente", "status"])
    elif op == "6": listar(HistoricoEntregas, ["historico_id", "entrega_id", "tipo_evento"])

def submenu_remover():
    clear()
    print("--- REMOVER ---")
    print("1 - Cliente")
    print("2 - Veículo")
    print("3 - Funcionário")
    print("4 - Endereço")
    print("5 - Ocorrência")
    print("6 - Histórico")
    print("0 - Voltar")

    op = input("Escolha: ")

    if op == "1": remover(Cliente, "ID_cliente")
    elif op == "2": remover(Veiculo, "ID_veículo")
    elif op == "3": remover(Funcionario, "ID_Funcionario")
    elif op == "4": remover(Endereco, "endereço_id")
    elif op == "5": remover(OcorrenciaEntrega, "ID")
    elif op == "6": remover(HistoricoEntregas, "historico_id")

def menu():
    while True:
        clear()
        print("==============================")
        print("      SISTEMA LOGÍSTICO")
        print("==============================")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Remover")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            submenu_cadastrar()
        elif op == "2":
            submenu_listar()
        elif op == "3":
            submenu_remover()
        elif op == "0":
            session.close()
            clear()
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida!")
            input("ENTER para continuar...")
            clear()

if __name__ == "__main__":
    menu()
