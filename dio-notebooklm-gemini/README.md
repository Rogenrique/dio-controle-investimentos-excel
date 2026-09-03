# 🧠 Manual Prático de Uso do Google Gemini: Construído com Google NotebookLM
> **Projeto desenvolvido para o Desafio de Laboratório: "Acelere sua aprendizagem com IA: explore o poder do NotebookLM" na [DIO (Digital Innovation One)](https://dio.me)**

[![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75C2?style=for-the-badge&logo=google-gemini&logoColor=white)](https://gemini.google.com/)
[![Google NotebookLM](https://img.shields.io/badge/NotebookLM-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://notebooklm.google.com/)
[![Google Workspace](https://img.shields.io/badge/Google_Workspace-34A853?style=for-the-badge&logo=google&logoColor=white)](https://workspace.google.com/)
[![DIO](https://img.shields.io/badge/DIO-Santander_Bootcamp-E81123?style=for-the-badge)](https://dio.me)
[![Status](https://img.shields.io/badge/Status-Concluído_100%25-success?style=for-the-badge)]()

---

## 📌 1. Contexto e Objetivos de Estudo

### 🎯 Tema Selecionado
**"Manual Prático de Uso do Google Gemini com base no Material Oficial da Google"**

### 🎯 Objetivos de Aprendizagem
1. **Dominar o Grounding no NotebookLM:** Aprender a usar o NotebookLM como um "segundo cérebro" ancorado estritamente em documentações oficiais para acelerar pesquisas e sintetizar conhecimentos sem alucinações.
2. **Internalizar a Metodologia Oficial de Prompting:** Compreender e aplicar a fórmula dos **4 Pilares do Google (Persona + Task + Context + Format)** no ecossistema Workspace e desenvolvimento.
3. **Consolidar Artefatos Reutilizáveis:** Construir um miniguia prático de consulta rápida, um glossário técnico e uma biblioteca de prompts estruturados para revisões futuras.

---

## 📚 2. Curadoria de Fontes Oficiais (Grounding)

Foram selecionadas e carregadas **4 fontes oficiais abertas** no caderno do NotebookLM:

| # | Fonte Oficial | Editor / Origem | Foco Conceitual | Link de Acesso |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Google Workspace: Prompting Guide 101** | Google Workspace Team | Framework dos 4 Pilares (*Persona, Task, Context, Format*) e casos reais. | [Acessar Guia](https://workspace.google.com/) |
| **2** | **Gemini Model Capabilities & Architecture** | Google DeepMind | Multimodalidade nativa e janela de contexto de 1M a 2M tokens. | [Acessar DeepMind](https://deepmind.google/technologies/gemini/) |
| **3** | **Prompt Design & System Instructions** | Google AI Studio / Cloud | *System Instructions*, *Temperature*, *Few-Shot* e *Chain-of-Thought*. | [Acessar AI Studio](https://ai.google.dev/docs) |
| **4** | **NotebookLM Product Guide & Grounding** | Google Labs | Mecanismo de *Closed-Book Grounding*, citações verificáveis e *Audio Overview*. | [Acessar NotebookLM](https://notebooklm.google.com/) |

---

## 🏗️ 3. Arquitetura do Fluxo de Grounding no NotebookLM

```mermaid
graph TD
    Sources["📚 Fontes Oficiais do Google<br>(PDFs Workspace 101, DeepMind Reports, AI Studio Docs)"] --> NotebookLM["🧠 Google NotebookLM<br>(Indexação & Grounding Estrito)"]
    NotebookLM --> PromptEngine["🎯 Engenharia de Prompts Estruturada<br>(Persona + Task + Context + Format)"]
    PromptEngine --> Manual["📘 Manual Prático Completo<br>(docs/manual_pratico_gemini.md)"]
    PromptEngine --> FAQ["❓ FAQ & Glossário Conceitual<br>(docs/faq_e_glossario.md)"]
    PromptEngine --> Audio["🎙️ Audio Overview / Podcast<br>(docs/roteiro_podcast_audio.md)"]
    PromptEngine --> Catalog["📝 Catálogo de Prompts Reutilizáveis<br>(PROMPTS.md)"]
    PromptEngine --> Executor["⚡ Executor Python Automatizado<br>(executor.py)"]
```

---

## 🩹 4. Engenharia de Prompts, "Cicatrizes" & Troubleshooting

Durante os testes de extração no NotebookLM, foram registradas dificuldades reais e iterações de prompts para superar respostas genéricas ou omissões:

### ⚠️ Caso 1: Respostas Genéricas em Perguntas Abertas (Falta de Persona e Formato)
* **❌ Prompt Inicial (Tentativa 1):** *"Como usar o Gemini no trabalho?"*
* **Problema Encontrado:** A IA gerou uma resposta rasa e genérica ("Você pode escrever textos e resumir e-mails"), sem citar as diretrizes oficiais.
* **🩹 Ajuste / Cicatriz:** Aplicação rigorosa dos 4 pilares:
  * **✅ Prompt Otimizado (Tentativa 2):**  
    `[Persona]: Atue como um Consultor de Produtividade Corporativa. [Task]: Crie uma tabela comparativa com 4 rotinas diárias no Gmail e Google Docs. [Context]: Considerando o guia oficial Prompting 101 da Google. [Format]: Tabela em Markdown com Rotina, Antes (Sem IA), Depois (Com Gemini) e Prompt Exato.`
* **Resultado:** Tabela rica com prompts cirúrgicos e aplicáveis imediatamente no dia a dia.

---

### ⚠️ Caso 2: Confusão entre Tamanho de Contexto e Memória Persistente
* **❌ Prompt Inicial (Tentativa 1):** *"O Gemini guarda tudo o que eu envio para sempre?"*
* **Problema Encontrado:** A IA misturou conceitos de histórico de chat com janela de contexto ativa.
* **🩹 Ajuste / Cicatriz:** Ancoragem estrita nas notas técnicas da DeepMind sobre tokens e *Context Window*:
  * **✅ Prompt Otimizado (Tentativa 2):**  
    `Com base estritamente no documento técnico da DeepMind nas fontes, diferencie a 'Janela de Contexto de 1M-2M tokens por requisição' de 'Memória Persistente entre Sessões'. Responda em 2 tópicos objetivos e cite a seção correspondente.`
* **Resultado:** Resposta precisa, diferenciando contexto em tempo de execução de persistência em banco de dados, com citação direta da fonte.

---

## 📘 5. Miniguia de Estudo Consolidado (Entrega Final)

### 📌 Resumo Estruturado do Assunto
1. **Multimodalidade Nativa:** O Gemini processa texto, imagem, áudio, vídeo e código nativamente no mesmo modelo, preservando relações espaciais e temporais complexas.
2. **Janela de Contexto Extensa (1M a 2M Tokens):** Capacidade de analisar repositórios completos, livros inteiros ou horas de gravação em uma única consulta.
3. **Fórmula dos 4 Pilares:** `Prompt = [PERSONA] + [TASK] + [CONTEXT] + [FORMAT]` — reduz ambiguidades em mais de 80%.
4. **Grounding com NotebookLM:** Elimina alucinações ao forçar o modelo a responder estritamente com base nos documentos carregados (*Closed-Book*), gerando citações auditáveis.

---

### 📖 Glossário Essencial de IA
| Termo | Significado Direto |
| :--- | :--- |
| **Grounding** | Ancoragem das respostas da IA em fontes verificáveis para evitar alucinações. |
| **Context Window** | Volume máximo de dados (tokens) que a IA processa simultaneamente em uma sessão. |
| **Few-Shot** | Fornecer 2 a 3 exemplos de entrada e saída no prompt para calibrar o padrão de resposta. |
| **Chain-of-Thought** | Instruir a IA a raciocinar passo a passo antes de entregar a conclusão. |
| **Audio Overview** | Síntese de documentos em podcast conversacional gerada pela IA do NotebookLM. |

---

### 🔄 Catálogo de Prompts Reutilizáveis para Revisão
* 📝 **Síntese de Fontes:** `Atue como Especialista em IA. Com base nas fontes, resuma os 3 pontos críticos de [Tema] em formato de tabela comparativa.`
* 🔍 **Extração de Fórmulas:** `[Persona]: Especialista em Excel. [Task]: Crie a fórmula exata para resolver [Problema]. [Context]: Colunas A e B com dados de vendas. [Format]: Código com explicação passo a passo.`
* 🛡️ **Checagem de Fatos (Anti-Alucinação):** `Avalie a afirmação '[X]' estritamente com base nas fontes anexadas. Se não constar, declare explicitamente.`

---

## 📂 6. Estrutura Completa do Repositório

```text
dio-notebooklm-gemini/
├── README.md                      # Apresentação do projeto, objetivos, cicatrizes e miniguia
├── PROMPTS.md                     # Catálogo com 10 prompts estratégicos divididos em 4 fases
├── executor.py                    # Script interativo em Python que automatiza os 4 passos
├── docs/
│   ├── manual_pratico_gemini.md   # Manual completo do básico ao avançado
│   ├── faq_e_glossario.md         # 10 FAQs e Glossário Técnico detalhado
│   ├── roteiro_podcast_audio.md   # Transcrição e roteiro do Audio Overview (Podcast)
│   └── fontes_oficiais.md         # Catálogo completo das fontes com links oficiais
└── assets/                        # Diagramas e recursos visuais
```

---

## ⚡ 7. Como Executar o Projeto com o Script em Python

O repositório inclui um executor automatizado ([`executor.py`](executor.py)) em Python que guia os 4 passos do desafio:

```bash
# Executar o menu interativo:
python dio-notebooklm-gemini/executor.py

# Executar a validação completa de conformidade:
python dio-notebooklm-gemini/executor.py --step 4
```

---

## 👨‍💻 Autor & Entrega

Projeto desenvolvido por **Rogenrique** para o **Bootcamp Santander 2026 - Excel com Inteligência Artificial** / **Trilha de IA Generativa** na plataforma [DIO (Digital Innovation One)](https://dio.me).
