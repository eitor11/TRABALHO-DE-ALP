from tkinter import *
from tkinter import messagebox


# Sistema de Manutenção de Computadores


# salvar cliente 
clientes = []

# salvar serviços
servicos = []


# cadastro de cliente
def cadastrar_cliente():
    nome = entrada_nome.get()
    telefone = entrada_telefone.get()
    cpf = entrada_cpf.get()
    email = entrada_email.get()

    if nome == "" or telefone == "" or cpf == "" or email == "":
        messagebox.showwarning("Erro", "Preencha todos os campos do cliente!")
        return

    cliente = {
        "nome": nome,
        "telefone": telefone,
        "cpf": cpf,
        "email": email
    }

    clientes.append(cliente)
    messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")

    # Limpa os campos após salvar
    entrada_nome.delete(0, END)
    entrada_telefone.delete(0, END)
    entrada_cpf.delete(0, END)
    entrada_email.delete(0, END)


# cadastro de serviço 
def cadastrar_servico():
    cliente = entrada_cliente.get()
    computador = entrada_computador.get()
    defeito = entrada_defeito.get()

    if cliente == "" or computador == "" or defeito == "":
        messagebox.showwarning("Erro", "Preencha todos os campos do serviço!")
        return

    servico = {
        "cliente": cliente,
        "computador": computador,
        "defeito": defeito,
        "status": "Em análise"
    }

    servicos.append(servico)
    messagebox.showinfo("Sucesso", "Serviço cadastrado com sucesso!")

    # Limpa os campos 
    entrada_cliente.delete(0, END)
    entrada_computador.delete(0, END)
    entrada_defeito.delete(0, END)

    # atualizar a lista na tela
    atualizar_lista()


# lista de serviços 

def atualizar_lista():
    # Limpa a lista atual na tela
    lista_servicos.delete(0, END)

    # adiciona serviços na tela
    for i, servico in enumerate(servicos):
        texto = f"[{i + 1}] Cliente: {servico['cliente']} | PC: {servico['computador']} | Defeito: {servico['defeito']} | Status: {servico['status']}"
        lista_servicos.insert(END, texto)



# status 
def atualizar_status():
    try:
        # Pega a linha que o usuário clicou na lista
        indice = lista_servicos.curselection()[0]
        
        # Altera o status no dicionário
        servicos[indice]["status"] = "Pronto"
        
        # Atualiza o visual
        atualizar_lista()
        messagebox.showinfo("Sucesso", "Status do serviço atualizado para 'Pronto'!")
    except:
        messagebox.showwarning("Erro", "Por favor, clique em um serviço na lista primeiro!")



# excluir serviço 
=
def remover_servico():
    try:
        # Pega a linha que o usuário clicou na lista
        indice = lista_servicos.curselection()[0]
        
        # Remove o item da lista principal
        servicos.pop(indice)
        
        # Atualiza o visual
        atualizar_lista()
        messagebox.showinfo("Sucesso", "Serviço removido com sucesso!")
    except:
        messagebox.showwarning("Erro", "Por favor, clique em um serviço na lista primeiro!")



# janela principal
janela = Tk()
janela.title("Sistema de Manutenção")
janela.geometry("800x850") # Aumentei um pouco a altura para caber a lista
janela.configure(bg="#1e1e1e")

# titulo
titulo = Label(janela, text="SISTEMA DE MANUTENÇÃO", bg="#1e1e1e", fg="white", font=("Arial", 20, "bold"))
titulo.pack(pady=10)

# cadastrar cliente 
Label(janela, text="--- CADASTRAR CLIENTE ---", bg="#1e1e1e", fg="#4CAF50", font=("Arial", 10, "bold")).pack(pady=5)

Label(janela, text="Nome do Cliente", bg="#1e1e1e", fg="white").pack()
entrada_nome = Entry(janela, width=40)
entrada_nome.pack()

Label(janela, text="Telefone", bg="#1e1e1e", fg="white").pack()
entrada_telefone = Entry(janela, width=40)
entrada_telefone.pack()

Label(janela, text="CPF", bg="#1e1e1e", fg="white").pack()
entrada_cpf = Entry(janela, width=40)
entrada_cpf.pack()

Label(janela, text="E-mail", bg="#1e1e1e", fg="white").pack()
entrada_email = Entry(janela, width=40)
entrada_email.pack()

Button(janela, text="Salvar Cliente", width=25, command=cadastrar_cliente).pack(pady=10)

# cadastrar serviço 
Label(janela, text="--- CADASTRAR SERVIÇO ---", bg="#1e1e1e", fg="#2196F3", font=("Arial", 10, "bold")).pack(pady=5)

Label(janela, text="Nome do Cliente (Dono)", bg="#1e1e1e", fg="white").pack()
entrada_cliente = Entry(janela, width=40)
entrada_cliente.pack()

Label(janela, text="Modelo do Computador", bg="#1e1e1e", fg="white").pack()
entrada_computador = Entry(janela, width=40)
entrada_computador.pack()

Label(janela, text="Qual o defeito?", bg="#1e1e1e", fg="white").pack()
entrada_defeito = Entry(janela, width=40)
entrada_defeito.pack()

Button(janela, text="Salvar Serviço", width=25, command=cadastrar_servico).pack(pady=10)

# --- ÁREA DA LISTA DE SERVIÇOS ---
Label(janela, text="--- SERVIÇOS CADASTRADOS ---", bg="#1e1e1e", fg="#FFC107", font=("Arial", 10, "bold")).pack(pady=5)

# Caixa onde os textos vão aparecer
lista_servicos = Listbox(janela, width=100, height=8, font=("Arial", 9))
lista_servicos.pack(pady=5)

# --- BOTÕES DE AÇÃO DA LISTA ---
Button(janela, text="✔ Marcar como 'Pronto'", width=25, command=atualizar_status).pack(pady=2)
Button(janela, text="🗑 Remover Serviço", width=25, command=remover_servico).pack(pady=2)

# Botão de sair
Button(janela, text="Sair do Sistema", width=25, bg="#d32f2f", fg="white", command=janela.destroy).pack(pady=15)

janela.mainloop()

# adicionei a lista de serviços, atualização de status e remoção de serviço #
