#!/usr/bin/env python3
"""Triagem automática de evidências do IMGG (validação externa).

Uso:  python3 -I triagem_evidencias.py <pasta_ou_arquivos...> --ciclo 2024 [--json saida.json]

Para cada arquivo: extrai o texto, conta os anos citados, procura marcas de
autenticidade (assinatura eletrônica/digital, SEI, Diário Oficial etc.) e
classifica a utilidade da evidência para Adequação (ano do ciclo) e
Continuidade (ao menos um ano anterior ao ciclo). Não decide nada: aponta o
que o validador precisa conferir.
"""
import argparse, json, re, subprocess, zipfile
from collections import Counter
from pathlib import Path

ANO = re.compile(r"(?<!\d)(20[0-3]\d)(?!\d)")
DATA = re.compile(r"(?<!\d)(\d{1,2})[/.-](\d{1,2})[/.-](20[0-3]\d)(?!\d)")
DATA_EXT = re.compile(r"(\d{1,2})\s+de\s+(janeiro|fevereiro|março|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\s+de\s+(20[0-3]\d)", re.I)
AUTENT = {
    "assinatura eletrônica": r"assinad[oa]s? eletronicamente|assinatura eletr[ôo]nica",
    "assinatura digital/ICP": r"assinad[oa]s? digitalmente|assinatura digital|icp-?brasil|gov\.br/assinatura|validar\.iti",
    "SEI / código verificador": r"c[óo]digo verificador|c[óo]digo crc|\bsei\b|autenticidade deste documento",
    "Diário Oficial": r"di[áa]rio oficial|\bdoe\b|\bdom\b|\bd\.?o\.?u\.?\b|imprensa oficial",
    "ata / lista de presença": r"\bata\b|lista de presen[çc]a",
    "portaria/decreto/resolução": r"\bportaria\b|\bdecreto\b|\bresolu[çc][ãa]o\b|instru[çc][ãa]o normativa",
    "declaração do comitê": r"declara[çc][ãa]o.{0,80}(veracidade|autenticidade)|comit[êe] de aplica[çc][ãa]o",
}
NORMA_SO = r"\bportaria\b|\bdecreto\b|\bplano\b|\bprojeto\b|\bedital\b|\bcontrato\b|regimento"


def texto_pdf(p):
    try:
        out = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, timeout=120).stdout
        info = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        return out, int(m.group(1)) if m else None
    except Exception:
        return "", None


def texto_docx(p):
    with zipfile.ZipFile(p) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    return re.sub(r"<[^>]+>", " ", xml), None


def texto_xlsx(p):
    try:
        import openpyxl
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
        partes = []
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                partes.append(" ".join(str(c) for c in row if c is not None))
        return "\n".join(partes), len(wb.worksheets)
    except Exception:
        return "", None


def extrair(p):
    s = p.suffix.lower()
    if s == ".pdf":
        return texto_pdf(p)
    if s == ".docx":
        return texto_docx(p)
    if s in (".xlsx", ".xlsm"):
        return texto_xlsx(p)
    if s in (".txt", ".md", ".csv", ".html", ".htm"):
        t = p.read_text("utf8", "ignore")
        return re.sub(r"<[^>]+>", " ", t), None
    return "", None  # imagens e outros: conferência visual


def analisar(p, ciclo):
    texto, pags = extrair(p)
    t = texto.lower()
    anos = Counter(int(a) for a in ANO.findall(texto) if 2000 <= int(a) <= ciclo + 2)
    datas = [f"{d}/{m}/{a}" for d, m, a in DATA.findall(texto)][:15]
    datas += [" ".join(x) for x in DATA_EXT.findall(texto)][:10]
    marcas = [k for k, rx in AUTENT.items() if re.search(rx, t)]
    alertas = []
    if len(texto.strip()) < 40:
        alertas.append("Sem texto extraível (imagem/digitalizado): conferir visualmente datas e assinaturas")
    else:
        if anos.get(ciclo, 0) == 0:
            alertas.append(f"Não cita {ciclo} (ano do ciclo): Adequação não comprovada por este arquivo")
        if not any(a < ciclo for a in anos):
            alertas.append(f"Não cita ano anterior a {ciclo}: não sustenta Continuidade sozinho")
        if anos and max(anos) > ciclo:
            alertas.append(f"Cita ano posterior ao ciclo ({max(anos)}): pode ter sido produzido depois do ciclo; conferir")
        if anos and min(anos) < ciclo - 3 and anos.get(ciclo, 0) == 0 and anos.get(ciclo - 1, 0) == 0:
            alertas.append(f"Documento antigo (< {ciclo-3}) sem menção ao ciclo: aceitação a critério do validador")
        if not any(m in marcas for m in ("assinatura eletrônica", "assinatura digital/ICP", "SEI / código verificador", "Diário Oficial")):
            alertas.append("Sem marca de assinatura/publicação oficial detectada: verificar validade (itens 8/9 do roteiro)")
        if re.search(NORMA_SO, t) and not re.search(r"relat[óo]rio|resultado|execu[çc][ãa]o|monitoramento|\bata\b", t):
            alertas.append("Parece só normativo/plano/projeto: pode não provar a implementação")
    return {
        "arquivo": p.name,
        "paginas": pags,
        "caracteres": len(texto),
        "anos_citados": dict(sorted(anos.items())),
        "datas_exemplo": datas,
        "marcas_autenticidade": marcas,
        "cobre_ciclo": anos.get(ciclo, 0) > 0,
        "cobre_ano_anterior": any(a < ciclo for a in anos),
        "alertas": alertas,
        "inicio_texto": re.sub(r"\s+", " ", texto.strip())[:400],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("caminhos", nargs="+")
    ap.add_argument("--ciclo", type=int, required=True, help="ano do Ciclo de Aplicação (ano anterior ao da aplicação)")
    ap.add_argument("--json")
    a = ap.parse_args()
    arqs = []
    for c in a.caminhos:
        c = Path(c)
        arqs += sorted(x for x in c.rglob("*") if x.is_file()) if c.is_dir() else [c]
    res = [analisar(p, a.ciclo) for p in arqs]
    if a.json:
        Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf8")
    print(f"| Arquivo | Págs | Anos citados | Ciclo {a.ciclo}? | Anterior? | Autenticidade | Alertas |")
    print("|---|---|---|---|---|---|---|")
    for r in res:
        anos = ", ".join(f"{k}({v})" for k, v in r["anos_citados"].items()) or "-"
        print(f"| {r['arquivo']} | {r['paginas'] or '-'} | {anos} | {'sim' if r['cobre_ciclo'] else 'NÃO'} | "
              f"{'sim' if r['cobre_ano_anterior'] else 'NÃO'} | {', '.join(r['marcas_autenticidade']) or '-'} | "
              f"{' / '.join(r['alertas']) or 'ok'} |")


if __name__ == "__main__":
    main()
