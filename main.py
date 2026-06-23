import itertools

caracteres = "abc123"

senha_correta = "a2b"

tamanho = 3

tentativas = 0

for combinacao in itertools.product(caracteres, repeat=tamanho):
    tentativa = "".join(combinacao)
    tentativas += 1

    print("Tentando:", tentativa)

    if tentativa == senha_correta:
        print("\nSenha encontrada!")
        print("Senha:", tentativa)
        print("Tentativas:", tentativas)
        break
else:
    print("Senha não encontrada")
