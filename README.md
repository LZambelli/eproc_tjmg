# 🧾 Consulta Pública EPROC - TJMG

Este projeto realiza a **consulta pública de processos judiciais** no sistema **EPROC do Tribunal de Justiça de Minas Gerais (TJMG)**, de forma automatizada.  
Ele faz o **web scraping** das páginas públicas e organiza os dados em **arquivos JSON estruturados**, que podem ser importados por outros sistemas, bancos de dados ou visualizados em um **visualizador HTML interativo**.

---

## 🏗️ Estrutura do Projeto

```
📂 eproc-tjmg-scraper/
├── main.py
├── entities.py
├── controllers/
│   └── scraper_controller.py
├── gateways/
│   └── eproc_gateway.py
├── views/
│   └── visualizador.py
├── output/
│   ├── resultado_eproc.json
│   └── visualizador.html
├── input/
└── logs/
    └── execucao.log
```

---

## ⚙️ Funcionalidades

✅ Consulta automática de nomes no portal EPROC  
✅ Extração detalhada das informações:
- **Capa do Processo**
- **Assuntos**
- **Partes e Representantes**
- **Informações Adicionais**
- **Eventos e movimentações**

✅ Tratamento completo de:
- Nomes não encontrados
- Casos sem registros
- Codificação de caracteres acentuados

✅ Geração automática de:
- Arquivo **JSON estruturado** (`output/resultado_eproc.json`)
- Arquivo **HTML de visualização** (`output/visualizador.html`)
- Registro de logs (`logs/execucao.log`)

✅ Busca a lista de nomes para consulta na pasta input
---

## 💻 Execução

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Execute o programa principal:**
   ```bash
   python main.py
   ```

3. **Escolha uma opção no menu inicial:**
   ```
   ===========================================
      CONSULTA PÚBLICA EPROC - TJMG
   ===========================================
   1 - Buscar dados da lista atual
   2 - Informar um novo nome para consulta

   Nomes na lista atual:
   RICARDO DE JESUS DIAS SOUZA,
   JOAO PEDRO,
   CAMILLA PASSOS SANTOS
   ===========================================
   ```

4. O programa fará a consulta e salvará os resultados no arquivo:
   ```
   output/resultado_eproc.json
   ```

---

## 📊 Estrutura do Arquivo JSON

Exemplo simplificado:
```json
{
  "RICARDO JESUS DIAS SOUZA": [
    {
      "nome_encontrado": "RICARDO JESUS DIAS SOUZA",
      "cpf_cnpj": "577.**********",
      "processos": [
        {
          "numero": "1068956-36.2025.8.17.0029",
          "detalhes": {
            "capa_processo": {...},
            "assuntos": [...],
            "partes_representantes": {...},
            "informacoes_adicionais": {...},
            "eventos": [...]
          }
        }
      ]
    }
  ]
}
```

---

## 🧩 Integração com Outros Sistemas

O arquivo `resultado_eproc.json` pode ser **importado diretamente** para:
- Bancos de dados relacionais ou NoSQL  
- APIs internas  
- Ferramentas de Business Intelligence (Power BI, Tableau, etc.)  
- Processos automatizados de RPA ou ETL  

---

## 🖥️ Visualizador HTML

Além do JSON, o projeto gera automaticamente um **visualizador HTML formatado**:
```
output/visualizador.html
```

Nele, os dados são exibidos de forma organizada e próxima ao layout original do site, com seções para:
- Capa do Processo  
- Assuntos  
- Partes e Representantes  
- Informações Adicionais  
- Eventos e Movimentações  

Basta abrir o arquivo HTML no navegador para consultar os resultados de forma amigável.

---

## 🪵 Logs

Os registros de execução e possíveis erros são gravados automaticamente em:
```
logs/execucao.log
```

Cada execução contém data, hora, status da operação e eventuais falhas detectadas.

---

## 🧠 Arquitetura Limpa

O projeto segue os princípios da **Arquitetura Limpa (Clean Architecture)**:
- **Entities**: Representação das entidades e modelos de domínio.  
- **Gateways**: Responsáveis pela comunicação externa (requisições HTTP, scraping).  
- **Controllers**: Orquestram as operações e implementam as regras de negócio.  
- **Views**: Responsáveis pela visualização (HTML, relatórios).  
- **Main**: Ponto de entrada que integra todas as camadas.  

---

## 📦 Saídas

| Tipo | Local | Descrição |
|------|--------|------------|
| JSON | `output/resultado_eproc.json` | Dados estruturados e integráveis |
| HTML | `output/visualizador.html` | Visualização dos dados formatada |
| LOG | `logs/execucao.log` | Registro de execução e erros |

---

## 🧑‍💻 Autor

**Luciano Zambelli**  
Desenvolvedor e analista de automação RPA  
Projeto acadêmico e técnico com fins de aprendizado e demonstração de integração com sistemas públicos.

---

## ⚠️ Aviso Legal

Este projeto realiza consultas em páginas públicas do **TJMG - EPROC** e não armazena, altera ou distribui informações confidenciais.  
O uso deve respeitar os **termos de uso do portal** e as **leis de proteção de dados vigentes**.
