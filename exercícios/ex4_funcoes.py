def formatar_tempo(minutos):
    horas, minutos_restantes = divmod(minutos, 60)
    return f"{horas}h{minutos_restantes}min"


if __name__ == "__main__":
    print(formatar_tempo(135) == "2h15min")
