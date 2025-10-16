import time
from typing import List, Dict
from gateways.eproc_gateway import BASE_URL, get_html_post, get_html_get
from entities import Parte, Processo


def consultar_nome(nome: str) -> List[Dict]:
    url = BASE_URL + "externo_controlador.php"
    params = {
        "acao": "processo_consulta_publica",
        "acao_origem": "",
        "acao_retorno": "processo_consulta_publica",
    }
    data = {
        "hdnInfraTipoPagina": "1",
        "sbmNovo": "Consultar",
        "txtStrParte": nome,
        "chkFonetica": "N",
        "hdnInfraSelecoes": "Infra",
    }

    soup = get_html_post(url, params, data)

    if soup.find("label", string="Nenhum registro encontrado."):
        return []

    tabela = soup.find("table", class_="infraTable")
    if not tabela:
        return []

    resultados = []
    for tr in tabela.find_all("tr")[1:]:
        cols = tr.find_all("td")
        if len(cols) >= 2:
            link_tag = cols[0].find("a")
            if not link_tag:
                continue
            link = BASE_URL + link_tag["href"].replace("&amp;", "&")
            nome_encontrado = link_tag.get_text(strip=True)
            cpf_cnpj = cols[1].get_text(strip=True)
            resultados.append(Parte(nome_encontrado, cpf_cnpj, link).__dict__)

    return resultados


def filtrar_nome_exato(nome_consulta, resultados):
    nome_consulta_normalizado = nome_consulta.strip().upper()
    resultados_filtrados = []

    for r in resultados:
        nome_resultado = r["nome"].strip().upper()
        if len(nome_resultado) == len(nome_consulta_normalizado) and nome_resultado == nome_consulta_normalizado:
            resultados_filtrados.append(r)

    return resultados_filtrados


def listar_processos(link_detalhes: str) -> List[Dict]:
    soup = get_html_get(link_detalhes)
    tabela = soup.find("table", class_="infraTable")
    if not tabela:
        return []

    processos = []
    for tr in tabela.find_all("tr")[1:]:
        cols = tr.find_all("td")
        if len(cols) < 1:
            continue
        link_tag = cols[0].find("a")
        if not link_tag:
            continue
        numero = link_tag.get_text(strip=True)
        link = BASE_URL + link_tag["href"].replace("&amp;", "&")
        processos.append(Processo(numero, link).__dict__)

    return processos


def detalhes_processo(link_processo: str) -> Dict:
    soup = get_html_get(link_processo)
    div = soup.find("div", id="divInfraAreaProcesso")
    if not div:
        return {}

    dados = {}

    # CAPA
    capa = {}
    campos = {
        "numero": "txtNumProcesso",
        "data_autuacao": "txtAutuacao",
        "situacao": "txtSituacao",
        "orgao_julgador": "txtOrgaoJulgador",
        "juiz": "txtMagistrado",
        "classe": "txtClasse",
    }
    for campo, id_ in campos.items():
        el = div.find("span", id=id_)
        capa[campo] = el.get_text(strip=True) if el else None
    dados["capa_processo"] = capa

    # ASSUNTOS
    assuntos = []
    tabela_assuntos = div.find("fieldset", id="fldAssuntos")
    if tabela_assuntos:
        tabela = tabela_assuntos.find("table")
        if tabela:
            for tr in tabela.find_all("tr")[1:]:
                cols = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
                if len(cols) >= 3:
                    assuntos.append({
                        "codigo": cols[0],
                        "descricao": cols[1],
                        "principal": cols[2],
                    })
    dados["assuntos"] = assuntos

    # PARTES
    partes = {"autores": [], "reus": []}
    tabela_partes = div.find("fieldset", id="fldPartes")
    if tabela_partes:
        tabela = tabela_partes.find("table")
        if tabela:
            for tr in tabela.find_all("tr")[1:]:
                cols = tr.find_all("td")
                if len(cols) >= 2:
                    autores = cols[0].get_text(" ", strip=True)
                    reus = cols[1].get_text(" ", strip=True)
                    if autores:
                        partes["autores"].append(autores)
                    if reus:
                        partes["reus"].append(reus)
    dados["partes_representantes"] = partes

    # INFORMAÇÕES ADICIONAIS
    info_adicionais = {}
    fld_info = div.find("fieldset", id="fldInformacoesAdicionais")
    if fld_info:
        for tr in fld_info.find_all("tr"):
            tds = tr.find_all("td")
            for i in range(0, len(tds), 2):
                if i + 1 < len(tds):
                    chave = tds[i].get_text(strip=True).replace(":", "")
                    valor = tds[i + 1].get_text(strip=True)
                    if chave:
                        info_adicionais[chave] = valor
    dados["informacoes_adicionais"] = info_adicionais

    # EVENTOS
    eventos = []
    tabelas = div.find_all("table", class_="infraTable")
    if tabelas:
        tabela_eventos = tabelas[-1]
        for tr in tabela_eventos.find_all("tr")[1:]:
            cols = tr.find_all("td")
            if len(cols) >= 5:
                eventos.append({
                    "evento": cols[0].get_text(strip=True),
                    "data_hora": cols[1].get_text(strip=True),
                    "descricao": cols[2].get_text(" ", strip=True),
                    "usuario": cols[3].get_text(strip=True),
                    "documentos": cols[4].get_text(" ", strip=True),
                })
    dados["eventos"] = eventos

    return dados
