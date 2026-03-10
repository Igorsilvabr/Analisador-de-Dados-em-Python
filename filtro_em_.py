media = 0
nome_maior_idade = ''
idade_homem_maior = 0
quantid_mulher = 0

for i in range(1,5):
    nome = input('digite o nome:\n  ').strip()
    sexo = input('digite o sexo M ou F: \n '  ).strip().upper()
    idade = int(input('digite sua idade \n'))
    # caluculo da media 
    media = media + idade
    #condicao para saber quem e o homem mais velho 
    if sexo == 'M' and idade_homem_maior < idade :
        nome_maior_idade = nome
        idade_homem_maior = idade

    #condicao para saber quantas mulheres tem 
    if sexo == 'F' and idade <= 20 :
        quantid_mulher = quantid_mulher + 1

print('  RESULTADO !!! \n')
if nome_maior_idade : 
    print(f'{nome_maior_idade} tem {idade_homem_maior}, e foi o homem mais velho adicionado digitado \n')
else:
    print('Nenhum Homem Cadastrado\n')


print(f'A média das idade é {media / 4} \n')
print(f'A quantidade de mulheres de 20 anos e {quantid_mulher}\n')