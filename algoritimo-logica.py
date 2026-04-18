import math
# -- Configuração e criterios de qualidade --
CRITERIOS = {
    "peso_min": 95,
    "peso_max": 105,
    "cores_validas": ["azul", "verde"],
    "comp_min": 10,
    "comp_max": 20,
    "cap_caixa": 10,
}


pecas_cadastradas = []

def validar_pecas(peso, cor, comprimento):
    motivos = []

    if not (CRITERIOS["peso_min"] <= peso <= CRITERIOS["peso_max"]):
        motivos.append(f"Peso fora do padrão ({peso}g)")

    if cor.lower() not in CRITERIOS["cores_validas"]:
        motivos.append(f"Cor inválida ({cor})")

    if not (CRITERIOS["comp_min"] <= comprimento <= CRITERIOS["comp_max"]):
        motivos.append(f"Comprimento fora do padrão ({comprimento}cm)")

    if not motivos:
        return True, "Aprovada"
    return False, f"Peça reprovada. Motivos: {','.join(motivos)}"

def cadastrar_pecas():
    print("\n--- Cadastro de Nova Peça ---")

    id_peca = input("ID da Peça: ")
    
    if any(p['id'] == id_peca for p in pecas_cadastradas):
        print(f"\n❌ ERRO: O ID '{id_peca}' já está cadastrado. Use um ID exlusivo.")
        return
    

    try:
        peso = float(input("Peso (g): "))
        cor = input("Cor: ").strip().lower()
        comprimento = float(input("Comprimento (cm): "))

        aprovada, status_msg = validar_pecas(peso, cor, comprimento)

        peca = {
            "id": id_peca,
            "peso": peso,
            "cor": cor,
            "comprimento": comprimento,
            "aprovada": aprovada,
            "motivo": status_msg
        }
        pecas_cadastradas.append(peca)
        print(f"\nSTATUS: {status_msg}")
    except ValueError:
        print("Erro: Insira valores numéricos válidos para peso e comprimento.")
        return

def listar_peças():
    if not pecas_cadastradas:
        print("\nNenhuma peça no sistema.")
        return
    
    print("\n-- Listagem de Peças ---")
    for p in pecas_cadastradas:
        status = "✅ APROVADA" if p["aprovada"] else f"❌ REPROVADA ({p['motivo']})"
        print(f"ID: {p['id']} | Cor: {p['cor']} | Status: {status}")
    
def remover_pecas():
    id_busca = input("\nDigite o ID da peça para remover: ")
    global pecas_cadastradas
    inicial = len(pecas_cadastradas)
    pecas_cadastradas = [p for p in pecas_cadastradas if p["id"] != id_busca]

    if len(pecas_cadastradas) < inicial:
        print("Peça removida com sucesso!")
    else:
        print("ID não encontrado.")
def gerir_caixa():
    aprovadas = [p for p in pecas_cadastradas if p["aprovada"]]
    total_aprovadas = len(aprovadas)

    if total_aprovadas == 0:
        print("\nNenhuma peça aprovada para armazenamento.")
        return
    
    num_caixas = math.ceil(total_aprovadas / CRITERIOS["cap_caixa"])
    print(f"\n--- Gestão de Armazenamento ---")
    print(f"Total de peças aprovadas: {total_aprovadas}")
    print(f"Caixas utilizadas: {num_caixas}") #[cite: 22]

    for i in range(num_caixas):
        inicio = i * 10
        fim = min((i + 1) * 10, total_aprovadas)
        print(f"Caixa {i+1}: {fim - inicio} peças (Capacidade: {CRITERIOS['cap_caixa']})")

def gerar_relatorio():
    aprovadas = [p for p in pecas_cadastradas if p["aprovada"]]
    reprovadas = [p for p in pecas_cadastradas if not p["aprovada"]]

    print("\n================ RELATÓRIO FINAL ================")
    print(f"Total de Peças Produzidas: {len(pecas_cadastradas)}")
    print(f"Peças Aprovadas: {len(aprovadas)}")
    print(f"Peças Reprovadas: {len(reprovadas)}")
    print(f"Caixas Fechadas/Em uso: {math.ceil(len(aprovadas)/10)}")

    if reprovadas:
        print("\nDetalhamento de Reprovações:")
        for r in reprovadas:
            print(f"- ID {r['id']}: {r['motivo']}")
    print("=================================================")

def menu():
    while True:
        print("\n--- SISTEMA DE AUTOMAÇÃO INDUSTRIAL ---")
        print("1. Cadastrar mpva peça")
        print("2. Listar peças aprovadas/reprovadas")
        print("3. Remover peça cadastrada")
        print("4. Listar caixas fechadas")
        print("5. Gerar relatório final")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1": cadastrar_pecas()
        elif opcao == "2": listar_peças()
        elif opcao == "3": remover_pecas()
        elif opcao == "4": gerir_caixa()
        elif opcao == "5": gerar_relatorio()
        elif opcao == "0": break
        else: print("Opção inválida.")

if __name__ == "__main__":
    menu()