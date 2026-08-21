import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import PieChart, BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import CellIsRule

def create_investment_spreadsheet(filename="Controle_Investimentos_Santander_DIO.xlsx"):
    wb = openpyxl.Workbook()
    wb.remove(wb.active) # Remove default sheet

    # -------------------------------------------------------------
    # STYLES & COLOR PALETTE (Modern Santander / Fintech Theme)
    # -------------------------------------------------------------
    NAVY_DARK = "0F172A"       # Main branding headers
    NAVY_LIGHT = "1E293B"      # Subheaders
    ACCENT_RED = "EC0000"      # Santander Brand Red Accent
    ACCENT_BLUE = "2563EB"     # Secondary Tech Blue
    BG_LIGHT_GRAY = "F8FAFC"   # Alternate rows
    BORDER_COLOR = "CBD5E1"    # Clean borders
    
    # Financial indicators
    GREEN_FILL = "DCFCE7"      # Profit / Success background
    GREEN_TEXT = "166534"      # Profit text
    RED_FILL = "FEE2E2"        # Loss / Danger background
    RED_TEXT = "991B1B"        # Loss text

    # Font definitions
    font_main_title = Font(name="Segoe UI", size=15, bold=True, color="FFFFFF")
    font_subtitle = Font(name="Segoe UI", size=10, italic=True, color="E2E8F0")
    font_section_header = Font(name="Segoe UI", size=11, bold=True, color="0F172A")
    font_tbl_header = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
    font_body = Font(name="Segoe UI", size=10, color="0F172A")
    font_bold = Font(name="Segoe UI", size=10, bold=True, color="0F172A")
    font_kpi_num = Font(name="Segoe UI", size=14, bold=True, color="0F172A")
    font_kpi_label = Font(name="Segoe UI", size=9, bold=True, color="475569")
    font_kpi_sub = Font(name="Segoe UI", size=8, italic=True, color="64748B")

    # Fills
    fill_header_main = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
    fill_header_sec = PatternFill(start_color=NAVY_LIGHT, end_color=NAVY_LIGHT, fill_type="solid")
    fill_header_accent = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
    fill_zebra = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
    fill_kpi_card = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
    fill_kpi_top_blue = PatternFill(start_color="EFF6FF", end_color="EFF6FF", fill_type="solid")
    fill_kpi_top_green = PatternFill(start_color="F0FDF4", end_color="F0FDF4", fill_type="solid")
    fill_kpi_top_gold = PatternFill(start_color="FFFBEB", end_color="FFFBEB", fill_type="solid")
    fill_total_row = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

    # Alignments
    align_center = Alignment(horizontal="center", vertical="center")
    align_left = Alignment(horizontal="left", vertical="center")
    align_right = Alignment(horizontal="right", vertical="center")
    align_wrap_center = Alignment(horizontal="center", vertical="center", wrap_text=True)

    # Borders
    thin_border_side = Side(style="thin", color=BORDER_COLOR)
    thin_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)
    double_bottom_border = Border(top=thin_border_side, bottom=Side(style="double", color=NAVY_DARK), left=thin_border_side, right=thin_border_side)

    # Number Formats
    FMT_CURRENCY = 'R$ #,##0.00;[Red]-R$ #,##0.00;"R$ 0.00"'
    FMT_PERCENT = '0.00%'
    FMT_INTEGER = '#,##0'
    FMT_DATE = 'DD/MM/YYYY'

    # =============================================================
    # 1. ABA DASHBOARD (PAINEL EXECUTIVO)
    # =============================================================
    ws_dash = wb.create_sheet(title="Dashboard")
    ws_dash.views.sheetView[0].showGridLines = True

    # Main Banner
    ws_dash.merge_cells("A1:K1")
    ws_dash["A1"] = "SANTANDER | DIO - FERRAMENTA DE CONTROLE DE INVESTIMENTOS"
    ws_dash["A1"].font = font_main_title
    ws_dash["A1"].fill = fill_header_main
    ws_dash["A1"].alignment = align_center

    ws_dash.merge_cells("A2:K2")
    ws_dash["A2"] = "Painel Executivo de Gestão Patrimonial, Alocação Estratégica e Renda Passiva"
    ws_dash["A2"].font = font_subtitle
    ws_dash["A2"].fill = fill_header_main
    ws_dash["A2"].alignment = align_center

    ws_dash.row_dimensions[1].height = 32
    ws_dash.row_dimensions[2].height = 20
    ws_dash.row_dimensions[3].height = 8

    # Helper function for KPI cards
    def create_kpi_card(ws, col_start, col_end, label, formula_val, num_format, subtext="", top_fill=fill_kpi_top_blue):
        c_start = get_column_letter(col_start)
        c_end = get_column_letter(col_end)
        
        # Row 4: Label
        ws.merge_cells(f"{c_start}4:{c_end}4")
        cell_lbl = ws[f"{c_start}4"]
        cell_lbl.value = label
        cell_lbl.font = font_kpi_label
        cell_lbl.alignment = align_center
        cell_lbl.fill = top_fill

        # Row 5: Value
        ws.merge_cells(f"{c_start}5:{c_end}5")
        cell_val = ws[f"{c_start}5"]
        cell_val.value = formula_val
        cell_val.font = font_kpi_num
        cell_val.alignment = align_center
        cell_val.number_format = num_format
        cell_val.fill = fill_kpi_card

        # Row 6: Subtext
        ws.merge_cells(f"{c_start}6:{c_end}6")
        cell_sub = ws[f"{c_start}6"]
        cell_sub.value = subtext
        cell_sub.font = font_kpi_sub
        cell_sub.alignment = align_center
        cell_sub.fill = fill_kpi_card

        for r in range(4, 7):
            for c in range(col_start, col_end + 1):
                ws.cell(row=r, column=c).border = thin_border

    ws_dash.row_dimensions[4].height = 18
    ws_dash.row_dimensions[5].height = 28
    ws_dash.row_dimensions[6].height = 16

    # KPI 1: Patrimonio Total (Carteira!I15)
    create_kpi_card(ws_dash, 1, 2, "PATRIMÔNIO ATUAL", "=Carteira!I15", FMT_CURRENCY, "Posição Atual de Mercado", fill_kpi_top_blue)
    # KPI 2: Total Investido (Carteira!G15)
    create_kpi_card(ws_dash, 3, 4, "TOTAL INVESTIDO", "=Carteira!G15", FMT_CURRENCY, "Custo Total de Aquisição", fill_kpi_top_blue)
    # KPI 3: Lucro / Prejuízo (Carteira!J15)
    create_kpi_card(ws_dash, 5, 6, "LUCRO / PREJUÍZO", "=Carteira!J15", FMT_CURRENCY, "Ganho de Capital Atual", fill_kpi_top_green)
    # KPI 4: Rentabilidade Global (Carteira!K15)
    create_kpi_card(ws_dash, 7, 8, "RENTABILIDADE GLOBAL", "=Carteira!K15", FMT_PERCENT, "Retorno sobre Investido", fill_kpi_top_green)
    # KPI 5: Proventos Totais (Proventos!G16)
    create_kpi_card(ws_dash, 9, 10, "PROVENTOS RECEBIDOS", "=Proventos!G16", FMT_CURRENCY, "Dividendos + JCP + FIIs", fill_kpi_top_gold)
    # KPI 6: Yield on Cost Médio
    create_kpi_card(ws_dash, 11, 11, "YIELD ON COST", "=Dashboard!I5/Dashboard!C5", FMT_PERCENT, "Proventos / Investido", fill_kpi_top_gold)

    ws_dash.row_dimensions[7].height = 12

    # Section 1: Alocação por Classe de Ativo (Resumo)
    ws_dash["A8"] = "ALOCAÇÃO PATRIMONIAL POR CLASSE DE ATIVOS"
    ws_dash["A8"].font = font_section_header
    ws_dash.merge_cells("A8:F8")

    class_headers = ["Classe de Ativo", "Total Investido", "Valor Atual", "Rentabilidade", "Alocação Atual", "Meta Alocação"]
    for col_idx, text in enumerate(class_headers, 1):
        cell = ws_dash.cell(row=9, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_sec
        cell.alignment = align_center
        cell.border = thin_border
    ws_dash.row_dimensions[9].height = 22

    classes_data = [
        ("Ações Brasil", 0.35),
        ("Fundos Imobiliários (FIIs)", 0.35),
        ("Renda Fixa", 0.20),
        ("Internacional (BDR/ETF)", 0.10),
    ]

    for idx, (label, target_pct) in enumerate(classes_data, 10):
        # A: Classe
        ws_dash.cell(row=idx, column=1, value=label).font = font_body
        ws_dash.cell(row=idx, column=1).alignment = align_left
        ws_dash.cell(row=idx, column=1).border = thin_border
        
        # B: Total Investido (Carteira!G é Total Investido, Carteira!C é Classe)
        cell_b = ws_dash.cell(row=idx, column=2, value=f'=SUMIF(Carteira!$C$3:$C$14, "{label}", Carteira!$G$3:$G$14)')
        cell_b.font = font_body
        cell_b.alignment = align_right
        cell_b.number_format = FMT_CURRENCY
        cell_b.border = thin_border

        # C: Valor Atual (Carteira!I é Valor Atual)
        cell_c = ws_dash.cell(row=idx, column=3, value=f'=SUMIF(Carteira!$C$3:$C$14, "{label}", Carteira!$I$3:$I$14)')
        cell_c.font = font_body
        cell_c.alignment = align_right
        cell_c.number_format = FMT_CURRENCY
        cell_c.border = thin_border

        # D: Rentabilidade
        cell_d = ws_dash.cell(row=idx, column=4, value=f'=IF(B{idx}>0, (C{idx}-B{idx})/B{idx}, 0)')
        cell_d.font = font_bold
        cell_d.alignment = align_right
        cell_d.number_format = FMT_PERCENT
        cell_d.border = thin_border

        # E: Alocação Atual
        cell_e = ws_dash.cell(row=idx, column=5, value=f'=IF($C$14>0, C{idx}/$C$14, 0)')
        cell_e.font = font_body
        cell_e.alignment = align_right
        cell_e.number_format = FMT_PERCENT
        cell_e.border = thin_border

        # F: Meta Alocação
        cell_f = ws_dash.cell(row=idx, column=6, value=target_pct)
        cell_f.font = font_body
        cell_f.alignment = align_right
        cell_f.number_format = FMT_PERCENT
        cell_f.border = thin_border
        
        ws_dash.row_dimensions[idx].height = 20

    # Total Row for Summary Table
    ws_dash.cell(row=14, column=1, value="TOTAL CONSOLIDADO").font = font_bold
    ws_dash.cell(row=14, column=1).alignment = align_left
    ws_dash.cell(row=14, column=1).border = double_bottom_border
    ws_dash.cell(row=14, column=1).fill = fill_total_row

    ws_dash.cell(row=14, column=2, value="=SUM(B10:B13)").font = font_bold
    ws_dash.cell(row=14, column=2).alignment = align_right
    ws_dash.cell(row=14, column=2).number_format = FMT_CURRENCY
    ws_dash.cell(row=14, column=2).border = double_bottom_border
    ws_dash.cell(row=14, column=2).fill = fill_total_row

    ws_dash.cell(row=14, column=3, value="=SUM(C10:C13)").font = font_bold
    ws_dash.cell(row=14, column=3).alignment = align_right
    ws_dash.cell(row=14, column=3).number_format = FMT_CURRENCY
    ws_dash.cell(row=14, column=3).border = double_bottom_border
    ws_dash.cell(row=14, column=3).fill = fill_total_row

    ws_dash.cell(row=14, column=4, value="=IF(B14>0, (C14-B14)/B14, 0)").font = font_bold
    ws_dash.cell(row=14, column=4).alignment = align_right
    ws_dash.cell(row=14, column=4).number_format = FMT_PERCENT
    ws_dash.cell(row=14, column=4).border = double_bottom_border
    ws_dash.cell(row=14, column=4).fill = fill_total_row

    ws_dash.cell(row=14, column=5, value="=SUM(E10:E13)").font = font_bold
    ws_dash.cell(row=14, column=5).alignment = align_right
    ws_dash.cell(row=14, column=5).number_format = FMT_PERCENT
    ws_dash.cell(row=14, column=5).border = double_bottom_border
    ws_dash.cell(row=14, column=5).fill = fill_total_row

    ws_dash.cell(row=14, column=6, value="=SUM(F10:F13)").font = font_bold
    ws_dash.cell(row=14, column=6).alignment = align_right
    ws_dash.cell(row=14, column=6).number_format = FMT_PERCENT
    ws_dash.cell(row=14, column=6).border = double_bottom_border
    ws_dash.cell(row=14, column=6).fill = fill_total_row
    ws_dash.row_dimensions[14].height = 22

    # Pie Chart: Alocação por Classe de Ativo
    pie = PieChart()
    pie.title = "Alocação Patrimonial Atual (% por Classe)"
    labels = Reference(ws_dash, min_col=1, min_row=10, max_row=13)
    data = Reference(ws_dash, min_col=3, min_row=9, max_row=13)
    pie.add_data(data, titles_from_data=True)
    pie.set_categories(labels)
    pie.width = 16
    pie.height = 8.5
    pie.dataLabels = DataLabelList()
    pie.dataLabels.showPercent = True
    pie.dataLabels.showVal = False
    ws_dash.add_chart(pie, "G8")

    # Section 2: Top Posições
    ws_dash["A16"] = "TOP 5 ATIVOS DA CARTEIRA POR VALOR DE MERCADO"
    ws_dash["A16"].font = font_section_header
    ws_dash.merge_cells("A16:F16")

    top_headers = ["Ticker", "Nome do Ativo", "Classe", "Valor Mercado", "Rentabilidade", "% Carteira"]
    for col_idx, text in enumerate(top_headers, 1):
        cell = ws_dash.cell(row=17, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_sec
        cell.alignment = align_center
        cell.border = thin_border
    ws_dash.row_dimensions[17].height = 20

    # Referencing top rows from Carteira
    for i in range(1, 6):
        r = 17 + i
        cart_r = 2 + i
        ws_dash.cell(row=r, column=1, value=f"=Carteira!A{cart_r}").font = font_bold
        ws_dash.cell(row=r, column=1).alignment = align_center
        ws_dash.cell(row=r, column=1).border = thin_border

        ws_dash.cell(row=r, column=2, value=f"=Carteira!B{cart_r}").font = font_body
        ws_dash.cell(row=r, column=2).alignment = align_left
        ws_dash.cell(row=r, column=2).border = thin_border

        ws_dash.cell(row=r, column=3, value=f"=Carteira!C{cart_r}").font = font_body
        ws_dash.cell(row=r, column=3).alignment = align_left
        ws_dash.cell(row=r, column=3).border = thin_border

        # Valor Atual is Column I in Carteira
        ws_dash.cell(row=r, column=4, value=f"=Carteira!I{cart_r}").font = font_body
        ws_dash.cell(row=r, column=4).alignment = align_right
        ws_dash.cell(row=r, column=4).number_format = FMT_CURRENCY
        ws_dash.cell(row=r, column=4).border = thin_border

        # Rentabilidade is Column K in Carteira
        ws_dash.cell(row=r, column=5, value=f"=Carteira!K{cart_r}").font = font_bold
        ws_dash.cell(row=r, column=5).alignment = align_right
        ws_dash.cell(row=r, column=5).number_format = FMT_PERCENT
        ws_dash.cell(row=r, column=5).border = thin_border

        # % Carteira is Column L in Carteira
        ws_dash.cell(row=r, column=6, value=f"=Carteira!L{cart_r}").font = font_body
        ws_dash.cell(row=r, column=6).alignment = align_right
        ws_dash.cell(row=r, column=6).number_format = FMT_PERCENT
        ws_dash.cell(row=r, column=6).border = thin_border
        ws_dash.row_dimensions[r].height = 19

    # Bar chart for Top Assets
    bar = BarChart()
    bar.type = "col"
    bar.style = 10
    bar.title = "Distribuição de Valor por Ativo (R$)"
    bar.y_axis.title = "Valor de Mercado (R$)"
    bar.x_axis.title = "Ativo"
    bar_data = Reference(ws_dash, min_col=4, min_row=17, max_row=22)
    bar_cats = Reference(ws_dash, min_col=1, min_row=18, max_row=22)
    bar.add_data(bar_data, titles_from_data=True)
    bar.set_categories(bar_cats)
    bar.legend = None
    bar.width = 16
    bar.height = 8.5
    ws_dash.add_chart(bar, "G17")

    # Quick Guide Box
    ws_dash["A24"] = "📌 NOTAS & INSTRUÇÕES DE REBALANCEAMENTO INTELIGENTE"
    ws_dash["A24"].font = font_section_header
    ws_dash.merge_cells("A24:K24")

    instructions = [
        "1. Os cálculos do Dashboard são 100% automatizados e alimentados pelas abas 'Carteira', 'Transacoes' e 'Proventos'.",
        "2. Para registrar novos aportes ou compras, preencha diretamente a aba 'Transacoes' (o preço médio e quantidade atualizam na Carteira).",
        "3. A meta de alocação recomendada visa equilibrar risco e retorno (35% Ações B3, 35% FIIs de Renda Passiva, 20% Renda Fixa e 10% Internacional).",
        "4. Acompanhe a evolução de longo prazo e simulações do 'efeito bola de neve' na aba 'Simulador'."
    ]

    for idx, inst in enumerate(instructions, 25):
        ws_dash.cell(row=idx, column=1, value=inst).font = font_body
        ws_dash.cell(row=idx, column=1).alignment = align_left
        ws_dash.merge_cells(f"A{idx}:K{idx}")
        ws_dash.row_dimensions[idx].height = 18

    # =============================================================
    # 2. ABA CARTEIRA (POSIÇÃO CONSOLIDADA)
    # =============================================================
    ws_cart = wb.create_sheet(title="Carteira")
    ws_cart.views.sheetView[0].showGridLines = True

    # Title
    ws_cart.merge_cells("A1:M1")
    ws_cart["A1"] = "POSIÇÃO CONSOLIDADA DA CARTEIRA DE INVESTIMENTOS"
    ws_cart["A1"].font = font_main_title
    ws_cart["A1"].fill = fill_header_main
    ws_cart["A1"].alignment = align_center
    ws_cart.row_dimensions[1].height = 30

    carteira_headers = [
        "Ticker", "Nome do Ativo", "Classe de Ativo", "Setor / Tipo",
        "Qtd Total", "Preço Médio", "Total Investido", "Cotação Atual",
        "Valor Atual", "Lucro / Prejuízo", "Rentabilidade", "% Carteira", "Proventos Acum."
    ]

    for col_idx, text in enumerate(carteira_headers, 1):
        cell = ws_cart.cell(row=2, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_accent
        cell.alignment = align_wrap_center
        cell.border = thin_border
    ws_cart.row_dimensions[2].height = 26

    # Sample Assets Data
    assets_raw = [
        ("PETR4", "Petrobras PN", "Ações Brasil", "Petróleo e Gás", 150, 36.50, 38.80),
        ("VALE3", "Vale S.A. ON", "Ações Brasil", "Mineração e Siderurgia", 100, 62.00, 58.90),
        ("ITUB4", "Itaú Unibanco PN", "Ações Brasil", "Bancos / Financeiro", 200, 32.20, 35.40),
        ("WEGE3", "WEG S.A. ON", "Ações Brasil", "Bens Industriais", 80, 48.00, 53.50),
        ("HGLG11", "CSHG Logística FII", "Fundos Imobiliários (FIIs)", "Logística e Galpões", 30, 158.00, 164.50),
        ("MXRF11", "Maxi Renda FII", "Fundos Imobiliários (FIIs)", "Papel / Recebíveis", 400, 10.15, 10.38),
        ("KNIP11", "Kinea Índices de Preços", "Fundos Imobiliários (FIIs)", "Papel / IPCA+", 45, 93.50, 96.20),
        ("XPML11", "XP Malls FII", "Fundos Imobiliários (FIIs)", "Shoppings Centers", 50, 108.00, 114.00),
        ("CDB-SAN", "CDB Santander 110% CDI", "Renda Fixa", "Pós-fixado Bancário", 1, 12000.00, 12850.00),
        ("NTNB-35", "Tesouro IPCA+ 2035", "Renda Fixa", "Títulos Públicos", 2, 3450.00, 3680.00),
        ("IVVB11", "iShares S&P 500 Fundo ETF", "Internacional (BDR/ETF)", "Índice Global EUA", 35, 295.00, 325.00),
        ("AAPL34", "Apple Inc. BDR", "Internacional (BDR/ETF)", "Tecnologia Global", 60, 58.00, 66.80),
    ]

    for idx, (ticker, nome, classe, setor, qtd, pm, cot_atual) in enumerate(assets_raw, 3):
        fill_row = fill_zebra if idx % 2 == 0 else PatternFill(fill_type=None)
        
        # A: Ticker
        ws_cart.cell(row=idx, column=1, value=ticker).alignment = align_center
        ws_cart.cell(row=idx, column=1).font = font_bold
        
        # B: Nome
        ws_cart.cell(row=idx, column=2, value=nome).alignment = align_left
        ws_cart.cell(row=idx, column=2).font = font_body
        
        # C: Classe
        ws_cart.cell(row=idx, column=3, value=classe).alignment = align_left
        ws_cart.cell(row=idx, column=3).font = font_body
        
        # D: Setor
        ws_cart.cell(row=idx, column=4, value=setor).alignment = align_left
        ws_cart.cell(row=idx, column=4).font = font_body
        
        # E: Qtd Total
        ws_cart.cell(row=idx, column=5, value=qtd).alignment = align_right
        ws_cart.cell(row=idx, column=5).font = font_body
        ws_cart.cell(row=idx, column=5).number_format = FMT_INTEGER
        
        # F: Preço Médio
        ws_cart.cell(row=idx, column=6, value=pm).alignment = align_right
        ws_cart.cell(row=idx, column=6).font = font_body
        ws_cart.cell(row=idx, column=6).number_format = FMT_CURRENCY
        
        # G: Total Investido (Qtd * PM)
        ws_cart.cell(row=idx, column=7, value=f"=E{idx}*F{idx}").alignment = align_right
        ws_cart.cell(row=idx, column=7).font = font_body
        ws_cart.cell(row=idx, column=7).number_format = FMT_CURRENCY
        
        # H: Cotação Atual
        ws_cart.cell(row=idx, column=8, value=cot_atual).alignment = align_right
        ws_cart.cell(row=idx, column=8).font = font_body
        ws_cart.cell(row=idx, column=8).number_format = FMT_CURRENCY
        
        # I: Valor Atual (Qtd * CotacaoAtual)
        ws_cart.cell(row=idx, column=9, value=f"=E{idx}*H{idx}").alignment = align_right
        ws_cart.cell(row=idx, column=9).font = font_bold
        ws_cart.cell(row=idx, column=9).number_format = FMT_CURRENCY
        
        # J: Lucro / Prejuízo (Valor Atual - Total Investido)
        ws_cart.cell(row=idx, column=10, value=f"=I{idx}-G{idx}").alignment = align_right
        ws_cart.cell(row=idx, column=10).font = font_bold
        ws_cart.cell(row=idx, column=10).number_format = FMT_CURRENCY
        
        # K: Rentabilidade %
        ws_cart.cell(row=idx, column=11, value=f"=IF(G{idx}>0, J{idx}/G{idx}, 0)").alignment = align_right
        ws_cart.cell(row=idx, column=11).font = font_bold
        ws_cart.cell(row=idx, column=11).number_format = FMT_PERCENT
        
        # L: % da Carteira
        ws_cart.cell(row=idx, column=12, value=f"=IF($I$15>0, I{idx}/$I$15, 0)").alignment = align_right
        ws_cart.cell(row=idx, column=12).font = font_body
        ws_cart.cell(row=idx, column=12).number_format = FMT_PERCENT
        
        # M: Proventos Acumulados (SOMASE em Proventos)
        ws_cart.cell(row=idx, column=13, value=f'=SUMIF(Proventos!$C$3:$C$30, A{idx}, Proventos!$G$3:$G$30)').alignment = align_right
        ws_cart.cell(row=idx, column=13).font = font_body
        ws_cart.cell(row=idx, column=13).number_format = FMT_CURRENCY

        for c in range(1, 14):
            c_cell = ws_cart.cell(row=idx, column=c)
            c_cell.border = thin_border
            if fill_row.fill_type:
                c_cell.fill = fill_row

        ws_cart.row_dimensions[idx].height = 20

    # Total Row
    tot_row = 15
    ws_cart.cell(row=tot_row, column=1, value="TOTAL GERAL").font = font_bold
    ws_cart.cell(row=tot_row, column=1).alignment = align_center
    ws_cart.cell(row=tot_row, column=1).border = double_bottom_border
    ws_cart.cell(row=tot_row, column=1).fill = fill_total_row

    for c in range(2, 7):
        cell_empty = ws_cart.cell(row=tot_row, column=c, value="")
        cell_empty.border = double_bottom_border
        cell_empty.fill = fill_total_row
    
    # G15: Total Investido
    cell_tot_inv = ws_cart.cell(row=tot_row, column=7, value="=SUM(G3:G14)")
    cell_tot_inv.font = font_bold
    cell_tot_inv.alignment = align_right
    cell_tot_inv.number_format = FMT_CURRENCY
    cell_tot_inv.border = double_bottom_border
    cell_tot_inv.fill = fill_total_row

    # H15: Cotação
    ws_cart.cell(row=tot_row, column=8, value="").border = double_bottom_border
    ws_cart.cell(row=tot_row, column=8).fill = fill_total_row

    # I15: Valor de Mercado
    cell_tot_val = ws_cart.cell(row=tot_row, column=9, value="=SUM(I3:I14)")
    cell_tot_val.font = font_bold
    cell_tot_val.alignment = align_right
    cell_tot_val.number_format = FMT_CURRENCY
    cell_tot_val.border = double_bottom_border
    cell_tot_val.fill = fill_total_row

    # J15: Lucro / Prej Total
    cell_tot_luc = ws_cart.cell(row=tot_row, column=10, value="=SUM(J3:J14)")
    cell_tot_luc.font = font_bold
    cell_tot_luc.alignment = align_right
    cell_tot_luc.number_format = FMT_CURRENCY
    cell_tot_luc.border = double_bottom_border
    cell_tot_luc.fill = fill_total_row

    # K15: Rentabilidade Global
    cell_tot_rent = ws_cart.cell(row=tot_row, column=11, value="=IF(G15>0, J15/G15, 0)")
    cell_tot_rent.font = font_bold
    cell_tot_rent.alignment = align_right
    cell_tot_rent.number_format = FMT_PERCENT
    cell_tot_rent.border = double_bottom_border
    cell_tot_rent.fill = fill_total_row

    # L15: % Total
    cell_tot_pct = ws_cart.cell(row=tot_row, column=12, value="=SUM(L3:L14)")
    cell_tot_pct.font = font_bold
    cell_tot_pct.alignment = align_right
    cell_tot_pct.number_format = FMT_PERCENT
    cell_tot_pct.border = double_bottom_border
    cell_tot_pct.fill = fill_total_row

    # M15: Proventos Totais
    cell_tot_prov = ws_cart.cell(row=tot_row, column=13, value="=SUM(M3:M14)")
    cell_tot_prov.font = font_bold
    cell_tot_prov.alignment = align_right
    cell_tot_prov.number_format = FMT_CURRENCY
    cell_tot_prov.border = double_bottom_border
    cell_tot_prov.fill = fill_total_row
    ws_cart.row_dimensions[tot_row].height = 24

    # Conditional Formatting for Rentabilidade column (K3:K14)
    green_rule = CellIsRule(operator='greaterThan', formula=['0'], stopIfTrue=True, font=Font(color=GREEN_TEXT, bold=True), fill=PatternFill(start_color=GREEN_FILL, end_color=GREEN_FILL, fill_type="solid"))
    red_rule = CellIsRule(operator='lessThan', formula=['0'], stopIfTrue=True, font=Font(color=RED_TEXT, bold=True), fill=PatternFill(start_color=RED_FILL, end_color=RED_FILL, fill_type="solid"))
    ws_cart.conditional_formatting.add('K3:K14', green_rule)
    ws_cart.conditional_formatting.add('K3:K14', red_rule)
    ws_cart.conditional_formatting.add('J3:J14', green_rule)
    ws_cart.conditional_formatting.add('J3:J14', red_rule)

    # =============================================================
    # 3. ABA TRANSAÇÕES (REGISTRO / EXTRATO)
    # =============================================================
    ws_trans = wb.create_sheet(title="Transacoes")
    ws_trans.views.sheetView[0].showGridLines = True

    # Title
    ws_trans.merge_cells("A1:K1")
    ws_trans["A1"] = "HISTÓRICO E EXTRATO DE TRANSAÇÕES OPERACIONAIS"
    ws_trans["A1"].font = font_main_title
    ws_trans["A1"].fill = fill_header_main
    ws_trans["A1"].alignment = align_center
    ws_trans.row_dimensions[1].height = 30

    trans_headers = [
        "ID", "Data", "Tipo Operação", "Ticker", "Classe Ativo",
        "Quantidade", "Preço Unitário", "Taxas / Custos", "Valor Total Operação",
        "Instituição / Corretora", "Notas / Estratégia"
    ]

    for col_idx, text in enumerate(trans_headers, 1):
        cell = ws_trans.cell(row=2, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_accent
        cell.alignment = align_wrap_center
        cell.border = thin_border
    ws_trans.row_dimensions[2].height = 26

    # Sample Transactions Data
    transactions_raw = [
        (1, "15/01/2026", "Compra", "PETR4", "Ações Brasil", 100, 36.00, 2.50, "Santander Corretora", "Aporte Estratégico Mensal"),
        (2, "15/01/2026", "Compra", "VALE3", "Ações Brasil", 100, 62.00, 2.50, "Santander Corretora", "Exposição a Commodities"),
        (3, "20/01/2026", "Compra", "HGLG11", "Fundos Imobiliários (FIIs)", 30, 158.00, 0.00, "Santander Corretora", "Foco em Renda Passiva"),
        (4, "20/01/2026", "Compra", "MXRF11", "Fundos Imobiliários (FIIs)", 400, 10.15, 0.00, "Santander Corretora", "FII de Papel / High Yield"),
        (5, "25/01/2026", "Aplicação", "CDB-SAN", "Renda Fixa", 1, 12000.00, 0.00, "Banco Santander", "Reserva de Oportunidade"),
        (6, "28/01/2026", "Compra", "IVVB11", "Internacional (BDR/ETF)", 35, 295.00, 2.50, "Santander Corretora", "Diversificação em Dólar"),
        (7, "10/02/2026", "Compra", "PETR4", "Ações Brasil", 50, 37.50, 2.00, "Santander Corretora", "Aumento de Posição"),
        (8, "12/02/2026", "Compra", "ITUB4", "Ações Brasil", 200, 32.20, 2.50, "Santander Corretora", "Setor Bancário Sólido"),
        (9, "15/02/2026", "Compra", "WEGE3", "Ações Brasil", 80, 48.00, 2.50, "Santander Corretora", "Empresa de Alto Crescimento"),
        (10, "18/02/2026", "Compra", "KNIP11", "Fundos Imobiliários (FIIs)", 45, 93.50, 0.00, "Santander Corretora", "Proteção contra Inflação"),
        (11, "20/02/2026", "Compra", "XPML11", "Fundos Imobiliários (FIIs)", 50, 108.00, 0.00, "Santander Corretora", "Setor de Shoppings"),
        (12, "22/02/2026", "Aplicação", "NTNB-35", "Renda Fixa", 2, 3450.00, 0.00, "Tesouro Direto", "Aposentadoria / Longo Prazo"),
        (13, "25/02/2026", "Compra", "AAPL34", "Internacional (BDR/ETF)", 60, 58.00, 2.00, "Santander Corretora", "Big Tech Americana"),
    ]

    for idx, (t_id, data_op, tipo, ticker, classe, qtd, preco, taxas, inst, notas) in enumerate(transactions_raw, 3):
        fill_row = fill_zebra if idx % 2 == 0 else PatternFill(fill_type=None)
        
        ws_trans.cell(row=idx, column=1, value=t_id).alignment = align_center
        ws_trans.cell(row=idx, column=1).font = font_body
        
        ws_trans.cell(row=idx, column=2, value=data_op).alignment = align_center
        ws_trans.cell(row=idx, column=2).font = font_body
        
        ws_trans.cell(row=idx, column=3, value=tipo).alignment = align_center
        ws_trans.cell(row=idx, column=3).font = font_bold
        
        ws_trans.cell(row=idx, column=4, value=ticker).alignment = align_center
        ws_trans.cell(row=idx, column=4).font = font_bold
        
        ws_trans.cell(row=idx, column=5, value=classe).alignment = align_left
        ws_trans.cell(row=idx, column=5).font = font_body
        
        ws_trans.cell(row=idx, column=6, value=qtd).alignment = align_right
        ws_trans.cell(row=idx, column=6).font = font_body
        ws_trans.cell(row=idx, column=6).number_format = FMT_INTEGER
        
        ws_trans.cell(row=idx, column=7, value=preco).alignment = align_right
        ws_trans.cell(row=idx, column=7).font = font_body
        ws_trans.cell(row=idx, column=7).number_format = FMT_CURRENCY
        
        ws_trans.cell(row=idx, column=8, value=taxas).alignment = align_right
        ws_trans.cell(row=idx, column=8).font = font_body
        ws_trans.cell(row=idx, column=8).number_format = FMT_CURRENCY
        
        # Formula for total operation: IF(C="Venda", (F*G)-H, (F*G)+H)
        ws_trans.cell(row=idx, column=9, value=f'=IF(C{idx}="Venda", (F{idx}*G{idx})-H{idx}, (F{idx}*G{idx})+H{idx})').alignment = align_right
        ws_trans.cell(row=idx, column=9).font = font_bold
        ws_trans.cell(row=idx, column=9).number_format = FMT_CURRENCY
        
        ws_trans.cell(row=idx, column=10, value=inst).alignment = align_left
        ws_trans.cell(row=idx, column=10).font = font_body
        
        ws_trans.cell(row=idx, column=11, value=notas).alignment = align_left
        ws_trans.cell(row=idx, column=11).font = font_body

        for c in range(1, 12):
            c_cell = ws_trans.cell(row=idx, column=c)
            c_cell.border = thin_border
            if fill_row.fill_type:
                c_cell.fill = fill_row
        ws_trans.row_dimensions[idx].height = 20

    # Total Row for Transactions
    t_tot_row = len(transactions_raw) + 3
    ws_trans.cell(row=t_tot_row, column=1, value="TOTAL").font = font_bold
    ws_trans.cell(row=t_tot_row, column=1).alignment = align_center
    ws_trans.cell(row=t_tot_row, column=1).border = double_bottom_border
    ws_trans.cell(row=t_tot_row, column=1).fill = fill_total_row

    for c in range(2, 9):
        cell_empty = ws_trans.cell(row=t_tot_row, column=c, value="")
        cell_empty.border = double_bottom_border
        cell_empty.fill = fill_total_row

    cell_t_val = ws_trans.cell(row=t_tot_row, column=9, value=f"=SUM(I3:I{t_tot_row-1})")
    cell_t_val.font = font_bold
    cell_t_val.alignment = align_right
    cell_t_val.number_format = FMT_CURRENCY
    cell_t_val.border = double_bottom_border
    cell_t_val.fill = fill_total_row

    for c in range(10, 12):
        cell_empty = ws_trans.cell(row=t_tot_row, column=c, value="")
        cell_empty.border = double_bottom_border
        cell_empty.fill = fill_total_row
    ws_trans.row_dimensions[t_tot_row].height = 22

    # =============================================================
    # 4. ABA PROVENTOS (DIVIDENDOS, JCP & RENDIMENTOS)
    # =============================================================
    ws_prov = wb.create_sheet(title="Proventos")
    ws_prov.views.sheetView[0].showGridLines = True

    # Title
    ws_prov.merge_cells("A1:I1")
    ws_prov["A1"] = "CONTROLE DE PROVENTOS E FLUXO DE RENDA PASSIVA"
    ws_prov["A1"].font = font_main_title
    ws_prov["A1"].fill = fill_header_main
    ws_prov["A1"].alignment = align_center
    ws_prov.row_dimensions[1].height = 30

    prov_headers = [
        "Data Pagamento", "Mês/Ano Ref.", "Ticker", "Tipo Provento",
        "Qtd Cotas/Ações", "Valor por Cota", "Total Recebido (R$)",
        "Corretora / Banco", "Reinvestido?"
    ]

    for col_idx, text in enumerate(prov_headers, 1):
        cell = ws_prov.cell(row=2, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_accent
        cell.alignment = align_wrap_center
        cell.border = thin_border
    ws_prov.row_dimensions[2].height = 26

    # Sample Proventos Data
    proventos_raw = [
        ("15/02/2026", "02/2026", "MXRF11", "Rendimento FII", 400, 0.09, "Santander Corretora", "Sim"),
        ("15/02/2026", "02/2026", "HGLG11", "Rendimento FII", 30, 1.10, "Santander Corretora", "Sim"),
        ("15/02/2026", "02/2026", "KNIP11", "Rendimento FII", 45, 0.85, "Santander Corretora", "Sim"),
        ("15/02/2026", "02/2026", "XPML11", "Rendimento FII", 50, 0.92, "Santander Corretora", "Sim"),
        ("20/02/2026", "02/2026", "PETR4", "Dividendo", 150, 1.45, "Santander Corretora", "Sim"),
        ("25/02/2026", "02/2026", "ITUB4", "JCP", 200, 0.28, "Santander Corretora", "Sim"),
        ("15/03/2026", "03/2026", "MXRF11", "Rendimento FII", 400, 0.10, "Santander Corretora", "Sim"),
        ("15/03/2026", "03/2026", "HGLG11", "Rendimento FII", 30, 1.10, "Santander Corretora", "Sim"),
        ("15/03/2026", "03/2026", "KNIP11", "Rendimento FII", 45, 0.88, "Santander Corretora", "Sim"),
        ("15/03/2026", "03/2026", "XPML11", "Rendimento FII", 50, 0.92, "Santander Corretora", "Sim"),
        ("22/03/2026", "03/2026", "VALE3", "Dividendo", 100, 2.30, "Santander Corretora", "Sim"),
        ("28/03/2026", "03/2026", "WEGE3", "Dividendo", 80, 0.42, "Santander Corretora", "Sim"),
        ("30/03/2026", "03/2026", "AAPL34", "Dividendo BDR", 60, 0.35, "Santander Corretora", "Sim"),
    ]

    for idx, (data_pag, mes_ref, ticker, tipo_prov, qtd, vlr_unit, inst, reinv) in enumerate(proventos_raw, 3):
        fill_row = fill_zebra if idx % 2 == 0 else PatternFill(fill_type=None)

        ws_prov.cell(row=idx, column=1, value=data_pag).alignment = align_center
        ws_prov.cell(row=idx, column=1).font = font_body

        ws_prov.cell(row=idx, column=2, value=mes_ref).alignment = align_center
        ws_prov.cell(row=idx, column=2).font = font_body

        ws_prov.cell(row=idx, column=3, value=ticker).alignment = align_center
        ws_prov.cell(row=idx, column=3).font = font_bold

        ws_prov.cell(row=idx, column=4, value=tipo_prov).alignment = align_left
        ws_prov.cell(row=idx, column=4).font = font_body

        ws_prov.cell(row=idx, column=5, value=qtd).alignment = align_right
        ws_prov.cell(row=idx, column=5).font = font_body
        ws_prov.cell(row=idx, column=5).number_format = FMT_INTEGER

        ws_prov.cell(row=idx, column=6, value=vlr_unit).alignment = align_right
        ws_prov.cell(row=idx, column=6).font = font_body
        ws_prov.cell(row=idx, column=6).number_format = FMT_CURRENCY

        # Formula: E * F
        ws_prov.cell(row=idx, column=7, value=f"=E{idx}*F{idx}").alignment = align_right
        ws_prov.cell(row=idx, column=7).font = font_bold
        ws_prov.cell(row=idx, column=7).number_format = FMT_CURRENCY

        ws_prov.cell(row=idx, column=8, value=inst).alignment = align_left
        ws_prov.cell(row=idx, column=8).font = font_body

        ws_prov.cell(row=idx, column=9, value=reinv).alignment = align_center
        ws_prov.cell(row=idx, column=9).font = font_bold

        for c in range(1, 10):
            c_cell = ws_prov.cell(row=idx, column=c)
            c_cell.border = thin_border
            if fill_row.fill_type:
                c_cell.fill = fill_row
        ws_prov.row_dimensions[idx].height = 20

    # Total Row for Proventos
    p_tot_row = len(proventos_raw) + 3
    ws_prov.cell(row=p_tot_row, column=1, value="TOTAL PROVENTOS").font = font_bold
    ws_prov.cell(row=p_tot_row, column=1).alignment = align_center
    ws_prov.cell(row=p_tot_row, column=1).border = double_bottom_border
    ws_prov.cell(row=p_tot_row, column=1).fill = fill_total_row

    for c in range(2, 7):
        cell_empty = ws_prov.cell(row=p_tot_row, column=c, value="")
        cell_empty.border = double_bottom_border
        cell_empty.fill = fill_total_row

    cell_p_val = ws_prov.cell(row=p_tot_row, column=7, value=f"=SUM(G3:G{p_tot_row-1})")
    cell_p_val.font = font_bold
    cell_p_val.alignment = align_right
    cell_p_val.number_format = FMT_CURRENCY
    cell_p_val.border = double_bottom_border
    cell_p_val.fill = fill_total_row

    for c in range(8, 10):
        cell_empty = ws_prov.cell(row=p_tot_row, column=c, value="")
        cell_empty.border = double_bottom_border
        cell_empty.fill = fill_total_row
    ws_prov.row_dimensions[p_tot_row].height = 22

    # =============================================================
    # 5. ABA SIMULADOR BOLA DE NEVE (JUROS COMPOSTOS)
    # =============================================================
    ws_sim = wb.create_sheet(title="Simulador")
    ws_sim.views.sheetView[0].showGridLines = True

    # Title
    ws_sim.merge_cells("A1:I1")
    ws_sim["A1"] = "SIMULADOR DE JUROS COMPOSTOS & EFEITO BOLA DE NEVE"
    ws_sim["A1"].font = font_main_title
    ws_sim["A1"].fill = fill_header_main
    ws_sim["A1"].alignment = align_center
    ws_sim.row_dimensions[1].height = 30

    # Simulation Parameters Card
    ws_sim["A3"] = "PARÂMETROS DA SIMULAÇÃO"
    ws_sim["A3"].font = font_section_header
    ws_sim.merge_cells("A3:D3")

    sim_params = [
        ("Patrimônio Inicial (R$)", 50000.00, FMT_CURRENCY, "Valor inicial investido"),
        ("Aporte Mensal Recorrente (R$)", 1500.00, FMT_CURRENCY, "Novo aporte todo mês"),
        ("Taxa de Retorno Anual Estimada (% a.a.)", 0.115, FMT_PERCENT, "Ex: Carteira diversificada (11,5% a.a.)"),
        ("Taxa Mensal Equivalente (% a.m.)", "=(1+B6)^(1/12)-1", FMT_PERCENT, "Taxa composta proporcional ao mês"),
        ("Dividend Yield Médio Esperado (% a.a.)", 0.085, FMT_PERCENT, "Geração de Renda Passiva média"),
        ("DY Mensal Estimado (% a.m.)", "=(1+B8)^(1/12)-1", FMT_PERCENT, "Taxa de dividendo mensal"),
        ("Prazo da Projeção (Meses)", 60, FMT_INTEGER, "Período simulado (5 anos)"),
    ]

    for idx, (label, val, num_fmt, desc) in enumerate(sim_params, 4):
        ws_sim.cell(row=idx, column=1, value=label).font = font_bold
        ws_sim.cell(row=idx, column=1).alignment = align_left
        ws_sim.cell(row=idx, column=1).border = thin_border

        cell_val = ws_sim.cell(row=idx, column=2, value=val)
        cell_val.font = font_bold
        cell_val.alignment = align_right
        cell_val.number_format = num_fmt
        cell_val.border = thin_border
        cell_val.fill = fill_kpi_top_blue

        ws_sim.cell(row=idx, column=3, value=desc).font = font_kpi_sub
        ws_sim.cell(row=idx, column=3).alignment = align_left
        ws_sim.cell(row=idx, column=3).border = thin_border
        ws_sim.merge_cells(f"C{idx}:D{idx}")
        ws_sim.row_dimensions[idx].height = 20

    # Simulation Table Headers
    ws_sim["A12"] = "PROJEÇÃO MÊS A MÊS - EVOLUÇÃO PATRIMONIAL & EFEITO BOLA DE NEVE"
    ws_sim["A12"].font = font_section_header
    ws_sim.merge_cells("A12:I12")

    sim_headers = [
        "Mês", "Ano", "Saldo Inicial (R$)", "Aporte do Mês (R$)",
        "Juros do Mês (R$)", "Renda Passiva Est. (R$)", "Saldo Final (R$)",
        "Total Aportado (R$)", "Total em Juros (R$)"
    ]

    for col_idx, text in enumerate(sim_headers, 1):
        cell = ws_sim.cell(row=13, column=col_idx, value=text)
        cell.font = font_tbl_header
        cell.fill = fill_header_accent
        cell.alignment = align_wrap_center
        cell.border = thin_border
    ws_sim.row_dimensions[13].height = 26

    # 60 Months Simulation rows
    for m in range(1, 61):
        r = 13 + m
        fill_row = fill_zebra if m % 2 == 0 else PatternFill(fill_type=None)

        # A: Mês
        ws_sim.cell(row=r, column=1, value=m).alignment = align_center
        ws_sim.cell(row=r, column=1).font = font_body

        # B: Ano
        ws_sim.cell(row=r, column=2, value=f'=INT((A{r}-1)/12)+1').alignment = align_center
        ws_sim.cell(row=r, column=2).font = font_body

        # C: Saldo Inicial (Mês 1 = $B$4, Demais = G{r-1})
        if m == 1:
            ws_sim.cell(row=r, column=3, value="=$B$4").alignment = align_right
        else:
            ws_sim.cell(row=r, column=3, value=f"=G{r-1}").alignment = align_right
        ws_sim.cell(row=r, column=3).font = font_body
        ws_sim.cell(row=r, column=3).number_format = FMT_CURRENCY

        # D: Aporte do Mês
        ws_sim.cell(row=r, column=4, value="=$B$5").alignment = align_right
        ws_sim.cell(row=r, column=4).font = font_body
        ws_sim.cell(row=r, column=4).number_format = FMT_CURRENCY

        # E: Juros do Mês ( (Saldo Inicial + Aporte) * Taxa_Mensal )
        ws_sim.cell(row=r, column=5, value=f"=(C{r}+D{r})*$B$7").alignment = align_right
        ws_sim.cell(row=r, column=5).font = font_body
        ws_sim.cell(row=r, column=5).number_format = FMT_CURRENCY

        # F: Renda Passiva Estimada ( (Saldo Inicial + Aporte) * DY_Mensal )
        ws_sim.cell(row=r, column=6, value=f"=(C{r}+D{r})*$B$9").alignment = align_right
        ws_sim.cell(row=r, column=6).font = font_bold
        ws_sim.cell(row=r, column=6).number_format = FMT_CURRENCY

        # G: Saldo Final (Saldo Inicial + Aporte + Juros)
        ws_sim.cell(row=r, column=7, value=f"=C{r}+D{r}+E{r}").alignment = align_right
        ws_sim.cell(row=r, column=7).font = font_bold
        ws_sim.cell(row=r, column=7).number_format = FMT_CURRENCY

        # H: Total Aportado Acumulado
        if m == 1:
            ws_sim.cell(row=r, column=8, value="=$B$4+D14").alignment = align_right
        else:
            ws_sim.cell(row=r, column=8, value=f"=H{r-1}+D{r}").alignment = align_right
        ws_sim.cell(row=r, column=8).font = font_body
        ws_sim.cell(row=r, column=8).number_format = FMT_CURRENCY

        # I: Total em Juros Acumulado (Saldo Final - Total Aportado)
        ws_sim.cell(row=r, column=9, value=f"=G{r}-H{r}").alignment = align_right
        ws_sim.cell(row=r, column=9).font = font_bold
        ws_sim.cell(row=r, column=9).number_format = FMT_CURRENCY

        for c in range(1, 10):
            c_cell = ws_sim.cell(row=r, column=c)
            c_cell.border = thin_border
            if fill_row.fill_type:
                c_cell.fill = fill_row
        ws_sim.row_dimensions[r].height = 19

    # Line Chart: Total Aportado vs Saldo Final
    line = LineChart()
    line.title = "Evolução Patrimonial: Total Aportado vs Saldo Final (R$)"
    line.style = 13
    line.y_axis.title = "Patrimônio (R$)"
    line.x_axis.title = "Mês de Simulação"
    
    chart_multi = Reference(ws_sim, min_col=7, max_col=8, min_row=13, max_row=73)
    chart_cats = Reference(ws_sim, min_col=1, min_row=14, max_row=73)
    line.add_data(chart_multi, titles_from_data=True)
    line.set_categories(chart_cats)
    line.width = 17
    line.height = 10
    ws_sim.add_chart(line, "F3")

    # -------------------------------------------------------------
    # AUTO-FIT COLUMN WIDTHS ACROSS ALL SHEETS
    # -------------------------------------------------------------
    for ws in wb.worksheets:
        for col in ws.columns:
            col_letter = get_column_letter(col[0].column)
            max_len = 0
            for cell in col:
                if cell.row in [1, 2, 8, 12, 16, 24] and col_letter in ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K']:
                    continue
                if cell.value:
                    val_str = str(cell.value)
                    if not val_str.startswith("="):
                        max_len = max(max_len, len(val_str))
                    else:
                        max_len = max(max_len, 12)
            adjusted_width = max(max_len + 5, 12)
            ws.column_dimensions[col_letter].width = min(adjusted_width, 35)

    # Fine tuning column widths
    ws_dash.column_dimensions['A'].width = 24
    ws_dash.column_dimensions['B'].width = 18
    ws_dash.column_dimensions['C'].width = 18
    ws_dash.column_dimensions['D'].width = 16
    ws_dash.column_dimensions['E'].width = 16
    ws_dash.column_dimensions['F'].width = 16
    ws_dash.column_dimensions['G'].width = 16
    ws_dash.column_dimensions['H'].width = 16

    ws_cart.column_dimensions['A'].width = 12
    ws_cart.column_dimensions['B'].width = 28
    ws_cart.column_dimensions['C'].width = 24
    ws_cart.column_dimensions['D'].width = 24
    ws_cart.column_dimensions['E'].width = 14
    ws_cart.column_dimensions['F'].width = 16
    ws_cart.column_dimensions['G'].width = 18
    ws_cart.column_dimensions['H'].width = 16
    ws_cart.column_dimensions['I'].width = 18
    ws_cart.column_dimensions['J'].width = 18
    ws_cart.column_dimensions['K'].width = 16
    ws_cart.column_dimensions['L'].width = 14
    ws_cart.column_dimensions['M'].width = 18

    ws_trans.column_dimensions['A'].width = 8
    ws_trans.column_dimensions['B'].width = 14
    ws_trans.column_dimensions['C'].width = 16
    ws_trans.column_dimensions['D'].width = 12
    ws_trans.column_dimensions['E'].width = 24
    ws_trans.column_dimensions['F'].width = 14
    ws_trans.column_dimensions['G'].width = 16
    ws_trans.column_dimensions['H'].width = 16
    ws_trans.column_dimensions['I'].width = 20
    ws_trans.column_dimensions['J'].width = 22
    ws_trans.column_dimensions['K'].width = 28

    ws_prov.column_dimensions['A'].width = 16
    ws_prov.column_dimensions['B'].width = 14
    ws_prov.column_dimensions['C'].width = 12
    ws_prov.column_dimensions['D'].width = 18
    ws_prov.column_dimensions['E'].width = 16
    ws_prov.column_dimensions['F'].width = 16
    ws_prov.column_dimensions['G'].width = 18
    ws_prov.column_dimensions['H'].width = 22
    ws_prov.column_dimensions['I'].width = 14

    ws_sim.column_dimensions['A'].width = 10
    ws_sim.column_dimensions['B'].width = 10
    ws_sim.column_dimensions['C'].width = 18
    ws_sim.column_dimensions['D'].width = 18
    ws_sim.column_dimensions['E'].width = 18
    ws_sim.column_dimensions['F'].width = 22
    ws_sim.column_dimensions['G'].width = 20
    ws_sim.column_dimensions['H'].width = 20
    ws_sim.column_dimensions['I'].width = 20

    # Save workbook
    wb.save(filename)
    print(f"Sucesso: Planilha gerada perfeitamente em '{filename}'.")

if __name__ == "__main__":
    create_investment_spreadsheet()
