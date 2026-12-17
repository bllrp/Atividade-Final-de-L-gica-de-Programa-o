# Aluno: Caio Sousa Freitas
# Modulo 1 - Operacional
# Este programa calcula a movimentacao de pallets do centro de distribuicao.

import json
import config


def calcular_turnos():
    # Calcula a capacidade de cada turno.
    capacidades = {}

    for turno, percentual in config.TURNOS.items():
        mes = config.CAPACIDADE_MENSAL * percentual
        dia = mes / config.DIAS_NO_MES
        semana = dia * config.DIAS_NA_SEMANA
        ano = mes * config.MESES_NO_ANO

        capacidades[turno] = {
            "dia": dia,
            "semana": semana,
            "mes": mes,
            "ano": ano
        }

    return capacidades


def escolher_turnos():
    # O usuario pode escolher de 1 a 3 turnos.
    opcoes = {"1": "manha", "2": "tarde", "3": "noite"}

    print("\nTURNOS")
    print("1 - Manha")
    print("2 - Tarde")
    print("3 - Noite")

    while True:
        try:
            quantidade = int(input("Quantos turnos deseja usar (1, 2 ou 3)? "))
            if quantidade >= 1 and quantidade <= 3:
                break
            print("Escolha 1, 2 ou 3.")
        except ValueError:
            print("Digite um numero.")

    escolhidos = []

    while len(escolhidos) < quantidade:
        numero = input("Digite o numero do turno: ").strip()

        if numero not in opcoes:
            print("Esse turno nao existe.")
        elif opcoes[numero] in escolhidos:
            print("Voce ja escolheu esse turno.")
        else:
            escolhidos.append(opcoes[numero])

    return escolhidos


def somar_turnos(turnos, capacidades):
    # Soma a capacidade dos turnos escolhidos.
    total = {"dia": 0, "semana": 0, "mes": 0, "ano": 0}

    for turno in turnos:
        for periodo in total:
            total[periodo] = total[periodo] + capacidades[turno][periodo]

    return total


def mostrar_tabela(capacidades):
    print("\nCAPACIDADE DE CADA TURNO")
    print("Turno       Dia    Semana      Mes       Ano")

    for turno, valores in capacidades.items():
        print(f"{turno:<10} {valores['dia']:>5.0f} {valores['semana']:>8.0f} "
              f"{valores['mes']:>8.0f} {valores['ano']:>9.0f}")


def pedir_entradas():
    # O percentual precisa estar entre 0 e 100.
    while True:
        try:
            percentual = float(input("\nQual percentual sera de entradas (0 a 100)? "))
            if percentual >= 0 and percentual <= 100:
                return percentual
            print("O percentual deve estar entre 0 e 100.")
        except ValueError:
            print("Digite um numero valido.")


def mostrar_resultado(turnos, capacidade, percentual_entrada):
    # Capacidade total dos tres turnos.
    total = {
        "dia": config.CAPACIDADE_MENSAL / config.DIAS_NO_MES,
        "semana": (config.CAPACIDADE_MENSAL / config.DIAS_NO_MES) * config.DIAS_NA_SEMANA,
        "mes": config.CAPACIDADE_MENSAL,
        "ano": config.CAPACIDADE_MENSAL * config.MESES_NO_ANO
    }

    ociosa = {}
    entradas = {}
    saidas = {}

    for periodo in capacidade:
        ociosa[periodo] = total[periodo] - capacidade[periodo]
        entradas[periodo] = capacidade[periodo] * percentual_entrada / 100
        saidas[periodo] = capacidade[periodo] - entradas[periodo]

    utilizacao = capacidade["mes"] / config.CAPACIDADE_MENSAL * 100

    print("\nRESULTADO")
    print("Turnos escolhidos:", ", ".join(turnos))
    print(f"Utilizacao: {utilizacao:.2f}%")
    print("\nIndicador             Dia    Semana      Mes       Ano")

    print(f"Capacidade ativa    {capacidade['dia']:>7.0f} {capacidade['semana']:>8.0f} "
          f"{capacidade['mes']:>8.0f} {capacidade['ano']:>9.0f}")
    print(f"Capacidade ociosa   {ociosa['dia']:>7.0f} {ociosa['semana']:>8.0f} "
          f"{ociosa['mes']:>8.0f} {ociosa['ano']:>9.0f}")
    print(f"Entradas            {entradas['dia']:>7.0f} {entradas['semana']:>8.0f} "
          f"{entradas['mes']:>8.0f} {entradas['ano']:>9.0f}")
    print(f"Saidas              {saidas['dia']:>7.0f} {saidas['semana']:>8.0f} "
          f"{saidas['mes']:>8.0f} {saidas['ano']:>9.0f}")

    return {
        "capacidade": capacidade,
        "total": total,
        "ociosa": ociosa,
        "entradas": entradas,
        "saidas": saidas,
        "utilizacao": utilizacao,
        "percentual_entrada": percentual_entrada
    }


def comparar_configuracoes(capacidades):
    # Comparacao pedida no enunciado.
    print("\nCOMPARACAO")
    opcoes = {
        "1 turno (manha)": ["manha"],
        "2 turnos (manha + tarde)": ["manha", "tarde"],
        "3 turnos": ["manha", "tarde", "noite"]
    }

    for nome, turnos in opcoes.items():
        soma = somar_turnos(turnos, capacidades)
        porcentagem = soma["mes"] / config.CAPACIDADE_MENSAL * 100
        print(f"{nome}: {soma['mes']:.0f} pallets por mes ({porcentagem:.0f}%)")


def criar_relatorio(dados):
    # O usuario pode escolher TXT ou JSON.
    while True:
        formato = input("\nRelatorio em TXT ou JSON? ").strip().lower()

        if formato == "txt":
            arquivo = open("relatorio_operacional.txt", "w", encoding="utf-8")
            arquivo.write("RELATORIO DO MODULO OPERACIONAL\n")
            arquivo.write("Turnos: " + ", ".join(dados["turnos"]) + "\n")
            arquivo.write("Movimentacao mensal: " + str(dados["movimentacao_mensal"]) + " pallets\n")
            arquivo.write("Utilizacao: " + str(round(dados["resultado"]["utilizacao"], 2)) + "%\n")
            arquivo.write("Entradas no mes: " + str(dados["resultado"]["entradas"]["mes"]) + "\n")
            arquivo.write("Saidas no mes: " + str(dados["resultado"]["saidas"]["mes"]) + "\n")
            arquivo.close()
            print("Relatorio TXT criado.")
            break

        elif formato == "json":
            arquivo = open("relatorio_operacional.json", "w", encoding="utf-8")
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
            arquivo.close()
            print("Relatorio JSON criado.")
            break

        else:
            print("Formato invalido. Digite TXT ou JSON.")


def executar():
    capacidades = calcular_turnos()
    mostrar_tabela(capacidades)

    turnos = escolher_turnos()
    capacidade_ativa = somar_turnos(turnos, capacidades)

    percentual = pedir_entradas()
    resultado = mostrar_resultado(turnos, capacidade_ativa, percentual)

    comparar_configuracoes(capacidades)

    dados = {
        "turnos": turnos,
        "movimentacao_mensal": capacidade_ativa["mes"],
        "resultado": resultado
    }

    criar_relatorio(dados)

    # Retorna a movimentacao mensal para o programa principal.
    return capacidade_ativa["mes"]


if __name__ == "__main__":
    movimentacao_mensal = executar()
    print("\nMovimentacao mensal retornada:", movimentacao_mensal, "pallets")
