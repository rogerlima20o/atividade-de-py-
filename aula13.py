# senha_correta = "4321"

# for tentativa in range(3):
#     senha = input(f"Digite sua senha ({tentativa + 1}ª tentativa): ")
#     if senha == senha_correta:
#         print("Acesso liberado")
#         break
# else:
#     # O else do 'for' só executa se o laço terminar sem o 'break'
#     print("Conta bloqueada") 



# for i in range(1, 5):
#     print(f"\n--- Aluno {i} ---")
#     soma_notas = 0
#     for j in range(1, 5):
#         nota = float(input(f"Digite a nota {j}: "))
#         soma_notas += nota
    
#     mf = soma_notas / 4
#     print(f"Média Final: {mf:.2f}")

#     if mf >= 7:
#         print("Situação: Aprovado")
#     elif 5 <= mf < 7:
#         print("Situação: Recuperação")
#     else:
#         print("Situação: Reprovado")]


# total = 0
# while True:
#     valor = float(input("Digite o valor do produto (ou 0 para finalizar): "))
#     if valor == 0:
#         break
#     total += valor

# print(f"Valor total da compra: R$ {total:.2f}")


# soma_multiplos = 0
# for n in range(1, 101):
#     if n % 3 == 0:
#         soma_multiplos += n

# print(f"A soma dos múltiplos de 3 entre 1 e 100 é: {soma_multiplos}")


# # numeros = []
# # soma_pares = 0
# # soma_impares = 0
# # cont_pares = 0
# # cont_impares = 0

# # for i in range(10):
# #     num = int(input(f"Digite o {i+1}º número: "))
# #     numeros.append(num)
    
# #     if num % 2 == 0:
# #         soma_pares += num
# #         cont_pares += 1
# #     else:
# #         soma_impares += num
# #         cont_impares += 1

# # print(f"\nSoma total: {sum(numeros)}")
# # print(f"Média: {sum(numeros)/10}")
# # print(f"Maior número: {max(numeros)}")
# print(f"Menor número: {min(numeros)}")
# print(f"Soma dos pares: {soma_pares} (Total: {cont_pares})")
# print(f"Soma dos ímpares: {soma_impares} (Total: {cont_impares})")

# saldo = 500.0

# while True:
#     print(f"\nSaldo Atual: R$ {saldo:.2f}")
#     print("1-Saque | 2-Depósito | 3-Saldo | 0-Sair")
#     opcao = input("Escolha uma opção: ")

#     if opcao == '0':
#         break
#     elif opcao == '1':
#         valor = float(input("Valor do saque: "))
#         if valor <= 0:
#             print("Valor inválido!")
#         elif valor > saldo:
#             print("Saldo insuficiente!")
#         else:
#             saldo -= valor
#             print("Saque realizado!")
#     elif opcao == '2':
#         valor = float(input("Valor do depósito: "))
#         if valor <= 0:
#             print("Valor inválido!")
#         else:
#             saldo += valor
#             print("Depósito realizado!")
#     elif opcao == '3':
#         print(f"Seu saldo é R$ {saldo:.2f}")
#     else:
#         print("Opção inválida!")

cpf = input("Digite o CPF (apenas números): ")

# Validação básica de formato
if len(cpf) == 11 and cpf.isdigit():
    print("CPF válido!")
else:
    print("CPF inválido!")