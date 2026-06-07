from passforge.generator import gerador_senha

def perguntar_sim_nao(pergunta: str) -> bool:
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()
        if resposta in ('s', 'n'):
            return resposta == 's'
        print("Resposta inválida. Digite 's' ou 'n'.")

def run():
    print("\npassforge — Gerador de Senhas\n")

    while True:
        try:
            length = int(input("Tamanho da senha: "))
            if length > 0:
                break
            print("Digite um número maior que zero.")
        except ValueError:
            print("Digite um número válido.")

    usa_num = perguntar_sim_nao("Incluir números?")
    usa_symbol = perguntar_sim_nao("Incluir símbolos?")

    password = gerador_senha(length, usa_num, usa_symbol)

    print(f"\nSenha gerada: {password}\n")