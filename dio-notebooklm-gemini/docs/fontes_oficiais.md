# 📚 Fontes Oficiais do Google para Grounding no NotebookLM

Este documento cataloga as fontes oficiais da Google utilizadas para alimentar o caderno no **Google NotebookLM**, garantindo respostas 100% ancoradas em documentações oficiais e livres de alucinações.

---

## 📑 Relação de Fontes Catalogadas

### 1. 📘 Google Workspace: Prompting Guide 101
* **Autor / Editor:** Google Workspace Product Team
* **Formato Original:** Whitepaper Oficial / Guia de Referência
* **Link Oficial:** [Google Workspace Prompting Guide](https://workspace.google.com/)
* **Resumo Conceitual:** Apresenta o framework oficial dos **4 Pilares de um Prompt Eficaz**:
  1. **Persona (Quem):** Papel ou especialista que a IA deve assumir.
  2. **Task (O quê):** Ação imperativa direta a ser executada.
  3. **Context (Cenário/Dados):** Background, regras de negócio e restrições.
  4. **Format (Como):** Estrutura da resposta (tabela, markdown, tópicos, JSON, tom de voz).
* **Casos de Uso Cobertos:** Redação de e-mails de alta conversão (Gmail), resumos executivos (Docs), análise de dados e fórmulas (Sheets), e criação de roteiros de apresentação (Slides).

---

### 2. ⚡ Google DeepMind: Gemini Model Capabilities & Architecture
* **Autor:** Google DeepMind Research
* **Formato:** Documentação Técnica & Relatórios de Lançamento
* **Link:** [DeepMind Gemini Overview](https://deepmind.google/technologies/gemini/)
* **Resumo Conceitual:** Detalha a arquitetura de modelos fundacionais da família Gemini:
  * **Multimodalidade Nativa:** Processamento simultâneo de texto, áudio, imagens de alta resolução, vídeos longos e código-fonte.
  * **Janela de Contexto Expandida:** Capacidade de processamento de até 1 milhão a 2 milhões de tokens (equivalente a horas de vídeo, milhares de linhas de código ou dezenas de livros inteiros).
  * **Modelos Flash vs. Pro:** Diretrizes de custo, latência e profundidade de raciocínio lógico.

---

### 3. 🛠️ Google AI Studio & Vertex AI: Prompt Engineering & System Instructions
* **Autor:** Google Cloud / Google AI for Developers
* **Formato:** Documentação de Desenvolvedor e Guias de Melhores Práticas
* **Link:** [Google AI Studio Documentation](https://ai.google.dev/docs)
* **Resumo Conceitual:**
  * **Instruções de Sistema (System Instructions):** Como definir o comportamento basal, tom e restrições éticas/operacionais da IA.
  * **Parâmetros de Geração:** Papel da *Temperature* (criatividade vs. determinismo), *Top-K* e *Top-P*.
  * **Técnicas de Elicitação:** *Zero-Shot*, *Few-Shot Prompting* (exemplos de entrada/saída), *Chain-of-Thought* (raciocínio passo a passo) e *Delimitadores estruturados* (Markdown, XML, JSON).

---

### 4. 🧠 Google NotebookLM: Architecture & Source-Grounded Synthesis
* **Autor:** Google Labs / NotebookLM Team
* **Formato:** Notas de Produto e Casos de Uso
* **Link:** [Google NotebookLM](https://notebooklm.google.com/)
* **Resumo Conceitual:**
  * **Grounding Estrito:** Mecanismo de ancoragem onde a IA responde baseando-se unicamente nas fontes submetidas pelo usuário.
  * **Citações Inline Verificáveis:** Cada afirmação da IA é acompanhada de uma citação direta com o trecho exato da fonte.
  * **Audio Overview (Deep Dive):** Geração de resumos em formato de áudio/podcast conversacional conduzido por duas vozes de IA sintetizadas.

---

## 📥 Como Importar estas Fontes no seu NotebookLM

1. Acesse [notebooklm.google.com](https://notebooklm.google.com/).
2. Clique em **"New Notebook"** (Novo Caderno) e nomeie como: `Manual Prático Google Gemini - Material Oficial`.
3. Na seção de fontes (*Sources*), adicione:
   - Os PDFs dos guias oficiais salvos em seu computador ou Google Drive.
   - Os links web das documentações do Google Workspace e Google AI Studio.
   - Textos copiados das páginas oficiais da Google.
4. Aguarde a indexação completa pelo NotebookLM (ícones de status confirmados).
5. Pronto! O caderno agora é seu "segundo cérebro" especializado em Google Gemini.
