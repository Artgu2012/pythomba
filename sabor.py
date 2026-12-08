import os

restaurantes = [{'nome':'comp','categoria':'japones','ativo':'True'},
{'nome':'mesa','categoria':'hamburger','ativo':'False'},
{'nome':'controle','categoria':'italiano','ativo':'False'}]

def finalizar_app():
     os.system('cls')
     print('obrigado por usar nosso app\n')
     input('pressione qualquer tecla pra sair')

def nome__app():
  print ("""🅢🅐🅑🅞🅡 🅔🅧🅟🅡🅔🅢🅢
  """)

def menu__opcoes():
  print ('1, cadastrar restaurante')
  print ('2, listar restaurante')
  print ('3, alterar status do restaurante')
  print ('4, sair')

def exibir_subitulo(texto):
    '''Exibe um subtitulo'''
    os.system('cls')
    linha = '*' *(len(texto) + 4)
    print(linha)
    print(texto)
    print(linha)

def voltar_ao_menu():
    '''volta ao menu
    input:
    -tecla para retornar
    '''
    input ('''digite uma tecla pra voltar''')
    main()
    
def cadastrar_restaurante():
    '''Cadastra restaurante
    input
    -nome restaurante
    -categoria
    -status
    output
    -adiciona restaurante a lista
    '''
    exibir_subitulo('cadastrar restaurante\n')
    nome_restaurante = input('digite o nome do restaurante:')
    categoria = input(f'digite a categoria do restaurante {nome_restaurante}:')
    ativo = input(f'digite o status do restaurante {nome_restaurante}:')
    dados_restaurante = {'nome': nome_restaurante,'categoria':categoria, 'ativo':ativo}
    restaurantes.append(dados_restaurante)
    print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu()

def listar_restaurantes():
    '''lista restaurantes'''
    exibir_subitulo('listar restaurantes\n')
    print(f'{'nome restaurante'.ljust(22)} | {'categoria'.ljust(20)} | {'status'.ljust(20)}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante ['ativo'] == 'True' else 'desativado'
        print(f'- {nome_restaura  nte.ljust(20)} | {categoria.ljust(20)} | {ativo.ljust(20)}')
    voltar_ao_menu()

def alterar_status():
    '''altara o status de ativação
    input
    -nome restaurante
    '''
    exibir_subitulo('Alterar status do restaurante\n')
    nome_restaurante = input('digite o nome do restaurante que deseja alterar o status: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante ['ativo']
            mensagem = f'O status do restaurante {nome_restaurante} foi alterado para ativado' if restaurante['ativo'] else f'O status do restaurante {nome_restaurante} foi alterado para inativo'
        if not restaurante_encontrado:
            print(f'O restaurante {nome_restaurante} não foi encontrado')
            voltar_ao_menu()

def opcao_invalida():
    print('opção invalida, tente novamente')
    voltar_ao_menu()

def variaveis():
    '''define variaveis
    input
    -digite opção desejada
    '''
    try:
        opcao_escolhida = int(input('Digite a opção desejada: '))

        if opcao_escolhida == 1:
            cadastrar_restaurante()

        elif opcao_escolhida == 2:
            listar_restaurantes()

        elif opcao_escolhida == 3:
            alterar_status()
            
        elif opcao_escolhida == 4:
            finalizar_app()

        else:
            opcao_invalida()
        return True
    except Exception as erro:
        print(f'Erro encontrado: {erro}') 

def main():
    '''função principal'''
  while True:
    os.system('cls')
    nome__app()
    menu__opcoes()

    continuar = variaveis()
    if continuar == False:
        break
        
if __name__ == '__main__':
    main()
