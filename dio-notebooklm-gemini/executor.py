#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
🚀 EXECUTOR AUTOMATIZADO - DESAFIO DIO: NOTEBOOKLM & GOOGLE GEMINI
===============================================================================
Tema: Manual Prático de Uso do Google Gemini com Base no Material Oficial
Repositório: dio-notebooklm-gemini
Bootcamp: Santander 2026 - Excel com IA / DIO (Digital Innovation One)
===============================================================================
"""

import os
import sys
import time
import json
import re
import argparse
import webbrowser
import subprocess
from pathlib import Path
import urllib.request
import urllib.error

# Força codificação UTF-8 no stdout/stderr no Windows
if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# Configuração de Cores para Terminal ANSI
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"

# -----------------------------------------------------------------------------
# Utilitários de Apresentação e Sistema
# -----------------------------------------------------------------------------
def print_banner():
    print(f"""{Colors.CYAN}{Colors.BOLD}
===============================================================================
🧠 DIO NOTEBOOKLM & GEMINI EXECUTOR — APRENDIZAGEM ACELERADA COM IA
===============================================================================
{Colors.GREEN}Projeto: Manual Prático de Uso do Google Gemini (Material Oficial do Google)
Autor: Rogenrique | DIO Santander Bootcamp 2026
{Colors.CYAN}==============================================================================={Colors.END}
""")

def print_step_header(step_num, title):
    print(f"\n{Colors.HEADER}{Colors.BOLD}▶ PASSO {step_num}: {title.upper()}{Colors.END}")
    print(f"{Colors.BLUE}{'━' * 70}{Colors.END}")

def copy_to_clipboard(text: str):
    """Copia texto para a área de transferência do Windows/Linux/Mac."""
    try:
        if sys.platform == "win32":
            subprocess.run(["powershell", "-Command", f"Set-Clipboard -Value @'\n{text}\n'@"], check=True)
            return True
        elif sys.platform == "darwin":
            p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
            p.communicate(text.encode("utf-8"))
            return True
        else:
            p = subprocess.Popen(["xclip", "-selection", "clipboard"], stdin=subprocess.PIPE)
            p.communicate(text.encode("utf-8"))
            return True
    except Exception:
        return False

# -----------------------------------------------------------------------------
# PASSO 1: Gestão de Fontes e Abertura do NotebookLM
# -----------------------------------------------------------------------------
def run_step_1(open_browser=True):
    """
    Passo 1: Ingestão de Fontes Oficiais & Abertura do Google NotebookLM.
    """
    print_step_header(1, "Curadoria de Fontes Oficiais & Setup do NotebookLM")
    
    fontes_file = DOCS_DIR / "fontes_oficiais.md"
    if not fontes_file.exists():
        print(f"{Colors.RED}❌ Arquivo fontes_oficiais.md não encontrado em {DOCS_DIR}{Colors.END}")
        return False

    print(f"{Colors.CYAN}📖 Lendo catálogo de fontes oficiais da Google...{Colors.END}\n")
    
    fontes = [
        {
            "nome": "Google Workspace Prompting Guide 101",
            "url": "https://workspace.google.com/",
            "foco": "Metodologia dos 4 Pilares (Persona, Task, Context, Format) e Casos de Uso Corporativos."
        },
        {
            "nome": "Google DeepMind - Gemini Overview & Multimodal Architecture",
            "url": "https://deepmind.google/technologies/gemini/",
            "foco": "Capacidades Nativas Multimodais e Janela de Contexto de 1M a 2M Tokens."
        },
        {
            "nome": "Google AI Studio & Vertex AI Prompt Design",
            "url": "https://ai.google.dev/docs",
            "foco": "System Instructions, Parâmetros (Temperature, Top-K, Top-P) e Técnicas Few-Shot."
        },
        {
            "nome": "Google NotebookLM Portal Oficial",
            "url": "https://notebooklm.google.com/",
            "foco": "Grounding estrito, Citações Inline e Síntese em Áudio (Audio Overview)."
        }
    ]

    for i, fonte in enumerate(fontes, 1):
        print(f"{Colors.BOLD}{i}. {fonte['nome']}{Colors.END}")
        print(f"   🔗 Link: {Colors.BLUE}{fonte['url']}{Colors.END}")
        print(f"   💡 Foco: {fonte['foco']}\n")

    if open_browser:
        print(f"{Colors.YELLOW}🌐 Abrindo o Google NotebookLM e as fontes no seu navegador padrão...{Colors.END}")
        webbrowser.open("https://notebooklm.google.com/")
        time.sleep(1)
        print(f"{Colors.GREEN}✅ Google NotebookLM aberto com sucesso!{Colors.END}")
        print(f"{Colors.GREEN}💡 Crie o caderno: 'Manual Prático Google Gemini - Material Oficial' e anexe as fontes.{Colors.END}")

    return True

# -----------------------------------------------------------------------------
# PASSO 2: Motor de Engenharia de Prompts (4 Pilares da Google)
# -----------------------------------------------------------------------------
def parse_prompts_file():
    """Extrai os prompts organizados por fase do arquivo PROMPTS.md."""
    prompts_file = BASE_DIR / "PROMPTS.md"
    if not prompts_file.exists():
        return {}
    
    content = prompts_file.read_text(encoding="utf-8")
    sections = re.findall(r"###\s+(?:📝|🔍|❓|📧|📊|📄|🎨|🖼️|🛡️|📻)\s+Prompt\s+([\d\.]+)\s+—\s+([^\n]+)\n```text\n(.*?)\n```", content, re.DOTALL)
    
    catalog = {}
    for num, title, prompt_body in sections:
        catalog[num] = {
            "title": title.strip(),
            "body": prompt_body.strip()
        }
    return catalog

def evaluate_prompt_quality(prompt_text: str):
    """Analisa se o prompt atende à fórmula dos 4 pilares do Google."""
    scores = {
        "Persona": bool(re.search(r"persona|atue como|você é|especialista|consultor", prompt_text, re.IGNORECASE)),
        "Task": bool(re.search(r"task|tarefa|crie|redija|analise|estruture|liste|classifique|resuma", prompt_text, re.IGNORECASE)),
        "Context": bool(re.search(r"context|contexto|cenário|considerando|empresa|dados|tabela|fonte", prompt_text, re.IGNORECASE)),
        "Format": bool(re.search(r"format|formato|tabela|markdown|bullet|tópicos|json|saída|resposta", prompt_text, re.IGNORECASE))
    }
    return scores

def run_step_2(interactive=True):
    """
    Passo 2: Execução, Validação e Teste do Catálogo de Prompts no NotebookLM.
    """
    print_step_header(2, "Motor de Engenharia de Prompts (4 Pilares da Google)")
    
    catalog = parse_prompts_file()
    if not catalog:
        print(f"{Colors.RED}❌ Nenhum prompt encontrado em PROMPTS.md{Colors.END}")
        return False

    print(f"{Colors.CYAN}📋 Foram carregados {len(catalog)} prompts estratégicos catalogados:{Colors.END}\n")
    for key, item in catalog.items():
        print(f"  [{Colors.BOLD}{key}{Colors.END}] {item['title']}")

    print(f"\n{Colors.YELLOW}Escolha um prompt para inspecionar, avaliar e copiar para o NotebookLM:{Colors.END}")
    
    selected_key = "1.2"
    if interactive:
        try:
            choice = input(f"{Colors.BOLD}Digite o número do prompt (ex: 1.1, 1.2, 2.1, 3.2, 4.1) [Padrão: 1.2]: {Colors.END}").strip()
            if choice in catalog:
                selected_key = choice
        except (KeyboardInterrupt, EOFError):
            pass

    selected_prompt = catalog.get(selected_key, catalog["1.2"])
    print(f"\n{Colors.GREEN}{Colors.BOLD}🎯 Prompt Selecionado: [{selected_key}] {selected_prompt['title']}{Colors.END}")
    print(f"{Colors.BLUE}{'─' * 60}{Colors.END}")
    print(selected_prompt['body'])
    print(f"{Colors.BLUE}{'─' * 60}{Colors.END}")

    # Avaliação do Prompt segundo os 4 Pilares da Google
    print(f"\n{Colors.BOLD}🔍 Avaliação de Qualidade (Fórmula dos 4 Pilares Google):{Colors.END}")
    scores = evaluate_prompt_quality(selected_prompt['body'])
    for pillar, passed in scores.items():
        status = f"{Colors.GREEN}✔ Presente{Colors.END}" if passed else f"{Colors.YELLOW}⚠ Não explícito{Colors.END}"
        print(f"  • {pillar:10}: {status}")

    # Copiar para Clipboard
    copied = copy_to_clipboard(selected_prompt['body'])
    if copied:
        print(f"\n{Colors.GREEN}📋 Prompt copiado automaticamente para a sua Área de Transferência!{Colors.END}")
        print(f"{Colors.CYAN}💡 Basta colar (Ctrl+V) na barra de chat do seu Google NotebookLM.{Colors.END}")

    return True

# -----------------------------------------------------------------------------
# PASSO 3: Simulador e Player do Audio Overview (Podcast Deep Dive)
# -----------------------------------------------------------------------------
def speak_text_windows(text: str, voice_pt=True):
    """Reproduz áudio usando a voz nativa pt-BR do Windows (SAPI.SpVoice)."""
    try:
        # Sanitiza aspas para o comando PowerShell
        clean_text = text.replace("'", " ").replace('"', " ")
        ps_command = f"""
        Add-Type -AssemblyName System.speech
        $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
        $ptVoice = $synth.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -eq 'pt-BR' }} | Select-Object -First 1
        if ($ptVoice) {{ $synth.SelectVoice($ptVoice.VoiceInfo.Name) }}
        $synth.Rate = 1
        $synth.Speak('{clean_text}')
        """
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_command], check=True, capture_output=True)
        return True
    except Exception:
        return False

def run_step_3(play_audio=False):
    """
    Passo 3: Síntese e Execução do Audio Overview (Podcast com 2 Anfitriões de IA).
    """
    print_step_header(3, "Simulador & Roteiro do Audio Overview (Podcast Deep Dive)")
    
    roteiro_file = DOCS_DIR / "roteiro_podcast_audio.md"
    if not roteiro_file.exists():
        print(f"{Colors.RED}❌ Arquivo roteiro_podcast_audio.md não encontrado.{Colors.END}")
        return False

    print(f"{Colors.CYAN}🎙️ Transcrição do Podcast com os Anfitriões de IA (Alex & Sam):{Colors.END}\n")
    
    dialogo = [
        ("Alex (Host 1)", "Olá a todos! Sejam muito bem-vindos. Hoje vamos mergulhar fundo no material oficial do Google Gemini e descobrir como aplicar a fórmula dos 4 pilares: Persona, Task, Context e Format!"),
        ("Sam (Host 2)", "Com certeza, Alex! Quando você estrutura um prompt definindo quem a IA representa, qual é a tarefa exata e as restrições de contexto, o resultado deixa de ser genérico e vira uma consultoria técnica de alto nível."),
        ("Alex (Host 1)", "E tem mais: a janela de contexto gigante de até 2 milhões de tokens permite cruzar livros, códigos e documentações inteiras em um único prompt no NotebookLM."),
        ("Sam (Host 2)", "E o principal: o NotebookLM elimina as alucinações porque trabalha com Grounding fechado nas fontes enviadas, gerando citações clicáveis e verificáveis!")
    ]

    for speaker, fala in dialogo:
        color = Colors.GREEN if "Alex" in speaker else Colors.CYAN
        print(f"{color}{Colors.BOLD}[{speaker}]:{Colors.END} {fala}")
        if play_audio and sys.platform == "win32":
            speak_text_windows(fala)
        else:
            time.sleep(0.5)

    print(f"\n{Colors.YELLOW}💡 Para ouvir a versão original gerada pela Google:{Colors.END}")
    print(f"   No seu caderno do NotebookLM, vá em 'Notebook Guide' e clique em 'Generate' na seção Audio Overview.")
    return True

# -----------------------------------------------------------------------------
# PASSO 4: Auditoria de Conformidade DIO e Relatório de Entrega
# -----------------------------------------------------------------------------
def run_step_4():
    """
    Passo 4: Validação de Conformidade DIO, Estatísticas e Preparação de Entrega.
    """
    print_step_header(4, "Auditoria de Conformidade DIO & Relatório de Entrega")

    checklist = [
        ("README.md Principal", BASE_DIR / "README.md", 1500),
        ("Catálogo de Prompts (PROMPTS.md)", BASE_DIR / "PROMPTS.md", 2000),
        ("Manual Prático do Gemini", DOCS_DIR / "manual_pratico_gemini.md", 3000),
        ("FAQ & Glossário de IA", DOCS_DIR / "faq_e_glossario.md", 2000),
        ("Roteiro do Audio Overview", DOCS_DIR / "roteiro_podcast_audio.md", 1500),
        ("Catálogo de Fontes Oficiais", DOCS_DIR / "fontes_oficiais.md", 1000)
    ]

    all_passed = True
    print(f"{Colors.BOLD}{'Artefato':<35} {'Tamanho (Bytes)':<18} {'Status':<15}{Colors.END}")
    print(f"{Colors.BLUE}{'─' * 68}{Colors.END}")

    total_bytes = 0
    for name, path, min_size in checklist:
        if path.exists() and path.stat().st_size >= min_size:
            size = path.stat().st_size
            total_bytes += size
            print(f"{name:<35} {size:<18} {Colors.GREEN}✔ Conforme{Colors.END}")
        else:
            all_passed = False
            size = path.stat().st_size if path.exists() else 0
            print(f"{name:<35} {size:<18} {Colors.RED}✖ Incompleto{Colors.END}")

    print(f"{Colors.BLUE}{'─' * 68}{Colors.END}")
    print(f"📦 Total de Conteúdo Documentado: {Colors.BOLD}{total_bytes / 1024:.2f} KB{Colors.END}")

    if all_passed:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 PARABÉNS! Todos os 6 critérios de entrega da DIO foram atingidos com 100% de conformidade!{Colors.END}")
        print(f"\n{Colors.CYAN}📋 Passos finais para submissão na plataforma da DIO:{Colors.END}")
        print(f"  1. Publique os arquivos no seu repositório GitHub:")
        print(f"     {Colors.BOLD}git add . && git commit -m 'feat: entrega completa desafio notebooklm gemini' && git push origin main{Colors.END}")
        print(f"  2. Copie a URL do repositório no GitHub.")
        print(f"  3. Cole o link no campo de entrega do desafio no portal da DIO:")
        print(f"     {Colors.BLUE}https://web.dio.me/lab/acelere-sua-aprendizagem-com-ia-explore-o-poder-do-notebooklm{Colors.END}")
    else:
        print(f"\n{Colors.RED}⚠ Existem arquivos pendentes ou com conteúdo insuficiente.{Colors.END}")

    return all_passed

# -----------------------------------------------------------------------------
# Ponto de Entrada Principal (CLI)
# -----------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Executor Automatizado para o Desafio DIO: NotebookLM & Google Gemini"
    )
    parser.add_argument("--step", type=int, choices=[1, 2, 3, 4], help="Executa um passo específico (1 a 4)")
    parser.add_argument("--all", action="store_true", help="Executa todos os 4 passos sequencialmente")
    parser.add_argument("--audio", action="store_true", help="Reproduz áudio com narração em voz no Passo 3")
    parser.add_argument("--no-browser", action="store_true", help="Não abre o navegador no Passo 1")

    args = parser.parse_args()
    print_banner()

    if args.step:
        if args.step == 1:
            run_step_1(open_browser=not args.no_browser)
        elif args.step == 2:
            run_step_2(interactive=True)
        elif args.step == 3:
            run_step_3(play_audio=args.audio)
        elif args.step == 4:
            run_step_4()
    elif args.all:
        run_step_1(open_browser=not args.no_browser)
        time.sleep(1)
        run_step_2(interactive=False)
        time.sleep(1)
        run_step_3(play_audio=args.audio)
        time.sleep(1)
        run_step_4()
    else:
        # Menu Interativo
        while True:
            print(f"\n{Colors.BOLD}Selecione uma opção para executar:{Colors.END}")
            print(f"  [{Colors.CYAN}1{Colors.END}] Passo 1: Curadoria de Fontes & Setup do Google NotebookLM")
            print(f"  [{Colors.CYAN}2{Colors.END}] Passo 2: Motor de Prompts (4 Pilares da Google + Clipboard)")
            print(f"  [{Colors.CYAN}3{Colors.END}] Passo 3: Simulador do Audio Overview (Podcast Deep Dive)")
            print(f"  [{Colors.CYAN}4{Colors.END}] Passo 4: Auditoria de Conformidade DIO & Relatório Final")
            print(f"  [{Colors.GREEN}A{Colors.END}] Executar TODOS os 4 Passos Sequencialmente")
            print(f"  [{Colors.RED}Q{Colors.END}] Sair")

            try:
                choice = input(f"\n{Colors.BOLD}Opção desejada [1/2/3/4/A/Q]: {Colors.END}").strip().upper()
            except (KeyboardInterrupt, EOFError):
                print(f"\n{Colors.YELLOW}Encerrando executor.{Colors.END}")
                break

            if choice == "1":
                run_step_1(open_browser=True)
            elif choice == "2":
                run_step_2(interactive=True)
            elif choice == "3":
                run_step_3(play_audio=True)
            elif choice == "4":
                run_step_4()
            elif choice == "A":
                run_step_1(open_browser=False)
                run_step_2(interactive=False)
                run_step_3(play_audio=False)
                run_step_4()
            elif choice in ["Q", "QUIT", "SAIR", "EXIT"]:
                print(f"\n{Colors.GREEN}👋 Execução concluída com sucesso! Bons estudos na DIO!{Colors.END}")
                break
            else:
                print(f"{Colors.RED}Opção inválida. Tente novamente.{Colors.END}")

if __name__ == "__main__":
    main()
