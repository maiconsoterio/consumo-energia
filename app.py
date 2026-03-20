
print ('calculadora de gasto de energia')
# entrada de dados usuario 
aparelho = input("Ola, qual aparelho gostaria de medir? ")
potencia = int(input("qual a potencia do aparelho em Watts ? "))
tempo_medio = int(input("quantas horas voce usa por dia? "))
 
# calculos 
consumo_mensal = (potencia * tempo_medio * 30) / 1000
valor_real = (consumo_mensal * 0.75)

# Saida 
print (f"Aparelho: {aparelho}" )
print (f"consumo estimado {consumo_mensal:.2f} kw/m" )
print (f"valor a ser pago R$: {valor_real:.2f} ")





