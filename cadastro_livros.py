import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database=""
)


cursor = conexao.cursor()


while True:

    #Menu
    print('•♦•♦•♦•♦•CADASTRO DE LIVROS•♦•♦•♦•♦•')
    print('''    1- Cadastrar livro;
    2- Visualizar livros;
    3- Buscar livro;
    4- Excluir livro;
    5- Sair''')

    #Cria uma variavel que vai guardar o valor
    opcao = input('Escolha uma opçaõ: ')


    if opcao == '1':
        print('======Cadastrar livro======')

        #Informações para cadastrar
        nome = input('Nome do livro: ')
        autor = input('Autor: ')
        ano = int(input('Ano lido: '))
        estrelas = int(input('Estrelas: '))

        #Comando em sql para guardar no banco de dados
        sql = """
              INSERT INTO livros (nome, autor, ano_lido, estrelas)
              VALUES (%s, %s, %s, %s) \
              """

        #Guarda os dados em uma tupla
        valores = (nome, autor, ano, estrelas)

        cursor.execute(sql, valores)

        #Commit salva as alterações no banco
        conexao.commit()

        print('Livro cadastrado com sucesso!')

    #Visualizar livros
    if opcao == '2':

        cursor.execute('Select * from livros')

        #Fetchall pega todos os resultados, os dados ficam armazenados na variavel livros
        livros = cursor.fetchall()

        print('Livros que foram cadastrados')

        #For percorre cada livro da lista
        for livro in livros:
            print(livro)



    elif opcao == "3":

        # PEDE O NOME DO LIVRO
        nome = input("Digite o nome do livro: ")


        sql = "SELECT * FROM livros WHERE nome LIKE %s"

        # EXECUTA O COMANDO
        cursor.execute(sql, (f"%{nome}%",))

        # FETCHALL pega todos os resultados encontrados
        resultado = cursor.fetchall()

        # MOSTRA TÍTULO
        print("\n=== RESULTADO DA SUA BUSCA ===")

        # PERCORRE OS RESULTADOS
        for livro in resultado:
            # MOSTRA CADA LIVRO ENCONTRADO
            print(livro)


    elif opcao == "4":

        # PEDE O ID DO LIVRO
        id_livro = int(input("Digite o ID do livro: "))

        # DELETE FROM = apagar dados da tabela
        sql = "DELETE FROM livros WHERE id = %s"

        # EXECUTA O DELETE
        cursor.execute(sql, (id_livro,))

        # SALVA A ALTERAÇÃO
        conexao.commit()

        # MOSTRA MENSAGEM
        print("Livro excluído com sucesso!")



    # Verifica se a opção foi "5"
    elif opcao == "5":

        # MOSTRA MENSAGEM
        print("Sistema encerrado! Volte sempre!")

        # BREAK encerra o loop
        break

