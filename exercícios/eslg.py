minutos_semana = 0

for dia in range(1, 8):
    minutos_dia = int(input(f"Quantos minutos você estudou no dia {dia}? "))
    minutos_semana += minutos_dia

print(f"Total da semana: {minutos_semana} minutos")
print(f"Média por dia: {minutos_semana / 7:.2f} minutos")