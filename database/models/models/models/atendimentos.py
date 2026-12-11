
from database.connection import conectar

def criar_tabela_atendimentos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS atendimentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cpf_paciente TEXT NOT NULL,
            crm_medico TEXT NOT NULL,
            data TEXT NOT NULL,
            descricao TEXT NOT NULL,
            evolucao TEXT,
            FOREIGN KEY (cpf_paciente) REFERENCES pacientes(cpf)
        )
    """)

    conn.commit()
    conn.close()


def registrar_atendimento():
    cpf = input("CPF do paciente: ")
    crm = input("CRM do médico: ")
    data = input("Data: ")
    descricao = input("Descrição do atendimento: ")
    evolucao = input("Evolução do paciente: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO atendimentos
        (cpf_paciente, crm_medico, data, descricao, evolucao)
        VALUES (?, ?, ?, ?, ?)
    """, (cpf, crm, data, descricao, evolucao))

    conn.commit()
    conn.close()

    print("Atendimento registrado!")


def consultar_historico():
    cpf = input("CPF do paciente: ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT data, descricao, evolucao
        FROM atendimentos
        WHERE cpf_paciente = ?
        ORDER BY id DESC
    """, (cpf,))

    registros = cursor.fetchall()

    for registro in registros:
        print("\nData:", registro[0])
        print("Atendimento:", registro[1])
        print("Evolução:", registro[2])

    conn.close()
