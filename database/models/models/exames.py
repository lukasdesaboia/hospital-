
from database.connection import conectar

def criar_tabela_exames():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exames (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            valor REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS agendamentos_exames (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cpf_paciente TEXT NOT NULL,
            id_exame INTEGER NOT NULL,
            data TEXT NOT NULL,
            hora TEXT NOT NULL,
            status TEXT DEFAULT 'Agendado',
            FOREIGN KEY (id_exame) REFERENCES exames(id)
        )
    """)

    conn.commit()
    conn.close()


def cadastrar_exame():
    nome = input("Nome do exame: ")
    descricao = input("Descrição: ")
    valor = float(input("Valor: R$ "))

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO exames (nome, descricao, valor)
        VALUES (?, ?, ?)
    """, (nome, descricao, valor))

    conn.commit()
    conn.close()

    print("Exame cadastrado!")


def listar_exames():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM exames")

    for exame in cursor.fetchall():
        print(exame)

    conn.close()


def agendar_exame():
    cpf = input("CPF do paciente: ")
    id_exame = input("ID do exame: ")
    data = input("Data (dd/mm/aaaa): ")
    hora = input("Horário (HH:MM): ")

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT cpf FROM pacientes WHERE cpf = ?", (cpf,)
    )
    if not cursor.fetchone():
        print("Paciente não encontrado!")
        conn.close()
        return

    cursor.execute(
        "SELECT id FROM exames WHERE id = ?", (id_exame,)
    )
    if not cursor.fetchone():
        print("Exame não encontrado!")
        conn.close()
        return

    cursor.execute("""
        SELECT id FROM agendamentos_exames
        WHERE data = ? AND hora = ? AND id_exame = ?
    """, (data, hora, id_exame))

    if cursor.fetchone():
        print("Horário indisponível!")
        conn.close()
        return

    cursor.execute("""
        INSERT INTO agendamentos_exames
        (cpf_paciente, id_exame, data, hora)
        VALUES (?, ?, ?, ?)
    """, (cpf, id_exame, data, hora))

    conn.commit()
    conn.close()

    print("Exame agendado!")
