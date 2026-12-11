
from models.pacientes import cadastrar_paciente, listar_pacientes
from models.medicos import cadastrar_medico, listar_medicos
from models.consultas import agendar_consulta, listar_consultas
from models.prontuarios import adicionar_prontuario

from models.exames import (
    criar_tabela_exames,
    cadastrar_exame,
    listar_exames,
    agendar_exame
)

from models.atendimentos import (
    criar_tabela_atendimentos,
    registrar_atendimento,
    consultar_historico
)

from utils.relatorios import relatorio_mensal


def menu():

    # Criar as tabelas necessárias
    criar_tabela_exames()
    criar_tabela_atendimentos()

    while True:
        print("""
========== CLÍNICA VIDA+ ==========

1 - Cadastrar paciente
2 - Listar pacientes
3 - Cadastrar médico
4 - Listar médicos
5 - Agendar consulta
6 - Listar consultas
7 - Atualizar prontuário
8 - Cadastrar exame
9 - Listar exames
10 - Agendar exame
11 - Registrar atendimento
12 - Consultar histórico do paciente
13 - Relatório mensal
14 - Sair

===================================
""")

        op = input("Escolha uma opção: ")

        if op == "1":
            cadastrar_paciente()

        elif op == "2":
            listar_pacientes()

        elif op == "3":
            cadastrar_medico()

        elif op == "4":
            listar_medicos()

        elif op == "5":
            agendar_consulta()

        elif op == "6":
            listar_consultas()

        elif op == "7":
            adicionar_prontuario()

        elif op == "8":
            cadastrar_exame()

        elif op == "9":
            listar_exames()

        elif op == "10":
            agendar_exame()

        elif op == "11":
            registrar_atendimento()

        elif op == "12":
            consultar_historico()

        elif op == "13":
            relatorio_mensal()

        elif op == "14":
            print("Encerrando o sistema Clínica Vida+...")
            break

        else:
            print("Opção inválida! Tente novamente.")
