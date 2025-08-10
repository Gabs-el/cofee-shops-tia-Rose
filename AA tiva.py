import random
print('_'*20)
print('Cofee shops tia rose')
print('_'*20)

#Cadastro Cliente

while True:

    print('Cadastro de cliente')
    nome = (input('digite seu nome:'))
    cell = (input('Digite o numero do  celular:'))
    gmail = (input('Digite o seu do Gmail:'))


#gerar ID Cliente

    id_cliente = random.randint(1,1000)
#mostrar dados

    print('_'* 20)
    print('Confira seus dados:')
    print('Nome',nome)
    print('Celular',cell)
    print('Gmail',gmail)

    comfirmar = input('As informações estãos corretas?(s/n):').lower()
    if comfirmar == 's':
        break
    else:
        print('\nVamos refazer o cadastro.\n')

#Dicionario

cliente = {
    'nome': nome,
    'id': id_cliente,
    'cell': cell,
    'gmail': gmail,
}
print('_'*20)
print('Suas informações:')
print(cliente['nome'])
print(cliente['cell'])
print(cliente['gmail'])
print(cliente['id'])

#finalização
print('cadastro finalizado, saja bem vido:',nome,'\nagradeçemos por escolher a Coffe Shops Tia Rose')
print('Seu ID de cliente:',id_cliente)
print('_'*20)

#pedio
print(nome, 'Faça seu pedido:')
produto =['café','capuccino','suco natural','bolo de chocolate','pão de queijo','coxinha']
preco =[1.0,2.50,2.50,8.00,1.0,1.50]
ingredientes = ['Café coado na hora 200ml',
               'Café, leite e chocolate 200ml',
               'suco da fruta laranja,abacaxi,manga,goiba e acerola 250ml',
               'bolo, trigo,açucar,ovo,leite,chocolate 500g',
               'trigo, queijo 300g',
               'massa frita, frango recheado 250g',]

print('cardapio:')
print('_'*20)
print('0 - Café R$- ',preco [0], ingredientes[0])
print('_'*20)
print('1 - Capuccino  R$-',preco [1], ingredientes[1])
print('_'*20)
print('2 - suco natural R$ -',preco [2], ingredientes[2])
print('_'*20)
print ('3 - Bolo de chocolate R$ -',preco [3], ingredientes[3])
print('_'*20)
print('4 - Pão de queijo R$ -',preco [4], ingredientes[4])
print('_'*20)
print('5 - Coxinha R$ -',preco [5], ingredientes[5])
print('_'*20)

total= 0
pedidos = []
while True:
        escolha = int(input('Digite o numero do produto:'))
        quantidade = int(input('Digite a quantidade do produto:'))

        item = produto[escolha]
        valor_unitario =preco[escolha]
        subtotal = valor_unitario * quantidade
        total = total + subtotal
        pedidos.append((item, quantidade, valor_unitario, subtotal))

        continuar = input('Deseja continuar?(s/n):').lower()
        if continuar != 's':
         break


#reumo pedido
print('\nRESUMO DO PEDIDO:')
for item, quantidade, valor_unitario, subtotal in pedidos:
    print(f'{quantidade} x R$ {valor_unitario:.2f} = {subtotal:.2f}')

print(f'subtotal: R$ {total:.2f}')
print(f'\nTotal do pedido: R$ {total:.2f}')
cupom = input('DIGITE O CUMPOM DE DESCONTO! (SE TIVER):').strip().lower()
print(cupom)
desconto = 0

if cupom == 'primeiracompra':
    desconto = total * 0.10
    print('cupom primeiracompra aplicado: 10% de desconto')
elif cupom == 'cafecomleite':
    desconto = total * 0.15
    print('cupom cafecomleite: 15% de desconto')
elif cupom !='':
    print('inválido')

total_final = total - desconto
print(f'\ndesconto: R$ {desconto:.2f}')
print(f'total a pagar: R$ {total_final:.2f}')

#finalização
print(f'Obrigado(a) pela compra,{nome}!')
print(f'Seu pedido estar sendo preparado!❤️☕')
print('Volte sempre ao coffe tia Rose!')

print('='*30)
print('Nota Fiscal')
print('='*30)
print(f'Cliente: {nome}')
print(f'id de cliente: {[id_cliente]}')
print('='*30)
for item, quantidade, valor_unitario, subtotal in pedidos:

    print(f'{quantidade} x R$ {valor_unitario:.2f} = {subtotal:.2f}')

print('--------------------------------------')
print(f'Subtotal do Pedido: R$ {total:.2f}')
print(f'Desconto Aplicado: R$ {desconto:.2f}')
print(f'TOTAL A PAGAR: R$ {total_final:.2f}')
print('======================================')
print('Agradecemos a preferência! Volte sempre!')
print('======================================')