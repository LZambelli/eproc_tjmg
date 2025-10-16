import json
import time
import os
import logging
from controllers.scraper_controller import (
    consultar_nome,
    filtrar_nome_exato,
    listar_processos,
    detalhes_processo,
)
from views.html_visualizer import gerar_visualizador_html

# ==============================
# CONFIGURAÇÕES INICIAIS
# ==============================
os.makedirs("logs", exist_ok=True)
os.makedirs("output", exist_ok=True)
os.makedirs("input", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

# ==============================
# FUNÇÃO PARA LER NOMES DE ARQUIVO
# ==============================
def carregar_nomes():
    caminho = "input/nomes.txt"
    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            nomes = [linha.strip().upper() for linha in f if linha.strip()]
        logging.info(f"Nomes carregados de {caminho}.")
        return nomes
    else:
        logging.warning("Arquivo nomes.txt não encontrado. Usando lista padrão.")
        return [
            "RICARDO JESUS BECALLI",
            "JOAO PEDRO",
            "NOME INEXISTENTE"
        ]

# ==============================
# MENU INTERATIVO
# ==============================
NOMES_PADRAO = carregar_nomes()

print("===========================================")
print("   CONSULTA PÚBLICA EPROC - TJMG")
print("===========================================")
print("1 - Buscar dados da lista atual")
print("2 - Informar um novo nome para consulta")
print("\nNomes na lista atual:\n")
for nome in NOMES_PADRAO:
    print(f" - {nome}")
print("===========================================")

opcao = input("Escolha uma opção (1 | 2): ").strip()

if opcao == "1":
    nomes = NOMES_PADRAO
    logging.info("Usuário escolheu buscar dados da lista atual.")
elif opcao == "2":
    nome_digitado = input("Digite o nome a ser consultado: ").strip().upper()
    nomes = [nome_digitado]
    logging.info(f"Usuário informou nome manualmente: {nome_digitado}")
else:
    print("❌ Opção inválida. Encerrando o programa.")
    logging.error("Opção inválida selecionada. Encerrando.")
    exit()

print("Realizando consulta, por favor aguarde...")
# ==============================
# EXECUÇÃO DAS CONSULTAS
# ==============================
logging.info("Iniciando busca no EPROC.")
RESULTADO_FINAL = {}

for nome in nomes:
    try:
        logging.info(f"Iniciando busca para o nome: {nome}")
        resultados = consultar_nome(nome)

        if not resultados:
            RESULTADO_FINAL[nome] = [{"erro": "Nenhum registro encontrado."}]
            logging.warning(f"Nenhum registro encontrado para {nome}.")
            continue

        resultados_filtrados = filtrar_nome_exato(nome, resultados)
        if not resultados_filtrados:
            RESULTADO_FINAL[nome] = [{"erro": "Nome exato não localizado"}]
            logging.warning(f"Nome exato não localizado para {nome}.")
            continue

        lista_final = []
        for parte in resultados_filtrados:
            processos = listar_processos(parte["link_detalhes"])
            lista_processos = []
            for proc in processos:
                info = detalhes_processo(proc["link_processo"])
                lista_processos.append({
                    "numero": proc["numero"],
                    "detalhes": info
                })
                logging.info(f"Processo {proc['numero']} consultado com sucesso.")
                time.sleep(2)  # delay para evitar bloqueio

            lista_final.append({
                "nome_encontrado": parte["nome"],
                "cpf_cnpj": parte["cpf_cnpj"],
                "processos": lista_processos
            })

        RESULTADO_FINAL[nome] = lista_final
        logging.info(f"Concluída a consulta para {nome}.")

    except Exception as e:
        logging.exception(f"Erro ao processar o nome {nome}: {e}")
        RESULTADO_FINAL[nome] = [{"erro": f"Falha na consulta: {str(e)}"}]

# ==============================
# SALVAR RESULTADOS
# ==============================
output_path = "output/resultado_eproc.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(RESULTADO_FINAL, f, ensure_ascii=False, indent=4)

print("\n✅ Resultado salvo em 'output/resultado_eproc.json'")
logging.info("Execução concluída com sucesso.")
logging.info(f"Resultado salvo em {output_path}")

# ---------------- VISUALIZADOR HTML ----------------

gerar_visualizador_html("output/resultado_eproc.json")
