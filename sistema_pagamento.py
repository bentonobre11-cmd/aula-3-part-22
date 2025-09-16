print("Atividade: Sistema de Pagamento Online")

# Solicita ao usuário que escolha o método de pagamento
metodo_pagamento = input("Escolha o método de pagamento (cartao/boleto): ").lower()

# Verifica o método de pagamento e exibe a mensagem correspondente
if metodo_pagamento == "cartao":
    print("Processando pagamento no cartão...")
elif metodo_pagamento == "boleto":
    print("Gerando boleto bancário...")
else:
    print("Método de pagamento não reconhecido.")


