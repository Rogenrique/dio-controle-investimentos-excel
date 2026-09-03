# 🧠 Manual Prático de Uso do Google Gemini: Construído com Google NotebookLM
> **Projeto desenvolvido para o Desafio de Laboratório: "Acelere sua aprendizagem com IA: explore o poder do NotebookLM" na [DIO (Digital Innovation One)](https://dio.me)**

[![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75C2?style=for-the-badge&logo=google-gemini&logoColor=white)](https://gemini.google.com/)
[![Google NotebookLM](https://img.shields.io/badge/NotebookLM-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://notebooklm.google.com/)
[![Google Workspace](https://img.shields.io/badge/Google_Workspace-34A853?style=for-the-badge&logo=google&logoColor=white)](https://workspace.google.com/)
[![DIO](https://img.shields.io/badge/DIO-Santander_Bootcamp-E81123?style=for-the-badge)](https://dio.me)
[![Status](https://img.shields.io/badge/Status-Concluído_100%25-success?style=for-the-badge)]()

---

## 📌 Visão Geral do Desafio DIO

Este projeto foi desenvolvido como entrega prática para o laboratório **"Acelere sua aprendizagem com IA: explore o poder do NotebookLM"** na **Digital Innovation One (DIO)**.

O objetivo do desafio é utilizar a ferramenta **Google NotebookLM** como uma engine de **aprendizagem acelerada e segundo cérebro** (*Grounding AI*), transformando documentações técnicas extensas em um **Manual Prático e Aplicável** de alta fidelidade técnica, sem risco de alucinações.

### 🎯 Tema Selecionado
**"Manual Prático de Uso do Google Gemini com base no Material Oficial da Google"**, cobrindo o ecossistema Gemini (Flash vs. Pro), a metodologia de 4 pilares do Google Workspace, multimodalidade e técnicas avançadas de engenharia de prompts.

---

## 🏗️ Arquitetura do Fluxo de Grounding no NotebookLM

```mermaid
graph TD
    Sources["📚 Fontes Oficiais do Google<br>(PDFs Workspace 101, DeepMind Reports, AI Studio Docs)"] --> NotebookLM["🧠 Google NotebookLM<br>(Indexação & Grounding Estrito)"]
    NotebookLM --> PromptEngine["🎯 Engenharia de Prompts Estruturada<br>(Persona + Task + Context + Format)"]
    PromptEngine --> Manual["📘 Manual Prático Completo<br>(docs/manual_pratico_gemini.md)"]
    PromptEngine --> FAQ["❓ FAQ & Glossário Conceitual<br>(docs/faq_e_glossario.md)"]
    PromptEngine --> Audio["🎙️ Audio Overview / Podcast<br>(docs/roteiro_podcast_audio.md)"]
    PromptEngine --> Catalog["📝 Catálogo de Prompts Reutilizáveis<br>(PROMPTS.md)"]
```

---

## 🏛️ A Metodologia dos 4 Pilares da Google

A espinha dorsal de todo o projeto é a metodologia oficial de prompting documentada pela Google:

| Pilar | Descrição Oficial | Exemplo Prático |
| :--- | :--- | :--- |
| **👤 Persona** | Quem a IA deve representar (tom, especialidade e nível técnico). | *"Atue como um Engenheiro de Prompt Sênior e Especialista em Cloud..."* |
| **🎯 Task** | O que a IA deve fazer (verbo imperativo de ação direta). | *"Crie um relatório de comparação técnica entre arquiteturas..."* |
| **🌐 Context** | Cenário, dados de suporte, regras de negócio e restrições. | *"Considerando um banco de dados relacional de 2TB com downtime < 2h..."* |
| **📋 Format** | A estrutura de entrega desejada (tabela, JSON, markdown, tópicos). | *"Apresente o resultado em uma tabela Markdown comparando Prós, Contras e Custos."* |

---

## 📂 Estrutura do Repositório

```text
dio-notebooklm-gemini/
├── README.md                      # Apresentação do projeto e alinhamento com a DIO
├── PROMPTS.md                     # Catálogo de prompts estratégicos divididos em 4 fases
├── docs/
│   ├── manual_pratico_gemini.md   # Manual completo do básico ao avançado
│   ├── faq_e_glossario.md         # 10 FAQs e Glossário Técnico de IA
│   ├── roteiro_podcast_audio.md   # Estrutura e transcrição do Audio Overview
│   └── fontes_oficiais.md         # Catálogo de fontes do Google com links
└── assets/                        # Diagramas e recursos visuais
```

---

## 📑 Navegação Rápida pelos Artefatos Gerados

1. 📘 [**Manual Prático de Uso do Gemini**](docs/manual_pratico_gemini.md): Guia passo a passo com comparativos de modelos, aplicações no Gmail, Docs, Sheets, Slides e técnicas avançadas (Few-Shot, CoT).
2. 🎯 [**Catálogo de Prompts (PROMPTS.md)**](PROMPTS.md): Biblioteca pronta para copiar e colar com prompts para estudo, produtividade e auditoria de fontes.
3. ❓ [**FAQ & Glossário Técnico**](docs/faq_e_glossario.md): Dúvidas frequentes respondidas com base nas fontes e glossário de termos essenciais (Grounding, Tokens, Context Window, etc.).
4. 🎙️ [**Roteiro do Audio Overview (Podcast)**](docs/roteiro_podcast_audio.md): Transcrição e roteiro da visão geral em áudio sintetizada pelo NotebookLM.
5. 📚 [**Fontes Oficiais Catalogadas**](docs/fontes_oficiais.md): Lista detalhada de todos os whitepapers e documentações do Google ingeridas no caderno.

---

## 🚀 Como Replicar este Projeto no seu NotebookLM

1. Acesse o [Google NotebookLM](https://notebooklm.google.com/) com sua conta Google.
2. Crie um novo caderno: **"Manual Prático Google Gemini - Material Oficial"**.
3. Adicione as fontes oficiais descritas em [`docs/fontes_oficiais.md`](docs/fontes_oficiais.md).
4. Utilize os prompts catalogados em [`PROMPTS.md`](PROMPTS.md) para gerar suas próprias análises e roteiros.
5. Acesse o **Notebook Guide** e clique em **"Generate"** no *Audio Overview* para ouvir o podcast gerado pela IA.

---

## 👨‍💻 Autor & Entrega

Projeto desenvolvido por **Rogenrique** para o **Bootcamp Santander 2026 - Excel com Inteligência Artificial** / **Trilha de IA Generativa** na plataforma [DIO (Digital Innovation One)](https://dio.me).
