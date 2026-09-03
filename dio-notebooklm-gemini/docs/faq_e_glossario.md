# ❓ FAQ & Glossário Técnico: Google Gemini & NotebookLM
> **Compilação de Perguntas Frequentes e Glossário Terminológico Oficial**  
> *Desafio DIO: Acelere sua Aprendizagem com IA: Explore o Poder do NotebookLM*

---

## ❓ FAQ — Perguntas Frequentes

### 1. O que diferencia o Gemini de outros modelos de linguagem tradicionais?
O Gemini foi construído desde a raiz para ser **nativamente multimodal**. Enquanto modelos anteriores dependiam de transcrições intermediárias para processar imagens, sons ou vídeos, o Gemini compreende e correlaciona múltiplos formatos de mídia diretamente, preservando contexto temporal e espacial em alta definição.

### 2. O que significa uma "Janela de Contexto de 1M a 2M tokens"?
Um token equivale aproximadamente a 3/4 de uma palavra em inglês (ou ~4 caracteres em português). Uma janela de 1 milhão de tokens permite enviar para a IA o equivalente a:
- Mais de 700.000 palavras em texto (dezenas de livros).
- Mais de 1 hora de vídeo contínuo.
- Mais de 11 horas de áudio.
- Mais de 30.000 linhas de código-fonte.
Isso permite que você analise repositórios inteiros ou documentações completas em um único prompt.

### 3. Por que o NotebookLM é mais confiável para estudos do que um chatbot comum?
Porque o NotebookLM opera com **Grounding Estrito (Ancoragem em Fontes)**. Enquanto um chatbot comum busca informações em toda a sua base de treinamento (e pode "alucinar" ou inventar fatos), o NotebookLM restringe suas respostas estritamente aos documentos que você forneceu, gerando citações verificáveis para cada parágrafo.

### 4. Preciso sempre usar os 4 Pilares (Persona, Task, Context, Format) em todos os prompts?
Não obrigatoriamente para perguntas rápidas do dia a dia, mas a aplicação dos 4 pilares é essencial para tarefas complexas, relatórios corporativos, criação de código e sínteses profissionais, pois reduz ambiguidades em mais de 80%.

### 5. O que é o recurso "Audio Overview" do NotebookLM?
É uma funcionalidade inovadora da Google que utiliza IA para converter suas fontes escritas em um podcast conversacional em áudio. Dois anfitriões de IA discutem os pontos mais importantes do seu material de estudo com linguagem natural, metáforas didáticas e tom descontraído.

### 6. Como evitar que o modelo invente informações ao analisar documentos?
Adicione instruções explícitas de restrição de domínio no prompt:
> *"Responda com base estritamente no texto fornecido. Caso a resposta não conste nas fontes, declare explicitamente que a informação não está disponível."*

---

## 📖 Glossário Terminológico de IA

| Termo | Definição Técnica & Prática |
| :--- | :--- |
| **Grounding (Ancoragem)** | Processo de vincular a geração de respostas da IA a fontes de dados verificáveis (ex: PDFs, bases corporativas, buscas em tempo real), reduzindo alucinações. |
| **Token** | A menor unidade de texto processada por um modelo de IA. Geralmente corresponde a uma palavra, sílaba ou conjunto de caracteres. |
| **Context Window (Janela de Contexto)** | A quantidade máxima de tokens que o modelo consegue "lembrar" e processar simultaneamente em uma única requisição. |
| **Zero-Shot Prompting** | Pedir à IA para executar uma tarefa sem fornecer nenhum exemplo prévio de resolução. |
| **Few-Shot Prompting** | Fornecer alguns exemplos de entradas e saídas esperadas dentro do prompt para guiar o formato e a lógica do modelo. |
| **Chain-of-Thought (CoT)** | Técnica de instrução que orienta o modelo a decompor o raciocínio em etapas lógicas intermediárias antes de emitir a resposta final. |
| **Multimodalidade** | Capacidade de um modelo de inteligência artificial de compreender, raciocinar e gerar múltiplos tipos de dados (texto, imagem, áudio, vídeo, código). |
| **Temperature** | Parâmetro de controle da aleatoriedade do modelo: valores baixos (0.0 a 0.3) geram respostas mais determinísticas e exatas; valores altos (0.7 a 1.0) geram respostas mais criativas e variadas. |
| **Alucinação (Hallucination)** | Fenômeno no qual o modelo de linguagem gera informações falsas, incorretas ou não fundamentadas com tom de certeza. |
| **System Instructions** | Diretrizes mestras que definem o comportamento permanente, tom de voz, regras de segurança e persona da IA durante toda a sessão. |
| **Audio Overview** | Recurso de síntese de áudio conversacional do NotebookLM que gera discussões em formato de podcast a partir das fontes anexadas. |
