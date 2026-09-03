# 🏛️ Especificação Técnica da Arquitetura do Workflow no n8n

Este documento define a arquitetura técnica, fluxo de dados e contratos de entrada/saída de cada nó que compõe o pipeline de automação inteligente no **n8n**.

---

## 📊 1. Diagrama Detalhado de Nós e Conexões (Mermaid)

```mermaid
flowchart TD
    subgraph INGRESSO ["1. Camada de Ingresso"]
        W1["📥 Webhook: Entrada de Novo Lead<br>(POST /novo-lead-financeiro)"]
    end

    subgraph IA_ENGINE ["2. Camada de Inteligência Artificial"]
        LLM["🧠 Modelo LLM (GPT-4o-mini / Gemini)<br>Temp: 0.2"] -.-> AI["🤖 Agente IA: Análise & Score<br>(LangChain LLM Chain)"]
        W1 --> AI
    end

    subgraph PROCESSAMENTO ["3. Camada de Normalização & Lógica"]
        AI --> CODE["💻 Code: Normalização & Parser<br>(JavaScript ES6 com Fallback)"]
        CODE --> SWITCH{"🔀 Switch: Roteador por Prioridade"}
    end

    subgraph EXECUCAO ["4. Camada de Ações & Integrações"]
        SWITCH -- "Rota 1: QUENTE (Score >= 70)" --> GS["📊 Google Sheets<br>(Registro Central)"]
        SWITCH -- "Rota 1: QUENTE (Score >= 70)" --> TEL["⚡ Telegram / Slack<br>(Alerta Imediato Comercial)"]
        SWITCH -- "Rota 2: MORNO (Score 40-69)" --> GS
        SWITCH -- "Rota 3: FRIO (Score < 40)" --> GS

        GS --> MAIL["✉️ Email / Gmail<br>(Proposta Personalizada via IA)"]
        TEL --> RESP["🌐 Resposta Webhook Síncrona<br>(Status 200 OK + JSON Score)"]
    end

    style INGRESSO fill:#e1f5fe,stroke:#0288d1,stroke-width:2px
    style IA_ENGINE fill:#ede7f6,stroke:#512da8,stroke-width:2px
    style PROCESSAMENTO fill:#fff3e0,stroke:#f57c00,stroke-width:2px
    style EXECUCAO fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
```

---

## 📑 2. Especificação Individual de Cada Nó

### Nó 1: `Webhook: Entrada de Novo Lead`
* **Tipo n8n:** `n8n-nodes-base.webhook`
* **Método:** `POST`
* **Caminho:** `novo-lead-financeiro`
* **Payload de Entrada Esperado:**
```json
{
  "nome": "Mariana Souza",
  "email": "mariana.souza@exemplo.com",
  "telefone": "(11) 97123-4567",
  "renda_mensal": 18000.00,
  "aporte_mensal": 5000.00,
  "objetivo": "Crescimento patrimonial e dividendos",
  "prazo_anos": 10,
  "perfil_risco": "Moderado"
}
```

---

### Nó 2 & 3: `Modelo de IA` + `Agente IA: Análise & Score`
* **Tipo n8n:** `@n8n/n8n-nodes-langchain.chainLlm` conectado ao `@n8n/n8n-nodes-langchain.lmChatOpenAi`
* **Parâmetros:** `Temperature: 0.2` (baixo grau de aleatoriedade para garantir respostas estruturadas determinísticas).
* **Payload de Saída da IA (JSON Estrito):**
```json
{
  "score": 88,
  "classificacao": "QUENTE",
  "motivo_score": "Capacidade de aporte de 27.7% da renda com horizonte de 10 anos",
  "produtos_recomendados": [
    "Fundos Imobiliários de Tijolo (Logística e Shoppings)",
    "Tesouro IPCA+ 2035 com juros semestrais",
    "Ações pagadoras de dividendos perenes"
  ],
  "mensagem_abordagem_personalizada": "Olá Mariana, identificamos que o seu perfil moderado com capacidade de aporte de R$ 5.000/mês é ideal para construir uma carteira focada em proventos recorrentes!",
  "acao_recomendada": "Contato prioritário por consultor especialista em FIIs"
}
```

---

### Nó 4: `Code: Normalização & Parser de Dados`
* **Tipo n8n:** `n8n-nodes-base.code`
* **Linguagem:** JavaScript (ES6)
* **Função Técnica:**
  - Extrai dados originais do lead e resultado da IA.
  - Remove delimitadores Markdown se presentes (` ```json `).
  - Executa `JSON.parse()` com proteção `try/catch`.
  - Concatena listas de produtos em strings legíveis para planilhas.
  - Injeta timestamp UTC de registro.

---

### Nó 5: `Switch: Roteador por Prioridade de Lead`
* **Tipo n8n:** `n8n-nodes-base.switch`
* **Regras de Roteamento:**
  - **Saída 0 (`QUENTE`):** Score >= 70 ➔ Dispara alerta instantâneo para a equipe de vendas e grava na planilha.
  - **Saída 1 (`MORNO`):** Score 40 a 69 ➔ Grava na planilha e adiciona na régua de nutrição de e-mails.
  - **Saída 2 (`FRIO`):** Score < 40 ➔ Grava na planilha para análise futura.

---

### Nó 6, 7 & 8: `Google Sheets`, `Email Send` & `Telegram Alert`
* **Google Sheets:** Adiciona uma nova linha com os dados normalizados do cliente e o score gerado pela IA.
* **Email Send:** Envia um e-mail com design moderno contendo a mensagem personalizada pela IA para o endereço do lead.
* **Telegram / Slack:** Notifica os consultores no canal comercial com detalhes do lead quente para contato em menos de 5 minutos.
