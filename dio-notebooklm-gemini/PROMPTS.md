# 🎯 Catálogo de Prompts Estratégicos (NotebookLM & Google Gemini)

Este documento reúne a biblioteca de prompts estruturados desenvolvidos para o desafio DIO **"Acelere sua aprendizagem com IA: explore o poder do NotebookLM"**. 

Os prompts abaixo foram criados seguindo a metodologia oficial da Google (**Persona + Task + Context + Format**) e divididos por fases de aprendizagem e aplicação prática.

---

## 🧭 FASE 1: Prompts para Ingestão e Grounding no NotebookLM

Estes prompts são utilizados diretamente dentro do [Google NotebookLM](https://notebooklm.google.com/) para extrair, organizar e sintetizar o material oficial da Google sem risco de alucinações.

### 📝 Prompt 1.1 — Síntese Estruturada e Mapa Conceitual
```text
Atue como um Especialista em Educação Técnica e Arquitetura de IA. Com base estritamente nas fontes oficiais do Google fornecidas neste caderno, crie um mapa conceitual estruturado do ecossistema Google Gemini.

Requisitos de Saída:
1. Resumo Executivo em 3 parágrafos destacando os diferenciais do Gemini (multimodalidade, janela de contexto de 1M-2M tokens e integração nativa com Workspace).
2. Tabela comparativa entre os modelos Gemini (Flash vs. Pro) destacando: Caso de Uso Ideal, Latência Esperada e Complexidade de Raciocínio.
3. Lista em tópicos dos 5 conceitos fundamentais que todo usuário precisa dominar para usar o Gemini com máxima eficiência.

Formato: Responda em Markdown claro, com títulos hierárquicos e tabelas organizadas.
```

### 🔍 Prompt 1.2 — Extração dos 4 Pilares de Prompting do Google
```text
Com base no "Gemini for Google Workspace Prompting Guide 101" presente nas fontes, detalhe com precisão cirúrgica a fórmula dos 4 Pilares de um Prompt Eficaz recomendada pela Google:

Para cada um dos 4 pilares (Persona, Task, Context, Format):
- Explique o objetivo do pilar segundo a documentação oficial.
- Forneça a pergunta-chave que o usuário deve responder ao formular o pilar.
- Dê um exemplo prático de aplicação no mundo real.
- Mostre a diferença entre um "Prompt Fraco" (sem o pilar) e um "Prompt Otimizado" (com o pilar).

Formato: Estruture a resposta em blocos destacados e utilize tabelas comparativas 'Antes vs. Depois'.
```

### ❓ Prompt 1.3 — Gerador Automático de FAQ (Perguntas Frequentes)
```text
Atue como Suporte Técnico Avançado e Consultor de IA do Google. Analise todas as fontes do caderno e gere um FAQ completo com as 10 principais dúvidas que profissionais e estudantes têm ao utilizar o Gemini e o NotebookLM.

Categorias do FAQ:
- Fundamentos e Diferenciais de Modelos (Tokens, Contexto, Multimodalidade).
- Engenharia de Prompts e Qualidade de Respostas (Evitando alucinações).
- Integração com Ferramentas do Dia a Dia (Docs, Sheets, Gmail, Slides).
- Privacidade, Segurança e Grounding de Dados.

Formato: Para cada pergunta, forneça uma resposta direta, técnica e ancorada nas fontes, com dicas acionáveis.
```

---

## ⚡ FASE 2: Prompts Práticos para o Ecossistema Google Workspace

Prompts prontos para serem aplicados no dia a dia com o **Gemini for Workspace** (Gmail, Google Docs, Google Sheets, Google Slides e Drive).

### 📧 Prompt 2.1 — Gmail: Comunicação Executiva e Follow-up Estratégico
```text
[Persona]: Você é um Gerente de Projetos Sênior e Especialista em Comunicação Corporativa.
[Task]: Redija um e-mail de alinhamento para os stakeholders do projeto informando sobre a conclusão da sprint e os próximos passos.
[Context]: A sprint terminou com 95% das entregas concluídas no prazo. O único item pendente foi o relatório de métricas que depende da aprovação da diretoria até sexta-feira. O tom deve ser profissional, transparente e focado em soluções.
[Format]: E-mail pronto para envio contendo: Linha de Assunto atraente e profissional, Saudação, Resumo de Conquistas (bullet points), Ponto de Atenção com Plano de Ação, e Chamada para Ação (CTA) clara.
```

### 📊 Prompt 2.2 — Google Sheets: Fórmulas Inteligentes e Análise de Dados
```text
[Persona]: Você é um Engenheiro de Dados e Especialista Avançado em Google Sheets / Excel.
[Task]: Crie uma fórmula combinada para calcular a média ponderada de faturamento e classificar o desempenho das filiais.
[Context]: A coluna A contém o Nome da Filial, a coluna B contém o Faturamento Bruto (R$), e a coluna C contém o Peso Estratégico da Filial (de 1 a 5). Preciso calcular a média ponderada global e aplicar a função SE para classificar filiais com faturamento acima da média ponderada como "Alta Performance" e abaixo como "Necessita Suporte".
[Format]: Forneça as fórmulas exatas com sintaxe em Português e Inglês, acompanhadas de uma explicação didática passo a passo de como aplicar na planilha.
```

### 📄 Prompt 2.3 — Google Docs: Criação de Relatório Técnico Estruturado
```text
[Persona]: Você é um Arquiteto de Soluções Cloud e Redator Técnico.
[Task]: Estruture um Documento de Especificação Técnica (Tech Spec) para a migração de um banco de dados legado para a nuvem.
[Context]: A empresa possui uma base relacional SQL de 2TB local e deseja migrar com downtime mínimo (< 2 horas). O público-alvo do documento inclui desenvolvedores e a gerência de TI.
[Format]: Entregue o documento formatado em Markdown com seções de: 1. Sumário Executivo, 2. Arquitetura Proposta, 3. Matriz de Riscos e Mitigações, 4. Plano de Rollback e 5. Checklist de Homologação.
```

### 🎨 Prompt 2.4 — Google Slides: Estruturação de Pitch e Roteiro Visual
```text
[Persona]: Você é um Designer Instrucional e Especialista em Storytelling para Apresentações Executivas.
[Task]: Crie o roteiro de uma apresentação de 5 slides para apresentar uma nova ferramenta de IA para a diretoria.
[Context]: A apresentação tem 10 minutos de duração. O objetivo é aprovar o orçamento para implementação do Gemini no departamento financeiro.
[Format]: Para cada um dos 5 slides, apresente: Título do Slide, Mensagem Central (1 frase), Elementos Visuais Sugeridos (ícone/gráfico) e Script de Fala do Apresentador (Talking Points em 3 bullets).
```

---

## 🧪 FASE 3: Prompts Avançados (Multimodalidade & Anti-Alucinação)

### 🖼️ Prompt 3.1 — Análise Multimodal de Imagem / Gráfico Técnico
```text
[Persona]: Atue como um Cientista de Dados e Auditor de Métricas.
[Task]: Analise a imagem/gráfico anexado e extraia os principais insights quantitativos e qualitativos.
[Context]: O gráfico apresenta o volume de vendas trimestrais comparado com a meta orçada. Identifique anomalias, sazonalidades ou variações atípicas.
[Format]: 
1. Tabela com os valores numéricos identificados no gráfico.
2. 3 Principais Insights acionáveis.
3. 2 Recomendações estratégicas para o próximo trimestre.
```

### 🛡️ Prompt 3.2 — Checagem de Consistência e Grounding Estrito (Anti-Alucinação)
```text
[Persona]: Atue como um Auditor de Conformidade e Verificador de Fatos (Fact-Checker).
[Task]: Avalie a afirmação abaixo exclusivamente com base nas fontes documentais anexadas.
[Context]: Afirmação: "[Inserir afirmação do usuário]".
[Format]:
- Veredito: [Verdadeiro / Falso / Inconclusivo com base nas fontes]
- Trecho exato da fonte comprobatória (com citação direta entre aspas).
- Explicação do raciocínio analítico.
- Caso a fonte não mencione a informação, declare explicitamente: "Esta informação não consta nas fontes fornecidas".
```

---

## 🎙️ FASE 4: Prompt para Síntese e Preparação do Audio Overview

### 📻 Prompt 4.1 — Estruturação do Roteiro de Podcast (Deep Dive)
```text
Com base no manual gerado a partir do material oficial do Google Gemini, estruture a pauta temática para uma discussão em formato de podcast entre dois apresentadores de IA (Host 1 - Curioso/Prático e Host 2 - Especialista Técnico):

A discussão deve cobrir:
1. Por que aprender a criar prompts estruturados (Persona, Task, Context, Format) mudou a forma de trabalhar.
2. A importância do contexto expandido (1 milhão de tokens) e como a multimodalidade resolve problemas complexos.
3. Como o NotebookLM resolve o problema da alucinação ancorando respostas em fontes confiáveis.
4. As 3 regras de ouro finais para qualquer profissional se destacar usando IA.

Formato: Roteiro dinâmico, envolvente e focado nos principais aprendizados práticos.
```

---

## 🩹 FASE 5: Diário de Bordo de "Cicatrizes" & Troubleshooting de Prompts

Esta seção registra as iterações reais, dificuldades e técnicas de refatoração de prompts aplicadas durante o projeto para extrair a melhor qualidade do NotebookLM:

| Tentativa | Prompt Original (com falha) | Dificuldade Encontrada (O que deu errado) | Ajuste Técnico Aplicado (A "Cicatriz") | Resultado Obtido após Ajuste |
| :--- | :--- | :--- | :--- | :--- |
| **Iteração 1** | *"Explique como o Gemini funciona no Workspace."* | Resposta muito longa, teórica e sem exemplos práticos. | Adição de **Persona** (Consultor Sênior) e restrição de **Formato** (Tabela com rotinas diárias e colunas de Antes/Depois). | Saída 100% aplicável com exemplos de prompts prontos para copiar e colar no Gmail e Docs. |
| **Iteração 2** | *"Qual a diferença entre o Gemini Flash e o Gemini Pro?"* | A IA inventou benchmarks que não constavam nas fontes carregadas. | Aplicação de **Grounding Estrito**: inclusão da instrução *"Limite-se unicamente aos relatórios técnicos da DeepMind carregados no caderno"*. | Eliminação total de dados inventados; comparação focada estritamente em latência, custo e raciocínio lógico. |
| **Iteração 3** | *"Gere um roteiro de áudio sobre o manual."* | O texto gerado parecia um monólogo de leitura de PDF, sem dinâmica conversacional. | Inclusão de **Roleplay de 2 Personas** (Alex como anfitrião prático e Sam como especialista técnico) com interrupções naturais. | Roteiro estilo podcast dinâmico, exatamente como o *Audio Overview* do NotebookLM. |
