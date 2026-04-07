import json

# Mostra as opcoes principais para o usuario.
def menu():
    print("\n----------- Pokedéx -----------")
    print("| 1. Adicionar Pokémon        |")
    print("| 2. Remover Pokémon          |")
    print("| 3. Atualizar Pokémon        |")
    print("| 4. Listar seus Pokémons     |")
    print("| 0. Sair do programa         |")
    print("---------------------------------")

# Pergunta qual geracao o usuario quer usar e devolve o nome dela no JSON.
def escolher_geracao():
    print("--- Escolha a geração ---")
    print("| 1. Geração 1          |")
    print("| 2. Geração 2          |")
    print("| 3. Geração 3          |")

    opcao = int(input("Escolha: "))

    match opcao:
        case 1:
            return "Pokemons_gen1"
        case 2:
            return "Pokemons_gen2"
        case 3:
            return "Pokemons_gen3"
        case _:
            print("Opção inválida")
            return

# Le o arquivo pokemon.json e transforma os dados em um dicionario Python.
def ler_dados():
    with open("pokemon.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
    
# Salva o dicionario de pokemons de volta no arquivo pokemon.json.
def salvar_dados(pokemons):
    with open("pokemon.json", "w", encoding="utf-8") as arquivo:
        json.dump(pokemons, arquivo, indent=2, ensure_ascii=False)

# Adiciona um novo Pokemon na geracao escolhida pelo usuario.
def adicionar():
    geracao = escolher_geracao()

    if not geracao:
        return
    
    result = adicionar_input()

    if not result:
        return

    nome, tipo, nivel = result
    
    pokemons = ler_dados()

    if geracao not in pokemons:
        pokemons[geracao] = []

    pokemons[geracao].append({
        "nome": nome,
        "tipo": tipo,
        "nivel": nivel
    })

    salvar_dados(pokemons)
    print("Pokemon salvo com sucesso!!")

# Pega os dados digitados pelo usuario e confere se o tipo e valido.
def adicionar_input():
    nome = input("Nome: ").lower().strip()
    tipo = input("Tipo: ").lower().strip()

    with open("tipos_possiveis.txt", "r", encoding="utf-8") as tipos_possiveis:
            tipos = [linha.strip().lower() for linha in tipos_possiveis]

    if tipo in tipos:
        nivel = int(input("nivel: "))
        return nome.capitalize(), tipo.capitalize(), nivel
    else:
        print("Tipo inválido")
        return
    
# Lista os Pokemons salvos dentro da geracao escolhida.
def listar():
    geracao = escolher_geracao()
    if not geracao:
        return
    
    pokemons = ler_dados()
    print(f"\n Lista de {geracao.capitalize()}: ")
    for index, pokemon in enumerate(pokemons[geracao], start=1):
        print(f"{index}- {pokemon['nome']} - {pokemon['tipo']} - {pokemon['nivel']}")

# Atualiza nome, tipo e nivel de um Pokemon usando o indice escolhido.
def atualizar():
    geracao = escolher_geracao()
    if not geracao:
        return
    
    pokemons = ler_dados()
    index = int(input("Número do índice para atualizar: ")) -1

    if 0 <= index < len(pokemons[geracao]):
        nome = input("Novo nome: ")
        tipo = input("Novo tipo: ")
        nivel = int(input("Novo nível: "))

        pokemons[geracao][index] = {
            "nome": nome,
            "tipo": tipo,
            "nivel": nivel
        }

        salvar_dados(pokemons)
        print("Pokemon atualizado com sucesso!")

    else:
        print("Índice inválido")

# Remove um Pokemon da lista usando o indice escolhido pelo usuario.
def excluir():
    geracao = escolher_geracao()

    if not geracao:
        return
    
    pokemons = ler_dados()

    index = int(input("Index do Pokemon: ")) -1

    if 0 <= index < len(pokemons[geracao]):
        pokemons[geracao].pop(index)

        salvar_dados(pokemons)
        print("Pokemon excluído!")
    else:
        print("Índice inválido")

# Mantem o programa rodando ate o usuario escolher sair.
def main():
    while True:
        menu()
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            adicionar()

        elif opcao == 2:
            excluir()

        elif opcao == 3:
            atualizar()

        elif opcao == 4:
            listar()

        elif opcao == 0:
            print("Encerrando o programa...")
            exit()
        
        else:
            print("Opção inválida")

main()
