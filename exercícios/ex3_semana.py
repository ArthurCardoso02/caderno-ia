from ex4_funcoes import formatar_tempo


total = 0
for dia in range(1, 8):
    minutos_dia = int(input(f"quantos minutos você estudou no dia {dia}?"))
    total += minutos_dia

print(f'total da semana: {formatar_tempo(total)}')
print(f'você estudou em média: {total / 7:.2f} minutos')
