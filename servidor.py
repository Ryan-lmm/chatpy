#servidor e cliente, o servidor vai ouvir requisições do cliente
#Objetivo do projeto: aprender sobre como funciona redes.

#importando a biblioteca socket
import socket
#importando a biblioteca threading
import threading

#criando uma variável server, que recebe a biblioteca socket, a constante afinet e a constant sockstream
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#criando variável host
HOST = '127.0.0.1'
#criando variável port
PORT = 5555

#aqui estou ligando o endereço do host ao número da porta
server.bind((HOST, PORT))

#Estou ativando meu servidor
server.listen()

#array de clientes
clientes = []
#array de apelidos de clientes
apelidos = []

#função com nome de broadcast para fazer transmissão, va transmitir uma mensagem
def broadcast(mensagem, cliente_origem = None):
    #loop de clientes
    for cliente in clientes:
        #fazendo uma verificação se a minha variável cliente é diferente da minha cliente_origem
        if cliente != cliente_origem:
            print(cliente_origem)
            #estou pedindo para tentar enviar uma mensagem para o cliente
            try:
                print(mensagem)
                cliente.send(mensagem)
              
            #caso não dê, vou pedir para remover esse cliente
            except:
                remover_cliente(cliente)

#estou definindo a função remover_cliente
def remover_cliente(cliente):
    #estou definindo uma estrutura de escolha com base no array clientes
    if cliente in clientes:
        #criando um indice de clientes
        indice = clientes.index(cliente)
        #quero que mostre na tela o índice
        print({indice})
        #criando a varíavel apelido e recebendo o array apelidos com indice de parametro
        apelido = apelidos[indice]
        #Usando função built in dos array para remover esse cliente do meu array
        clientes.remove(cliente)
        #Usando função built in dos array para remover esse apelido do meu array
        apelidos.remove(apelido)
        #estou fechando a conexão com o cliente removido
        cliente.close()
        #Transmita que o cliente tal saiu do chat
        broadcast(f"--- {apelido} saiu do chat")

#função definida para gerenciar cliente
def gerenciar_cliente(cliente):
    #enquanto o valor booleano for True
    while True:
        #quero que essa variável mensagem receba a variavel cliente chamando o método .recv com o valor de 1024, 
        #que significa o tamanho total de cada mensagem
        try:
            mensagem = cliente.recv(1024)
            #caso receba essa mensagem
            if mensagem:
                #ela será transmitida através da função broadcast
                #recebendo a variável mensagem e dizendo a origem do cliente é ele mesmo
                broadcast(mensagem, cliente_origem=cliente)
                #caso não seja possível, remova o cliente
            else:
                remover_cliente(cliente)
                break
        #caso nada der certo, remova o cliente
        except:
            print(f'cliente removido: {cliente}')
            remover_cliente(cliente)
            break

#definindo a função de receber as conexoes
def receber_conexoes():
    print(f"servidor rodando em {HOST}:{PORT}")
    while True:
        cliente, addr = server.accept()
        print(f'nova conexão feita{str(addr)}')
        cliente.send("NICK".encode('utf-8'))
        apelido = cliente.recv(1024).decode('utf-8')
        apelidos.append(apelido)
        clientes.append(cliente)
        print(f'apelido do cliente: {apelido}')
        broadcast(f'--- {apelido} entrou no chat')
        

        thread = threading.Thread(target=gerenciar_cliente, args=(cliente,))
        thread.start()

if __name__ == "__main__":
    receber_conexoes()