# visualizador/gerar_visualizador.py
import json
from pathlib import Path

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

def gerar_visualizador_html(json_file: str):
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except Exception as e:
        print(f"❌ Erro ao carregar o JSON: {e}")
        return

    html = """
    <html>
    <head>
        <meta charset="utf-8">
        <title>Visualizador EPROC</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
            h1 { text-align: center; color: #333; }
            h2 { background: #4CAF50; color: white; padding: 5px 10px; border-radius: 5px; }
            h3, h4, h5 { color: #333; margin-top: 20px; }
            table { width: 100%; border-collapse: collapse; margin-bottom: 20px; background: white; }
            th, td { border: 1px solid #ccc; padding: 8px; text-align: left; vertical-align: top; }
            th { background: #eee; }
            .erro { color: red; font-weight: bold; margin-bottom: 20px; }
            .container { background: white; padding: 15px; margin-bottom: 30px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        </style>
    </head>
    <body>
        <h1>📄 Resultado da Consulta EPROC</h1>
    """

    # Percorre cada nome pesquisado (ex: "RICARDO JESUS BECALLI", "JOAO PEDRO")
    for nome_consulta, registros in dados.items():
        html += f'<div class="container">'
        html += f"<h2>Nome consultado: {nome_consulta}</h2>"

        # Cada nome pode ter vários registros (por exemplo, múltiplas partes ou erros)
        for registro in registros:
            # Se o registro tem erro, mostra e pula
            if "erro" in registro:
                html += f'<p class="erro">Erro: {registro["erro"]}</p>'
                continue

            html += f'<h3>Parte: {registro.get("nome_encontrado", "")} | CPF/CNPJ: {registro.get("cpf_cnpj", "")}</h3>'

            # Percorre os processos
            for processo in registro.get("processos", []):
                html += f'<h4>Nº Processo: {processo.get("numero", "")}</h4>'

                detalhes = processo.get("detalhes", {})
                if not isinstance(detalhes, dict):
                    continue  # segurança extra

                # CAPA DO PROCESSO
                capa = detalhes.get("capa_processo", {})
                if isinstance(capa, dict) and capa:
                    html += "<h5>Capa do Processo</h5>"
                    html += "<table>"
                    for k, v in capa.items():
                        html += f"<tr><th>{k}</th><td>{v}</td></tr>"
                    html += "</table>"

                # ASSUNTOS
                assuntos = detalhes.get("assuntos", [])
                if isinstance(assuntos, list) and assuntos:
                    html += "<h5>Assuntos</h5>"
                    html += "<table><tr><th>Código</th><th>Descrição</th><th>Principal</th></tr>"
                    for a in assuntos:
                        if isinstance(a, dict):
                            html += f"<tr><td>{a.get('codigo','')}</td><td>{a.get('descricao','')}</td><td>{a.get('principal','')}</td></tr>"
                    html += "</table>"

                # PARTES E REPRESENTANTES
                partes = detalhes.get("partes_representantes", {})
                if isinstance(partes, dict) and partes:
                    html += "<h5>Partes e Representantes</h5>"
                    html += "<table><tr><th>Autores</th><th>Réus</th></tr>"
                    autores = "<br>".join(partes.get("autores", []))
                    reus = "<br>".join(partes.get("reus", []))
                    html += f"<tr><td>{autores}</td><td>{reus}</td></tr></table>"

                # INFORMAÇÕES ADICIONAIS
                info = detalhes.get("informacoes_adicionais", {})
                if isinstance(info, dict) and info:
                    html += "<h5>Informações Adicionais</h5>"
                    html += "<table>"
                    for k, v in info.items():
                        html += f"<tr><th>{k}</th><td>{v}</td></tr>"
                    html += "</table>"

                # EVENTOS
                eventos = detalhes.get("eventos", [])
                if isinstance(eventos, list) and eventos:
                    html += "<h5>Eventos</h5>"
                    html += "<table><tr><th>Evento</th><th>Data/Hora</th><th>Descrição</th><th>Usuário</th><th>Documentos</th></tr>"
                    for e in eventos:
                        if isinstance(e, dict):
                            html += f"<tr><td>{e.get('evento','')}</td><td>{e.get('data_hora','')}</td><td>{e.get('descricao','')}</td><td>{e.get('usuario','')}</td><td>{e.get('documentos','')}</td></tr>"
                    html += "</table>"

        html += "</div>"

    html += "</body></html>"

    # Salvar o HTML
    output_file = OUTPUT_DIR / "visualizador_eproc.html"
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"✅ Visualizador gerado em '{output_file}'")
    except Exception as e:
        print(f"❌ Erro ao gerar visualizador: {e}")
