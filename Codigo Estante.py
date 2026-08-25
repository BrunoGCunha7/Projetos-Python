estante = []
def menu_livraria():
    print("1. Ver estante")
    print("2. Adicionar livro")
    print("3. Remover livro")
    print("4. Sair")
    
while True:
    menu_livraria()
    escolha = input("Selecione uma opção: ")
    
    if escolha == "1":
        print(f"Seus livros: ")
        for livro in estante:
            print(f"- {livro.title()}")
        
    elif escolha == "2":
        livro = input("Digite o nome do livro: ").lower()
        estante.append(livro)
        
    elif escolha == "3":
        print(estante)
        apagar = input("Qual livro deseja remover: ").lower()
        estante.remove(apagar)
        
    elif escolha == "4":
        print("Até logo!")
        break
    
    else:
        print("Opção inválida.")