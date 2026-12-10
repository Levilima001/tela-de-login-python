import PySimpleGUI as sg


NOME = "Levi"
SENHA_DEMONSTRACAO = "123456"


def main():
    sg.theme("Reddit")
    layout = [
        [sg.Text("Usuário"), sg.Input(key="usuario", size=(20, 1))],
        [sg.Text("Senha"), sg.Input(key="senha", password_char="*", size=(20, 1))],
        [sg.Checkbox("Salvar o login?")],
        [sg.Button("Entrar")],
    ]

    janela = sg.Window("Tela de Login", layout)
    try:
        while True:
            evento, valores = janela.read()
            if evento == sg.WINDOW_CLOSED:
                break
            if evento == "Entrar" and (
                valores["usuario"] == NOME.lower()
                and valores["senha"] == SENHA_DEMONSTRACAO
            ):
                print(f"Bem-vindo, {NOME}!", flush=True)
    finally:
        janela.close()


if __name__ == "__main__":
    main()
