# Cria uma lista vazia para armazenar os itens
lista = []  # Lista onde serão guardados os itens inseridos pelo usuário

# Exibe os comandos disponíveis para o usuário
print('Comandos: \n1-Adicionar \n2-remover \n3-lista \n4-Apagar-lista\n5-sair')  # Mostra as opções de comandos

# Inicia um loop infinito para receber comandos do usuário
while True:
    comando = input("\nO que deseja fazer:") 

    # Adiciona um item à lista
    if comando == '1':
        item = input('Digite o que adicionara a lista:')
        lista.append(item)  # Adiciona o item à lista
        print(f'Item {item} adicionado com sucesso!')  # Confirma que o item foi adicionado
    
    # Remove um item da lista, se ele existir
    elif comando == '2': 
        print(lista)
        item = input ('Digite o que deseja remover da lista:')  
        if item in lista:
            # Mostra a lista atual antes de remover o item1
            lista.remove(item)  # Remove o item se ele estiver na lista
            print(f'Item {item} removido com sucesso!')  # Confirma que o item foi removido
        else:
            print('Item nao encontrado na lista')  # Informa se o item não foi encontrado
    
    # Lista todos os itens presentes na lista
    elif comando  == '3':
        if lista:  # Verifica se a lista não está vazia
            print('Itens na lista:')
            for i in lista:
                print(i)  # Exibe cada item da lista
        else:
            print('Lista vazia')  # Informa que a lista está vazia

    # Apaga todos os itens da lista
    elif comando == '4':
        lista.clear()  # Remove todos os itens da lista
        print('Lista apagada com sucesso')  # Confirma que a lista foi apagada
    
    # Encerra o programa
    elif comando == '5':
        print('Saindo da lista!')  
        break  # Interrompe o loop e encerra o programa
    
    # Caso o comando seja inválido
    else:
        print('Comando invalido, tente novamente!')  # Informa que o comando não é reconhecido 