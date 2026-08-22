# 🏢 Simulador de Investimentos em Fundos Imobiliários (FIIs) & Gestão de Carteira no Excel
> **Projeto desenvolvido para o Bootcamp Santander - Excel com Inteligência Artificial 2026 (DIO)**

[![Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](https://office.com/)
[![Python](https://img.shields.io/badge/Python_3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![DIO](https://img.shields.io/badge/DIO-Santander_Bootcamp-E81123?style=for-the-badge)](https://dio.me)
[![Status](https://img.shields.io/badge/Status-Concluído_100%25-success?style=for-the-badge)]()

---

## 📌 Visão Geral e Alinhamento com o Desafio DIO

Este projeto foi construído para resolver o desafio de laboratório **"Criando uma Ferramenta de Controle de Investimentos com Excel"** da trilha **Santander Excel com IA** na [DIO (Digital Innovation One)](https://dio.me).

O laboratório tem como foco principal o **desenvolvimento de uma ferramenta prática de simulação e controle de investimentos com ênfase em Fundos Imobiliários (FIIs)**, respondendo às perguntas essenciais do investidor:
- *Quanto investir por mês?* (Baseado na renda mensal e na regra dos 30%)
- *Por quanto tempo investir e qual a projeção de longo prazo?* (Simulação de 2, 5, 10, 20 e 30 anos com a função `VF`/`FV`)
- *Quanto receberei de dividendos mensais?* (Cálculo automatizado do rendimento da carteira)
- *Como alocar por tipo de FII (Papel, Tijolo, Híbridos, FOFs, Desenvolvimento)?* (Matriz de alocação inteligente vinculada ao perfil de risco via `PROCV`/`VLOOKUP`)
- *Como acompanhar a posição real e o preço médio dos ativos?* (Gestão de carteira com histórico de transações e proventos)

---

## 🏗️ Arquitetura e Estrutura da Planilha

O arquivo [`Controle_Investimentos_Santander_DIO.xlsx`](file:///d:/Arquivo%20de%20Versoes%20Antigas/dio-agent%20(OneDrive%20-%20vazio,%20so%20placeholders)/Controle_Investimentos_Santander_DIO.xlsx) é estruturado de forma modular em **6 abas integradas**:

```mermaid
graph TD
    Matriz["1. 🎯 Matriz_Perfis<br>(Conservador, Moderado, Agressivo)"] --> SimFII["2. 🏢 Simulador_FIIs<br>(VF, Cenários 2 a 30 Anos, PROCV de FIIs)"]
    Transacoes["3. 📝 Transacoes<br>(Extrato de Compras e Vendas)"] --> Carteira["5. 💼 Carteira Consolidada<br>(Preço Médio, Cotação, Rentabilidade)"]
    Proventos["4. 💰 Proventos<br>(Rendimentos FIIs, Dividendos, JCP)"] --> Carteira
    SimFII --> Dashboard["6. 📊 Dashboard Executivo<br>(KPIs, Alocação, Gráficos Dinâmicos)"]
    Carteira --> Dashboard
    Proventos --> Dashboard
```

---

## 📑 Detalhamento Completo das Abas e Fórmulas

### 1. 🏢 `Simulador_FIIs` (Modelo Oficial do Desafio DIO)
* **Configuração de Renda & Regra dos 30%:**
  * Salário Mensal (R$)
  * Sugestão de Investimento: `=Salário * 30%`
  * Rendimento Médio da Carteira (% a.m.)
* **Simulador de Aportes & Dividendos:**
  * Aporte Mensal, Prazo em Anos e Taxa Mensal Esperada.
  * **Patrimônio Acumulado (Valor Futuro):** `=VF(Taxa_Mensal; Prazo_Anos*12; -Aporte_Mensal)`
  * **Dividendos Mensais Estimados:** `=Patrimônio_Acumulado * Rendimento_Carteira`
* **Projeção de Cenários de Longo Prazo:**
  * Projeções automatizadas para **2 anos, 5 anos, 10 anos, 20 anos e 30 anos** com gráfico de colunas comparativo.
* **Sugestão de Alocação por Tipo de FII (PROCV):**
  * Seletor de Perfil do Investidor (`Conservador`, `Moderado`, `Agressivo`).
  * Busca dinâmica por tipo de FII (`PAPEL`, `TIJOLO`, `HÍBRIDOS`, `FOFs`, `DESENVOLVIMENTO`, `HOTELARIAS`):
    `=PROCV(Perfil & "-" & Tipo_FII; Matriz_Perfis!A3:D20; 4; FALSO)`
  * Cálculo em R$ do valor a ser aportado em cada subclasse no mês.

---

### 2. 🎯 `Matriz_Perfis` (Tabela Paramétrica de Risco)
* Tabela de busca com chaves compostas para alimentar o `PROCV`/`VLOOKUP` da alocação de FIIs de acordo com a tolerância ao risco.

---

### 3. 📊 `Dashboard` (Painel Executivo)
* **Cartões de KPI:**
  * Patrimônio Total Atual (`=Carteira!I15`)
  * Total Investido (`=Carteira!G15`)
  * Lucro / Prejuízo Total (`=Carteira!J15`)
  * Rentabilidade Global (`=Carteira!K15`)
  * Proventos Acumulados (`=Proventos!G16`)
  * Yield on Cost Médio (`=Proventos / Total Investido`)
* **Gráficos Integrados:**
  * Gráfico de Rosca: Alocação Patrimonial por Classe de Ativo.
  * Gráfico de Colunas: Distribuição de Valor por Ativo (Top 5).

---

### 4. 💼 `Carteira` (Posição Consolidada & Preço Médio)
* Acompanhamento de FIIs (ex: *HGLG11, MXRF11, KNIP11, XPML11*), Ações (*PETR4, VALE3, ITUB4, WEGE3*), Renda Fixa e BDRs.
* **Fórmulas:**
  * Preço Médio e Cotação Atual.
  * Rentabilidade: `=SE(Total_Investido > 0; (Valor_Atual - Total_Investido) / Total_Investido; 0)`
  * Proventos por Ativo: `=SOMASE(Proventos!C:C; Ticker; Proventos!G:G)`
  * Formatação condicional (verde para lucro, vermelho para prejuízo).

---

### 5. 📝 `Transacoes` (Extrato Operacional)
* Registro de operações com apuração automática de custos:
  * `=SE(Tipo="Venda"; (Qtd * Preço) - Taxas; (Qtd * Preço) + Taxas)`

---

### 6. 💰 `Proventos` (Fluxo de Renda Passiva)
* Histórico mensal de rendimentos isentos de FIIs, dividendos e JCP por cota e total recebido.

---

## 🤖 Engenharia de Prompts (Uso de Inteligência Artificial)

Para cumprir as diretrizes do bootcamp Santander com IA, foram aplicados prompts específicos para estruturação e validação das fórmulas:

```text
Prompt 1 - Simulação Financeira de FIIs:
"Atue como um analista de investimentos e especialista em Excel. Crie uma estrutura de simulação
para Fundos Imobiliários que utilize a função VF (Valor Futuro) para projetar patrimônio e dividendos
mensais em cenários de 2 a 30 anos, além de uma regra de recomendação de aporte baseada em 30% da renda."

Prompt 2 - Matriz de Alocação por Perfil de Risco:
"Estruture uma fórmula no Excel utilizando PROCV (VLOOKUP) com chave concatenada (Perfil & '-' & Tipo_FII)
para buscar o percentual recomendado de alocação entre FIIs de Papel, Tijolo, FOFs e Desenvolvimento
conforme o investidor selecione seu perfil (Conservador, Moderado ou Agressivo)."

Prompt 3 - Automação em Python com openpyxl:
"Desenvolva um script em Python utilizando openpyxl para gerar a planilha completa, com paleta
corporativa moderna, células formatadas em moeda (R$) e porcentagem (%), formatação condicional
e gráficos dinâmicos vinculados aos dados."
```

---

## 📚 Materiais de Apoio & Recursos Oficiais (DIO)

Como complemento ao aprendizado, foram disponibilizadas as planilhas oficiais com a base de exercícios e as soluções das fórmulas fundamentais do Excel:

- 📊 **Planilha Base para Exercícios:** [`docs/materiais/base_para_exercicios.xlsx`](docs/materiais/base_para_exercicios.xlsx) ([Download Oficial DIO](https://hermes.dio.me/files/assets/e748d131-9eaa-4deb-83fc-8b68b7089992.xlsx))
- ✅ **Planilha Resolvida com Fórmulas:** [`docs/materiais/resolvida.xlsx`](docs/materiais/resolvida.xlsx) ([Download Oficial DIO](https://hermes.dio.me/files/assets/ab0ac530-e0b2-4f2c-9b9e-8cb5d21d4984.xlsx))
- 📝 **Artigos e Fórum da Comunidade:** [DIO Articles](https://web.dio.me/articles)

---

## 🚀 Como Executar o Gerador da Planilha

Para recriar a planilha via código Python:

```bash
# 1. Instalar a biblioteca
pip install openpyxl

# 2. Executar o script gerador
python generate_spreadsheet.py
```

---

## 👨‍💻 Autor & Entrega

Projeto desenvolvido por **Rogenrique** para o **Bootcamp Santander 2026 - Excel com Inteligência Artificial** na plataforma [DIO](https://dio.me).
Repositório no GitHub: [dio-controle-investimentos-excel](https://github.com/Rogenrique/dio-controle-investimentos-excel)
