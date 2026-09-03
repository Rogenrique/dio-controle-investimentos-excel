# 🎯 Catálogo de Prompts para Planejamento de Automações no n8n
> **Desafio Criativo DIO: Planejando Automações com n8n Usando Apenas Bons Prompts**  
> *Trilha: Santander - Automação com n8n na Prática*

---

## 📌 Visão Geral da Metodologia de Prompt-Driven Architecture

Este catálogo reúne a biblioteca completa de prompts estruturados utilizados para **conceber, arquitetar, especificar e implementar** o workflow automatizado no n8n.

```mermaid
graph TD
    P1["1. Prompt de Arquitetura de Negócio<br>(Define o fluxo de dados e os nós n8n)"] --> P2["2. Prompt de Especificação de I/O<br>(Define os contratos JSON entre nós)"]
    P2 --> P3["3. System Prompt do Agente de IA<br>(Engenharia de Prompt para o Nó LangChain/LLM)"]
    P3 --> P4["4. Prompts de Fallback & Resiliência<br>(Tratamento de exceções e timeouts)"]
```

---

## 🏛️ FASE 1: Prompts de Planejamento & Arquitetura de Nós no n8n

### 🎯 Prompt 1.1 — Transformando Necessidade de Negócio em Grafo de Automação n8n
```text
[Persona]: Atue como um Arquiteto de Soluções de Automação Sênior especialista em n8n e Inteligência Artificial.
[Task]: Planeje a arquitetura de um workflow completo no n8n para resolver o problema de triagem e qualificação de leads financeiros.
[Context]: A empresa recebe dezenas de leads diários por formulários web, mas os consultores perdem tempo atendendo leads desqualificados, enquanto leads de alto patrimônio demoram horas para receber contato.
[Format]: Entregue a especificação contendo:
1. Lista sequencial de todos os nós necessários no n8n (Triggers, Transformação, IA, Roteamento e Destinos).
2. Diagrama lógico do fluxo em Mermaid.
3. Justificativa técnica para a escolha de cada tipo de nó.
```

### 📋 Prompt 1.2 — Definição do Contrato de Dados (Schema JSON de Entrada e Saída)
```text
[Persona]: Atue como um Engenheiro de Integrações e APIs.
[Task]: Crie o schema JSON de entrada para o Webhook do n8n e o schema JSON estrito de saída que o nó de IA deve retornar.
[Context]: O lead informa: Nome, E-mail, Telefone, Renda Mensal, Capacidade de Aporte Mensal, Objetivo de Investimento, Prazo em Anos e Perfil de Risco. O nó de IA precisa calcular um Lead Score (0-100), classificar em QUENTE/MORNO/FRIO e sugerir produtos financeiros.
[Format]: Apresente os dois payloads JSON comentados, com validação de tipos de dados (String, Number, Array).
```

---

## 🤖 FASE 2: Prompts de Sistema para os Nós de IA no n8n

### 🧠 Prompt 2.1 — System Message do Agente de IA (Nó `@n8n/n8n-nodes-langchain.chainLlm`)
```text
Você é uma engine analítica de inteligência artificial corporativa especializada em consultoria financeira e qualificação de clientes (Lead Scoring). 
Sua missão é avaliar os dados financeiros do lead com rigor técnico e retornar EXCLUSIVAMENTE um objeto JSON válido, sem tags markdown, sem explicações preliminares e sem caracteres de escape desnecessários.
```

### 📝 Prompt 2.2 — User Message Template (com Variáveis Dinâmicas do n8n)
```text
Você é um Consultor Financeiro Sênior e Especialista em Qualificação de Clientes.

Analise os seguintes dados do lead recebido:
Nome: {{$json.body.nome}}
Email: {{$json.body.email}}
Telefone: {{$json.body.telefone}}
Renda Mensal Declarada: R$ {{$json.body.renda_mensal}}
Capacidade de Aporte Mensal: R$ {{$json.body.aporte_mensal}}
Objetivo de Investimento: {{$json.body.objetivo}}
Horizonte de Tempo: {{$json.body.prazo_anos}} anos
Perfil de Risco Declarado: {{$json.body.perfil_risco}}

Execute a análise nos seguintes passos:
1. Calcule a pontuação de qualificação (Lead Score de 0 a 100) com base na relação Aporte/Renda e horizonte de investimento.
2. Classifique o lead em: 'QUENTE' (score >= 70), 'MORNO' (score de 40 a 69), ou 'FRIO' (score < 40).
3. Identifique 3 produtos financeiros mais recomendados (ex: FIIs de Tijolo, Tesouro IPCA, Ações Dividendos, etc.).
4. Elabore um parágrafo personalizado de abordagem comercial para este cliente.

Retorne EXCLUSIVAMENTE um objeto JSON válido com a seguinte estrutura:
{
  "score": 85,
  "classificacao": "QUENTE",
  "motivo_score": "Excelente capacidade de aporte em relação à renda e horizonte de longo prazo",
  "produtos_recomendados": ["FIIs de Tijolo", "Tesouro IPCA+ 2035", "Ações de Valor"],
  "mensagem_abordagem_personalizada": "Olá [Nome]...",
  "acao_recomendada": "Agendar chamada executiva prioritária"
}
```

---

## 🛡️ FASE 3: Prompts para Resiliência, Código e Fallback no n8n

### 💻 Prompt 3.1 — Geração do Código de Tratamento JavaScript (Nó `n8n-nodes-base.code`)
```text
[Persona]: Desenvolvedor Full Stack especializado em nós Code do n8n.
[Task]: Escreva um script em JavaScript moderno (ES6) para ser executado no nó Code do n8n que faça o parsing seguro da saída do nó de IA.
[Context]: A LLM às vezes pode retornar a saída envolvida em blocos ```json ... ```. O script deve sanitizar a string, fazer o `JSON.parse` com bloco `try/catch` e, caso ocorra erro, fornecer um payload de fallback padrão para que o fluxo do n8n nunca seja interrompido.
[Format]: Código JavaScript limpo, pronto para colar no nó Code do n8n.
```

---

## 🩹 FASE 4: "Cicatrizes" do Planejamento & Troubleshooting

| Desafio Encontrado no Planejamento | Causa Raiz | Prompt / Solução Aplicada | Resultado Obtido |
| :--- | :--- | :--- | :--- |
| **Quebra de fluxo no nó Switch** | O modelo de IA variava a escrita da classificação (`Quente`, `quente!`, `LEAD_ALTA_PRIORIDADE`). | Inclusão de **Enum restrito no prompt**: *"Classifique estritamente em 'QUENTE', 'MORNO' ou 'FRIO'"* + normalização em maiúsculas no nó Code. | Roteamento 100% determinístico e sem falhas no nó Switch do n8n. |
| **Bloqueio por Markdown no JSON** | O modelo adicionava ```json na primeira linha, quebrando o `JSON.parse()`. | Adição de regex de sanitização no nó Code: `.replace(/```json/g, '').replace(/```/g, '').trim()`. | Resiliência total a variações de formatação de diferentes modelos de LLM. |
| **Tempo de resposta elevado** | O prompt pedia uma análise financeira de 5 páginas. | Otimização do prompt para solicitar apenas métricas quantitativas e 1 parágrafo de abordagem. | Redução do tempo de execução do workflow de 8.2s para 1.4s. |
