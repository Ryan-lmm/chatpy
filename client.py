#importando a biblioteca socket
import socket
#importando a biblioteca threading
import threading



#criando variável host
HOST = '127.0.0.1'
#criando variável port
PORT = 5555

#criando uma variável server, que recebe a biblioteca socket, a constante afinet e a constant sockstream
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
#aqui estou ligando o endereço do host ao número da porta
    cliente.connect((HOST, PORT))
except:
    print('não foi possível conectar')

apelido = input('qual o seu nome: ')

def enviar_mensagem():
    while True:
        texto = input("")
        if texto.strip():
            mensagem_formatada = f"{apelido} enviou: {texto}"
            try:
                cliente.send(mensagem_formatada.encode('utf-8'))
                print(mensagem_formatada)
            except:
                print('mensagem não enviada')
                break

def receber_mensagens():
    while True:
        try:
            mensagem = cliente.recv(1024).decode('utf-8')
            if mensagem == 'NICK':
                cliente.send(apelido.encode('utf-8'))
            else:
                print(mensagem)
        except:
            print('Ocorreu um erro com a conexao')
            cliente.close()
            break


thread_receber = threading.Thread(target=receber_mensagens)
thread_receber.start()

thread_enviar = threading.Thread(target=enviar_mensagem)
thread_enviar.start()