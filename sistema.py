from tkinter import *
from tkinter import messagebox

# =========================================
# Sistema de Manutenção de Computadores
# =========================================

# Lista para armazenar clientes
clientes = []

# Lista para armazenar serviços
servicos = []


# =========================================
# CADASTRAR CLIENTE
# =========================================
def cadastrar_cliente():

    nome = entrada_nome.get()
    telefone = entrada_telefone.get()
    cpf = entrada_cpf.get()
    email = entrada_email.get()

    if nome == "" or telefone == "" or cpf == "" or email == "":
        messagebox.showwarning(
            "Erro",
            "Preencha todos os campos!"
        )
        return

    cliente = {
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf,
        "email": email
    }

    clientes.append(cliente)

    messagebox.showinfo(
        "Sucesso",
        "Cliente cadastrado!"
    )

    entrada_nome.delete(0, END)
    entrada_telefone.delete(0, END)
    entrada_cpf.delete(0, END)
    entrada_email.delete(0, END)


# =========================================
# CADASTRAR SERVIÇO
# =========================================
def cadastrar_servico():

    cliente = entrada_cliente.get()
    computador = entrada_computador.get()
    defeito = entrada_defeito.get()

    if cliente == "" or computador == "" or defeito == "":
        messagebox.showwarning(
            "Erro",
            "Preencha todos os campos!"
        )
        return

    servico = {
        "cliente": cliente,
        "computador": computador,
        "defeito": defeito,
        "status": "Em análise"
    }

    servicos.append(servico)

    messagebox.showinfo(
        "Sucesso",
        "Serviço cadastrado!"
    )

    entrada_cliente.delete(0, END)
    entrada_computa dor.delete(0, END)
    entrada_defeito.delete(0, END)


# =========================================
# LISTAR SERVIÇOS
# ===================================
#EM DESENVOLVIMENTO, AGUARDE
#====================================


# =========================================
# ATUALIZAR STATUS
# =========================================
#  PAGINA EM DESENVOLVIMENTO
#=========================================



# =========================================
#         REMOVER SERVIÇO
# ======================================
#       EM DESENVOLVIMENTo
#===========================================


# =========================================
#          JANELA PRINCIPAL
# =========================================
janela = Tk()

janela.title("Sistema de Manutenção")
janela.geometry("800x600") 
janela.configure(bg="#1e1e1e")


# =========================================
#               TITULO
# =========================================
titulo = Label(
    janela,
    text="SISTEMA DE MANUTENÇÃO",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 24, "bold")
)

titulo.pack(pady=10)


# =========================================
#          CADASTRO  DE CLIENTE
# =========================================
Label(
    janela,
    text="Nome do Cliente",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_nome = Entry(janela, width=40)
entrada_nome.pack(pady=5)

Label(
    janela,
    text="Telefone",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_telefone = Entry(janela, width=40)
entrada_telefone.pack(pady=5)

Label(
    janela,
    text="CPF",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_cpf = Entry(janela, width=40)
entrada_cpf.pack(pady=5)

Label(
    janela,
    text="E-mail",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_email = Entry(janela, width=40)
entrada_email.pack(pady=5)

Button(
    janela,
    text="Cadastrar Cliente",
    width=25,
    command=cadastrar_cliente
).pack(pady=10)


# =========================================
#           CADASTRO SERVIÇO
# =========================================

Label(
    janela,
    text="Cliente do Serviço",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_cliente = Entry(janela, width=40)
entrada_cliente.pack(pady=5)

Label(
    janela,
    text="Computador",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_computador = Entry(janela, width=40)
entrada_computador.pack(pady=5)

Label(
    janela,
    text="Defeito",
    bg="#1e1e1e",
    fg="white"
).pack()

entrada_defeito = Entry(janela, width=40)
entrada_defeito.pack(pady=5)

Button(
    janela,
    text="Cadastrar Serviço",
    width=25,
    command=cadastrar_servico
).pack(pady=10)


# =========================================
#          LISTA DE SERVIÇOS
# =========================================
#       PAGINA  EM DESENVOLVIMENTO
#==========================================



# =========================================
#              BOTÕES
# =========================================
#          EM DESWVOLVIMENTO
#==========================================

Label(
    janela,
    text="Restante das funções em desenvolvimento...",
    bg="#1e1e1e",
    fg="gray",
    font=("Arial", 12, "italic")
).pack(pady=30)


# =========================================
# EXECUTAR SISTEMA
# =========================================
janela.mainloop()
