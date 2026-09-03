# 📖 Guia de Implementação e Execução do Workflow no n8n
> **Passo a Passo Oficial para Importação, Configuração de Credenciais e Teste do Workflow**

---

## 🚀 1. Como Importar o Workflow no n8n

Você pode importar o fluxo completo para a sua instância do n8n (local via Docker/npm ou no n8n Cloud) em menos de 1 minuto:

### Método A: Importação por Arquivo JSON (Recomendado)
1. Abra o seu painel do n8n no navegador (`http://localhost:5678` ou sua URL na nuvem).
2. No menu lateral esquerdo, clique em **"Workflows"** e depois no botão **"+ Add workflow"** (ou crie um novo fluxo em branco).
3. No canto superior direito da tela do editor, clique nos **três pontinhos (...)** e selecione **"Import from File"** (Importar de Arquivo).
4. Selecione o arquivo [`workflows/workflow_qualificacao_leads_ia.json`](../workflows/workflow_qualificacao_leads_ia.json).
5. O n8n carregará todos os nós, conexões e lógicas automaticamente!

### Método B: Copiar e Colar (Clipboard)
1. Abra o arquivo [`workflows/workflow_qualificacao_leads_ia.json`](../workflows/workflow_qualificacao_leads_ia.json) em qualquer editor de texto.
2. Copie todo o conteúdo JSON (`Ctrl+A` e `Ctrl+C`).
3. Clique na área de trabalho em branco do n8n e pressione `Ctrl+V`.
4. Os nós serão instantaneamente inseridos na tela.

---

## 🔑 2. Configuração de Credenciais no n8n

Para que os nós de integração externa funcionem, configure as credenciais correspondentes no painel **Credentials** do n8n:

| Nó | Tipo de Credencial | Como Obter |
| :--- | :--- | :--- |
| **Modelo de IA (OpenAI / Gemini)** | `OpenAI API` ou `Google Gemini API` | Obtenha sua chave de API em [platform.openai.com](https://platform.openai.com/) ou [aistudio.google.com](https://aistudio.google.com/). |
| **Google Sheets** | `Google Sheets OAuth2 API` | Conecte sua conta do Google Drive com permissão de escrita em planilhas. |
| **Telegram (Opcional)** | `Telegram Bot API` | Crie um bot gratuito via `@BotFather` no Telegram e insira o Token. |
| **Email (SMTP)** | `SMTP` ou `Gmail OAuth2` | Configure as credenciais do seu provedor de e-mail corporativo ou pessoal. |

---

## 🧪 3. Como Testar o Workflow

### Opção 1: Usando o Simulador em Python incluído no projeto
Execute o script [`simulador_webhook.py`](../simulador_webhook.py) na raiz do projeto:

```bash
# Envia 3 leads de teste (Quente, Morno e Frio) para o webhook do n8n:
python dio-n8n-automacao-prompts/simulador_webhook.py --url http://localhost:5678/webhook-test/novo-lead-financeiro
```

### Opção 2: Usando cURL / Postman
Envie uma requisição HTTP POST para o nó Webhook do n8n:

```bash
curl -X POST http://localhost:5678/webhook-test/novo-lead-financeiro \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Carlos Eduardo",
    "email": "carlos.eduardo@exemplo.com",
    "telefone": "(11) 98765-4321",
    "renda_mensal": 25000,
    "aporte_mensal": 8000,
    "objetivo": "Viver de renda passiva com FIIs e Dividendos",
    "prazo_anos": 15,
    "perfil_risco": "Moderado"
  }'
```

---

## 🟢 4. Ativação em Produção

1. Após validar o teste com sucesso no ambiente de testes (*Test Webhook*), clique no botão **"Active"** no canto superior direito do workflow no n8n.
2. Altere a URL do webhook em seus formulários ou front-ends de `/webhook-test/...` para `/webhook/...`.
3. Seu agente de triagem inteligente estará operando 24 horas por dia, 7 dias por semana!
