def calculadora():
    print('=== Calculadora Simples ===')
    print('Operações disponíveis: +, -, *, /')

    num1 = eval(input('Digite o primeiro número: '))
    operacao = input('Digite a operação desejada(+, -, *, /): ')
    num2 = eval(input('Digite o segundo número: '))

    if operacao == '+':
        resultado = num1 + num2
    if operacao == '-':
        resultado = num1 - num2
    if operacao == '*':
        operacao = num1 * num2
    if operacao == '/':
        if num2 != 0:
            resultado = num1 / num2
        else: 
            resultado = 'Erro: divisão por zero'
    else:
        resultado = 'Operação inválida'

    return (f'Resultado: {resultado}')

# Executa a calculadora
print(calculadora())
    