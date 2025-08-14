operação = input('Me diga a operacao(+, -, *, /):')
x = int(input('Me dê um número:'))
y = int(input('Me dê outro número:'))

if operação == "+":
    resultado = x + y
    print(resultado)
elif operação == "-":
    resultado = x - y
    print(resultado)
elif operação == "*":
    resultado = x * y
    print(resultado)
elif operação == "/":
    resultado = x / y
    print(resultado)
else:
    print("Operação inválida!")
