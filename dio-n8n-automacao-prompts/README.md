# ⚡ Planejando Automações com n8n Usando Apenas Bons Prompts
> **Projeto desenvolvido para o Desafio Criativo: "Planejando Automações com n8n Usando Apenas Bons Prompts" da Trilha Santander - Automação com n8n na [DIO (Digital Innovation One)](https://dio.me)**

[![n8n](https://img.shields.io/badge/n8n-Workflow_Automation-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)](https://n8n.io/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o_Mini-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-Model_API-8E75C2?style=for-the-badge&logo=google-gemini&logoColor=white)](https://gemini.google.com/)
[![Python](https://img.shields.io/badge/Python_3.12-Testing_Suite-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![DIO](https://img.shields.io/badge/DIO-Santander_Bootcamp-E81123?style=for-the-badge)](https://dio.me)
[![Status](https://img.shields.io/badge/Status-Concluído_100%25-success?style=for-the-badge)]()

---

## 📌 1. Visão Geral e Cenário de Negócio

### 🎯 O Desafio
Em empresas de consultoria e serviços financeiros, dezenas de potenciais clientes (leads) preenchem formulários de contato todos os dias. No entanto:
1. **Perda de Tempo Comercial:** Consultores perdem até 70% do tempo fazendo triagem manual de leads com baixo alinhamento ou sem capacidade de investimento.
2. **Tempo de Resposta Lento (SLA):** Leads de alto patrimônio (*High-Net-Worth*) demoram horas para receber contato, reduzindo a taxa de conversão em mais de 60%.
3. **Falta de Personalização:** As respostas automáticas padrão de formulários são genéricas e frias.

### 💡 A Solução: Arquitetura Orientada a Prompts no n8n (*Prompt-Driven Automation*)
Este projeto demonstra como **utilizar engenharia de prompts de alto nível** para conceber, desenhar e implementar um **Agente Autônomo de Qualificação e Triagem Inteligente no n8n**:
- 📥 **Ingresso Instantâneo:** Webhook recebe os dados do lead em tempo real.
- 🧠 **Agente IA com LLM (GPT-4o-mini / Gemini):** Avalia a relação Aporte/Renda, horizonte temporal e perfil de risco, atribuindo um **Lead Score (0-100)** e gerando uma abordagem sob medida.
- 🔀 **Roteamento Inteligente (Switch):** Leads Quentes disparam alertas urgentes para o time comercial no Telegram/Slack e geram e-mails personalizados instantâneos; Leads Frios e Mornos entram em réguas de nutrição.
- 📊 **Persistência Central:** Gravação automática em planilha Google Sheets e resposta síncrona HTTP.

---

## 🏗️ 2. Arquitetura do Workflow no n8n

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

## 🏛️ 3. A Metodologia de Engenharia de Prompts Aplicada

Todo o workflow foi planejado através de **4 camadas de prompts especializados** documentados em [`PROMPTS.md`](PROMPTS.md):

1. **Meta-Prompts de Arquitetura:** Prompts que traduzem regras de negócio em especificações de nós e conectores do n8n.
2. **System Prompts de Extração Estruturada:** Instruções mestras que forçam o modelo de IA a responder em formato JSON estrito, sem markdown ou alucinações.
3. **Prompts Dinâmicos com Variáveis n8n (`{{$json.body}}`):** Injeção contextual de variáveis de formulário diretamente no prompt da LLM.
4. **Prompts de Resiliência e Fallback:** Código JavaScript gerado via IA para tratamento de falhas e garantia de disponibilidade do pipeline.

---

## 📂 4. Estrutura do Repositório

```text
dio-n8n-automacao-prompts/
├── README.md                                          # Apresentação do projeto e visão de negócio
├── PROMPTS.md                                         # Catálogo completo de prompts de planejamento e sistema
├── simulador_webhook.py                               # Script Python para testar e simular leads no webhook
├── workflows/
│   └── workflow_qualificacao_leads_ia.json            # Arquivo JSON do workflow pronto para importar no n8n
├── docs/
│   ├── guia_implementacao_n8n.md                      # Guia passo a passo de importação e credenciais
│   └── especificacao_tecnica_arquitetura.md           # Especificação técnica e contratos de dados
└── assets/                                            # Diagramas e prints de tela
```

---

## 🚀 5. Como Importar e Executar no n8n

### Passo 1: Importar o JSON no n8n
1. No seu n8n, crie um novo workflow em branco.
2. Clique no menu superior direito `...` ➔ **"Import from File"**.
3. Selecione [`workflows/workflow_qualificacao_leads_ia.json`](workflows/workflow_qualificacao_leads_ia.json) (ou copie e cole o JSON).

### Passo 2: Configurar Credenciais
- Adicione sua chave de API no nó **Modelo de IA (OpenAI / Gemini)**.
- Conecte suas contas no nó do **Google Sheets** e **Telegram / Email**.

### Passo 3: Testar com o Simulador em Python
Execute o script de teste incluído no repositório para disparar 3 leads de teste para o seu n8n:

```bash
python dio-n8n-automacao-prompts/simulador_webhook.py --url http://localhost:5678/webhook-test/novo-lead-financeiro
```

---

## 👨‍💻 Autor & Entrega

Projeto desenvolvido por **Rogenrique** para o **Bootcamp Santander - Automação com n8n** na plataforma [DIO (Digital Innovation One)](https://dio.me).
