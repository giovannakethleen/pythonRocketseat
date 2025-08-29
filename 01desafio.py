"""
- A aplicação deve iniciar mostrando uma lista de opções do que 
é possível fazer com o app e permitir que o usuário digite uma escolha 
para iniciar a aplicação.
- Deve ser possível adicionar um contato
    - O contato pode ter os dados:
    - Nome
    - Telefone
    - Email
    - Favorito (está opção é para poder marcar um contato como favorito)
- Deve ser possível visualizar a lista de contatos cadastrados
- Deve ser possível editar um contato
- Deve ser possível marcar/desmarcar um contato como favorito
- Deve ser possível ver uma lista de contatos favoritos
- Deve ser possível apagar um contato
"""
contatos = []

def adicionarContato():
    nome = input("nome: ")
    telefone = input("telefone: ")
    email = input("email: ")
    favorito = input("favoritar contato? (s/n): ").lower() == 's'
    print(f"O contato {nome} foi adicionado com sucesso!")
    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }
    contatos.append(contato)
    return

# def listarContatos():
#    print("\nLista de Contatos")
#    print(contatos)
#    return

def listarContatos():
    print("\nLista de Contatos")
    if not contatos:
        print("Nenhum contato cadastrado.")
        return
    
    for indice, contato in enumerate(contatos, start=1):
      fav = "★" if contato["favorito"] else ""   
      print(f"{indice}. [{fav}] {contato['nome']} - Tel: {contato['telefone']} - Email: {contato['email']}")


def editarContato():
    telefoneBusca = input("Digite o telefone do contato que deseja editar: ")
    encontrado = None

    for contato in contatos:
        if contato["telefone"] == telefoneBusca:
            encontrado = contato
            break

    if not encontrado:
        print("Contato não encontrado.")
        return

    print(f"\nContato encontrado: {encontrado['nome']} - Tel: {encontrado['telefone']} - Email: {encontrado['email']}")
    print("\nO que você deseja editar?")
    print("1 - Nome")
    print("2 - Telefone")
    print("3 - Email")
    print("4 - Favorito")

    escolha = input("Digite o número da opção: ")

    if escolha == "1":
        novoNome = input("Digite o novo nome: ")
        encontrado["nome"] = novoNome
        print("Nome atualizado com sucesso!")
    elif escolha == "2":
        novoTelefone = input("Digite o novo telefone: ")
        encontrado["telefone"] = novoTelefone
        print("Telefone atualizado com sucesso!")
    elif escolha == "3":
        novoEmail = input("Digite o novo email: ")
        encontrado["email"] = novoEmail
        print("Email atualizado com sucesso!")
    elif escolha == "4":
        novoFavorito = input("Favoritar contato? (s/n): ").lower() == 's'
        encontrado["favorito"] = novoFavorito
        print("Status de favorito atualizado!")
    else:
        print("Opção inválida.")


def listarFavoritos():
    print("\n Contatos Favoritos")
    favoritos = [c for c in contatos if c["favorito"]]
    if not favoritos:
        print("Nenhum contato favorito.")
    else:
        for contato in favoritos:
            print(f"{contato['nome']} - Tel: {contato['telefone']} - Email: {contato['email']}")

def excluirContato():
    telefoneBusca = input("Digite o telefone do contato que deseja excluir: ")
    for i, contato in enumerate(contatos):
        if contato["telefone"] == telefoneBusca:
            nome = contato["nome"]
            del contatos[i]
            print(f"Contato {nome} excluído com sucesso!")
            return
    print("Contato não encontrado.")


#Menu Principal
while True:
    print("\n Bem-vindo à Lista de Contatos")
    print("1 - Adicionar Contato")
    print("2 - Lista de Contatos")
    print("3 - Editar Contato")
    print("4 - Contatos Favoritos")
    print("5 - Excluir um Contato")
    print("0 - Sair")

    escolha = input("Digite a sua escolha: ")

    if escolha == "1":
        adicionarContato()
    elif escolha == "2":
        listarContatos()
    elif escolha == "3":
        editarContato()
    elif escolha == "4":
        listarFavoritos()
    elif escolha == "5":
        excluirContato()
    elif escolha == "0":
        print("\n Finalizado. Até mais!")
        break
    else:
        print("\n Escolha inválida. Tente novamente.\n")