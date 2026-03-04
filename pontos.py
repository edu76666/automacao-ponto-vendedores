from datetime import date, timedelta
import pandas as pd
import csv

hoje = date.today()

if hoje.day < 21:
    if hoje.month == 1:
        inicio = date(hoje.year - 1, 12, 21)
    else:
        inicio = date(hoje.year, hoje.month - 1, 21)
    fim = date(hoje.year, hoje.month, 20)
else:
    inicio = date(hoje.year, hoje.month, 21)
    if hoje.month == 12:
        fim = date(hoje.year + 1, 1, 20)
    else:
        fim = date(hoje.year, hoje.month + 1, 20)

vendedores = pd.read_csv("vendedores.csv")
print(vendedores)

with open("pontos_gerados.csv", "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(["nome", "data", "entrada", "intervalo_saida", "intervalo_volta", "saida"])
    
    for linha in vendedores.index:
        dia_atual = inicio
        while dia_atual <= fim:
            if dia_atual.weekday() < 5:
                nome = vendedores.loc[linha, "nome"]
                writer.writerow([nome, dia_atual, "08:00", "12:00", "13:12", "18:00"])
            dia_atual += timedelta(days=1)

print("Arquivo gerado com sucesso!")