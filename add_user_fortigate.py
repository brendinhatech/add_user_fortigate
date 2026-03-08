import pandas as pd #pandas para ler arquivos excel
from netmiko import ConnectHandler #classe ConnectHandler para abrir conexao SSH e enviar comandos

#usuario que será criado no firewall
usuario = "user_novo"
senha = "pass_user_novo"

#ler planilha (df = data frame - tabela dentro do python)
df = pd.read_excel("firewalls.xlsx")

#mostrar dados da planilha que está sendo lida
print(df)

#loop para percorrer toda a planilha (para cada num. linha e conteudo linha na planilha "df", perocorra linha por linha)
for index, row in df.iterrows(): #interrows() - percorre cada linha da tabela

    ip = row["ip"]
    porta = row["porta"]

    print(f"\nConectando no firewall {ip}") #f" - f-string é usada para inserir variaveis dentro do texto

    fortigate = {
        "device_type": "fortinet",
        "host": ip,
        "username": "user_acesso",
        "password": "pass_user_acesso",
        "port": porta
    }

    try: #para tentar executar o código, nao para em caso de erros

        connection = ConnectHandler(**fortigate) #usando os valores do dicionario como parametros
        # o "**" (dictionary unpacking) paga os valores do dicionario "fortigate" já criado anteriormente e passa como argumento da função

        commands = [
            "config system admin",
            f"edit {usuario}",
            "set accprofile super_admin",
            "set vdom root",
            f"set password {senha}",
            "next",
            "end"
        ]

        connection.send_config_set(commands) #comando netmiko para acesso e envio dos comandos ao device

        print(f"✅ Usuário criado no firewall {ip}")

        connection.disconnect() #fecha a sessão com o device (boas práticas)

    #mostrar erros 
    except Exception as e: #exception apelidado de "e"
        print(f" Erro no firewall {ip}: {e}")