#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
🧪 SIMULADOR DE WEBHOOK - AUTOMAÇÃO N8N COM IA
===============================================================================
Tema: Triagem e Qualificação de Leads Financeiros com IA no n8n
Repositório: dio-n8n-automacao-prompts
Trilha: Santander - Automação com n8n / DIO
===============================================================================
"""

import sys
import json
import time
import argparse
import urllib.request
import urllib.error

# Força codificação UTF-8 no terminal Windows
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# Amostras de Teste
LEADS_TESTE = [
    {
        "id": "1",
        "tipo": "QUENTE (Alto Aporte & Renda)",
        "payload": {
            "nome": "Carlos Eduardo Mendonça",
            "email": "carlos.mendonca@exemplo.com",
            "telefone": "(11) 98765-4321",
            "renda_mensal": 32000.00,
            "aporte_mensal": 12000.00,
            "objetivo": "Viver de renda passiva com FIIs e Dividendos",
            "prazo_anos": 15,
            "perfil_risco": "Moderado"
        }
    },
    {
        "id": "2",
        "tipo": "MORNO (Médio Porte & Início de Carteira)",
        "payload": {
            "nome": "Juliana Silveira",
            "email": "juliana.silveira@exemplo.com",
            "telefone": "(21) 99887-6543",
            "renda_mensal": 9500.00,
            "aporte_mensal": 2000.00,
            "objetivo": "Construir reserva de emergência e iniciar em Tesouro Direto",
            "prazo_anos": 5,
            "perfil_risco": "Conservador"
        }
    },
    {
        "id": "3",
        "tipo": "FRIO (Aporte Reduzido & Curto Prazo)",
        "payload": {
            "nome": "Lucas Ferreira",
            "email": "lucas.ferreira@exemplo.com",
            "telefone": "(31) 98111-2233",
            "renda_mensal": 2800.00,
            "aporte_mensal": 150.00,
            "objetivo": "Comprar um carro no final do ano",
            "prazo_anos": 1,
            "perfil_risco": "Arrojado"
        }
    }
]

def enviar_lead(url: str, lead_data: dict):
    """Envia o payload JSON para o endpoint de Webhook do n8n."""
    print(f"\n🚀 Enviando Lead: {lead_data['payload']['nome']} [{lead_data['tipo']}]")
    print(f"📍 Destino: {url}")
    print(f"📦 Payload:")
    print(json.dumps(lead_data['payload'], indent=2, ensure_ascii=False))

    data_bytes = json.dumps(lead_data['payload']).encode('utf-8')
    req = urllib.request.Request(
        url,
        data=data_bytes,
        headers={"Content-Type": "application/json", "User-Agent": "DIO-n8n-Simulator/1.0"},
        method="POST"
    )

    try:
        start_time = time.time()
        with urllib.request.urlopen(req, timeout=15) as response:
            res_body = response.read().decode('utf-8')
            elapsed = time.time() - start_time
            print(f"✅ Resposta Recebida ({response.status} OK em {elapsed:.2f}s):")
            try:
                parsed = json.loads(res_body)
                print(json.dumps(parsed, indent=2, ensure_ascii=False))
            except Exception:
                print(res_body)
            return True
    except urllib.error.HTTPError as e:
        print(f"❌ Erro HTTP {e.code}: {e.read().decode('utf-8')}")
        return False
    except urllib.error.URLError as e:
        print(f"⚠️ Não foi possível conectar ao n8n em {url}.")
        print(f"   Motivo: {e.reason}")
        print(f"   💡 Dica: Certifique-se de que o n8n está rodando e o nó Webhook está ativo/escutando.")
        return False

def main():
    parser = argparse.ArgumentParser(description="Simulador de Leads para Webhook n8n")
    parser.add_argument("--url", type=str, default="http://localhost:5678/webhook-test/novo-lead-financeiro", help="URL do Webhook do n8n")
    parser.add_argument("--lead", type=str, choices=["1", "2", "3", "all"], default="all", help="Qual lead de teste enviar (1, 2, 3 ou all)")
    args = parser.parse_args()

    print("===============================================================================")
    print("🧪 SIMULADOR DE WEBHOOK — QUALIFICAÇÃO DE LEADS NO N8N COM IA")
    print("===============================================================================")

    if args.lead == "all":
        for item in LEADS_TESTE:
            enviar_lead(args.url, item)
            time.sleep(1)
    else:
        selected = next((l for l in LEADS_TESTE if l["id"] == args.lead), LEADS_TESTE[0])
        enviar_lead(args.url, selected)

    print("\n🏁 Simulação finalizada com sucesso!")

if __name__ == "__main__":
    main()
