# 📊 Ferramenta de Controle de Investimentos com Excel & IA
> **Projeto desenvolvido para o Bootcamp Santander - Excel com Inteligência Artificial 2026 (DIO)**

[![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](https://office.com/)
[![Python](https://img.shields.io/badge/Python_3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Status](https://img.shields.io/badge/Status-Concluído-success?style=for-the-badge)]()

---

## 📌 Visão Geral do Projeto

Este repositório contém a solução completa para o desafio de projeto da **DIO (Digital Innovation One)** em parceria com o **Santander**, focado na criação de uma ferramenta profissional e automatizada no Microsoft Excel para **gestão, controle de carteira, apuração de preço médio, monitoramento de proventos e simulação de juros compostos (efeito bola de neve)**.

A planilha foi estruturada com design moderno (paleta inspirada em interfaces financeiras corporativas), fórmulas avançadas, validação de dados, formatação condicional dinâmica e gráficos executivos.

---

## 🏗️ Estrutura da Planilha

O arquivo [`Controle_Investimentos_Santander_DIO.xlsx`](file:///d:/Arquivo%20de%20Versoes%20Antigas/dio-agent%20(OneDrive%20-%20vazio,%20so%20placeholders)/Controle_Investimentos_Santander_DIO.xlsx) é composto por 5 abas integradas:

```mermaid
graph TD
    Transacoes["1. 📝 Transações<br>(Compras, Vendas, Custos e Taxas)"] --> Posicao["2. 💼 Carteira / Posição Atual<br>(Preço Médio, Cotação, Rentabilidade)"]
    Proventos["3. 💰 Proventos<br>(Dividendos, JCP, Rendimentos FII)"] --> Dashboard["5. 📊 Dashboard Consolidado<br>(KPIs, Alocação, Gráficos)"]
    Posicao --> Dashboard
    Simulador["4. 🚀 Simulador Bola de Neve<br>(Juros Compostos e Reinvestimento)"] --> Dashboard
```

---

### 📑 Detalhamento das Abas

### 1. 📊 `Dashboard` (Painel Executivo)
* **Cartões de KPI:**
  * **Patrimônio Atual:** `=Carteira!I15` (Valor de Mercado Consolidado)
  * **Total Investido:** `=Carteira!G15` (Custo de Aquisição)
  * **Lucro / Prejuízo:** `=Carteira!J15` (Ganho/Perda de Capital)
  * **Rentabilidade Global:** `=Carteira!K15` (`(Valor Atual - Investido) / Investido`)
  * **Proventos Totais Recebidos:** `=Proventos!G16` (Fluxo de renda passiva)
  * **Yield on Cost Médio:** `=Proventos Totais / Total Investido`
* **Tabela de Alocação por Classe de Ativo:**
  * Ações Brasil (35%), Fundos Imobiliários (35%), Renda Fixa (20%) e Internacional (10%).
  * Fórmulas com `SOMASE` (`SUMIF`) e comparação com alocação alvo (*Target Allocation*).
* **Gráficos Integrados:**
  * Gráfico de Rosca: Alocação Patrimonial por Classe.
  * Gráfico de Colunas: Top Posições da Carteira em R$.

---

### 2. 💼 `Carteira` (Posição Consolidada)
* Lista todos os ativos sob custódia (Ações, FIIs, Tesouro Direto, CDBs e BDRs).
* **Colunas Calculadas:**
  * **Total Investido:** `Quantidade * Preço Médio`
  * **Valor Atual:** `Quantidade * Cotação de Mercado`
  * **Lucro / Prejuízo:** `Valor Atual - Total Investido`
  * **Rentabilidade (%):** `SE(Investido > 0; (Valor Atual - Investido) / Investido; 0)`
  * **% da Carteira:** `Valor Atual do Ativo / Patrimônio Total`
  * **Proventos Acumulados por Ativo:** `=SOMASE(Proventos!C:C; Ticker; Proventos!G:G)`
* **Formatação Condicional:** Destaque automático em verde para retornos positivos e vermelho para retornos negativos.

---

### 3. 📝 `Transacoes` (Extrato Operacional)
* Registro de todas as compras, vendas e aplicações.
* **Cálculo automatizado do Custo Total:**
  * `=SE(Tipo="Venda"; (Qtd * Preço) - Taxas; (Qtd * Preço) + Taxas)`
* Campos: ID, Data, Tipo de Operação, Ticker, Classe, Quantidade, Preço Unitário, Taxas/Custos, Total Líquido, Corretora e Observações.

---

### 4. 💰 `Proventos` (Fluxo de Dividendos)
* Controle detalhado de proventos recebidos (Dividendos de Ações, JCP, Rendimentos Isentos de FIIs e Dividendos de BDRs).
* Total por lançamento: `Quantidade de Cotas na Data COM * Valor por Cota`.
* Indicador de Reinvestimento dos Proventos.

---

### 5. 🚀 `Simulador` (Efeito Bola de Neve & Juros Compostos)
* **Parâmetros Parametrizáveis:**
  * Patrimônio Inicial (R$)
  * Aporte Mensal Recorrente (R$)
  * Taxa de Retorno Anual Esperada (% a.a.) e Conversão Mensal Equivalente: `=(1+Taxa_Anual)^(1/12)-1`
  * Dividend Yield Médio Esperado (% a.a.)
  * Prazo (em meses)
* **Tabela de Projeção Mês a Mês (60 Meses / 5 Anos):**
  * Saldo Inicial, Aporte, Juros do Mês, Renda Passiva Estimada, Saldo Final Acumulado, Total Aportado pelo Investidor e Total Gerado em Juros Compostos.
* **Gráfico de Linhas:** Comparativo entre o montante aportado pelo investidor versus o patrimônio multiplicado pelos juros.

---

## 🤖 Engenharia de Prompts (Uso de Inteligência Artificial)

Durante a concepção e desenvolvimento do projeto, foram utilizados prompts estruturados para otimizar as fórmulas, modelar a carteira e gerar a automação:

```text
Prompt 1 - Modelagem Financeira:
"Atue como um Especialista em Engenharia Financeira e Excel. Estruture uma tabela para controle
de carteira de investimentos contendo Ações, FIIs e Renda Fixa, calculando Preço Médio ponderado,
lucro/prejuízo e rentabilidade percentual com tratamento de erro (SEERRO/IFERROR)."

Prompt 2 - Simulação de Juros Compostos e Bola de Neve:
"Elabore uma fórmula no Excel para converter uma taxa anual de retorno em taxa mensal composta equivalente
e crie uma tabela de projeção de 60 meses onde cada mês calcule o rendimento sobre o saldo acumulado
mais o novo aporte, destacando a renda passiva mensal gerada."

Prompt 3 - Script de Geração Automatizada (Python/openpyxl):
"Gere um script em Python utilizando openpyxl para construir a planilha com abas formatadas em padrão
executivo (paleta Navy/Slate), células com máscara de moeda brasileira (R$), formatação condicional
e gráficos dinâmicos de rosca e barras vinculados aos dados."
```

---

## 🚀 Como Executar o Gerador da Planilha

Caso queira recriar ou customizar a planilha via código:

1. **Instale as dependências:**
   ```bash
   pip install openpyxl
   ```

2. **Execute o script:**
   ```bash
   python generate_spreadsheet.py
   ```

3. O arquivo [`Controle_Investimentos_Santander_DIO.xlsx`](file:///d:/Arquivo%20de%20Versoes%20Antigas/dio-agent%20(OneDrive%20-%20vazio,%20so%20placeholders)/Controle_Investimentos_Santander_DIO.xlsx) será gerado na raiz do projeto.

---

## 👨‍💻 Autor & Créditos

Projeto desenvolvido como parte do **Bootcamp Santander 2026 - Excel com Inteligência Artificial** na plataforma [DIO (Digital Innovation One)](https://dio.me).
