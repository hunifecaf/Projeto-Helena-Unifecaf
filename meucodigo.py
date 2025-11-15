pecas = []
caixas = []
caixa_atual = []

while True:
    print("Menu:")
    print("1. Cadastrar nova peça")
    print("2. Listar peças cadastradas")
    print("3. Remover peça cadastrada")
    print("4. Listar caixas fechadas")
    print("5. Gerar relatório final")
    print("6. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        id_peca = input("ID da peça: ")
        peso = float(input("Peso da peça (g): "))
        cor = input("Cor da peça: ")
        comprimento = float(input("Comprimento da peça (cm): "))

        aprovada = True
        motivo = []
        if not (95 <= peso <= 105):
            aprovada = False
            motivo.append("Peso fora do padrão")
        if cor.lower() not in ["azul", "verde"]:
            aprovada = False
            motivo.append("Cor inválida")
        if not (10 <= comprimento <= 20):
            aprovada = False
            motivo.append("Comprimento fora do padrão")

        status = "Aprovada" if aprovada else "Reprovada"
        pecas.append({
            "id": id_peca,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento,
            "status": status,
            "motivo": ", ".join(motivo)
        })

        if status == "Aprovada":
            caixa_atual.append(id_peca)  # Ou peça completa
            
            if len(caixa_atual) == 10:
                caixas.append(caixa_atual.copy())
                caixa_atual.clear()

        if aprovada:
            print("Peça Aprovada!")
        else:
            print(f"Peça Reprovada. Motivos: {', '.join(motivo)}")

    elif opcao == "2":
        if not pecas:
            print("Nenhuma peça cadastrada.")
        else:
            for idx, peca in enumerate(pecas, 1):
                print(f"\nPeça {idx}:")
                print(f"  ID: {peca['id']}")
                print(f"  Peso: {peca['peso']}")
                print(f"  Cor: {peca['cor']}")
                print(f"  Comprimento: {peca['comprimento']}")
                print(f"  Status: {peca['status']}")
                if peca['motivo']:
                    print(f"  Motivo: {peca['motivo']}")

    elif opcao == "3":
        id_remover = input("Digite o ID da peça que deseja remover: ")
        removida = False
        for i, peca in enumerate(pecas):
            if peca["id"] == id_remover:
                pecas.pop(i)
                removida = True
                print(f"Peça com ID {id_remover} removida com sucesso.")
                break
        if not removida:
            print("Peça não encontrada.")

    elif opcao == "4":
        if not caixas:
            print("Nenhuma caixa fechada ainda.")
        else:
            for n, caixa in enumerate(caixas, 1):
                print(f"Caixa {n} (10 peças): {caixa}")
        if caixa_atual:
            print(f"Caixa em andamento (não fechada): {caixa_atual}")

    elif opcao == "5":
        total_aprovadas = sum(1 for p in pecas if p["status"] == "Aprovada")
        total_reprovadas = sum(1 for p in pecas if p["status"] == "Reprovada")
        total_cadastradas = len(pecas)
        total_caixas = len(caixas)

        motivos = {}
        for p in pecas:
            if p["status"] == "Reprovada" and p["motivo"]:
                for m in p["motivo"].split(", "):
                    motivos[m] = motivos.get(m, 0) + 1

        print("Relatório Final:")
        print(f"Total de peças cadastradas: {total_cadastradas}")
        print(f"Total de peças aprovadas: {total_aprovadas}")
        print(f"Total de peças reprovadas: {total_reprovadas}")
        print(f"Total de caixas fechadas: {total_caixas}")
        if motivos:
            print("Motivos de reprovação:")
            for motivo, qtd in motivos.items():
                print(f"  {motivo}: {qtd}")
        else:
            print("Não houve reprovações ou motivos registrados.")

    elif opcao == "6":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")
