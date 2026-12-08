#!/usr/bin/env python3
"""Gera os lotes de edicao usados para montar os documentos no Google Docs.

Uso:
    python3 montar_documento.py dossie-entrega-1.md corpo
    python3 montar_documento.py dossie-entrega-1.md titulos <inicio> <fim>
    python3 montar_documento.py dossie-entrega-1.md bullets

Por que existe: o conector do Google Docs insere texto puro, sem interpretar
markdown. Para que os titulos virem estilos de verdade (TITLE, HEADING_1,
HEADING_2) e as listas virem marcadores, e preciso enviar os indices exatos de
cada paragrafo. Este script calcula esses indices a partir do markdown, que
segue sendo a fonte versionada do documento.

Marcador de tabela: a linha "@@TBX" indica onde uma tabela deve entrar. O
processo e:

1. inserir o corpo com os marcadores (comando "corpo");
2. aplicar os titulos em lotes de 11 requests (comando "titulos");
3. aplicar os marcadores de lista (comando "bullets");
4. localizar cada "@@TBX" no documento (ferramenta find_text);
5. criar as tabelas da ultima para a primeira, usando o indice do marcador
   (assim as posicoes anteriores nao mudam);
6. apagar os marcadores com replace_text.

O passo 5 e 6 sao feitos com as ferramentas do conector, porque dependem do
estado real do documento, nao do markdown.
"""
import json
import sys

MARKER = "@@TBX"


def parse(md_path):
    with open(md_path, encoding="utf-8") as fh:
        raw = [line.rstrip("\n") for line in fh]

    blocks, i = [], 0
    while i < len(raw):
        line = raw[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(raw) and raw[i].startswith("|"):
                rows.append([c.strip() for c in raw[i].strip().strip("|").split("|")])
                i += 1
            blocks.append(("TABLE", rows))
            continue
        if line.startswith("## "):
            blocks.append(("HEADING_2", line[3:].strip()))
        elif line.startswith("# "):
            blocks.append(("HEADING_1", line[2:].strip()))
        elif line.startswith("- "):
            blocks.append(("BULLET", line[2:].strip()))
        else:
            blocks.append(("TEXT", line.strip()))
        i += 1
    if blocks and blocks[0][0] == "HEADING_1":
        blocks[0] = ("TITLE", blocks[0][1])
    return blocks


def build(md_path):
    blocks = parse(md_path)
    parts, pos = [], 1
    paragraphs, tables, table_no = [], [], 0

    for kind, payload in blocks:
        if kind == "TABLE":
            table_no += 1
            start = pos
            parts.append(MARKER + "\n")
            pos += len(MARKER) + 1
            tables.append({"index": start, "rows": len(payload),
                           "columns": len(payload[0]), "n": table_no})
            continue
        start = pos
        parts.append(payload + "\n")
        pos += len(payload) + 1
        paragraphs.append((kind, start, pos))

    text = "".join(parts)

    headings = [{"updateParagraphStyle": {
        "range": {"startIndex": s, "endIndex": e},
        "paragraphStyle": {"namedStyleType": k},
        "fields": "namedStyleType",
    }} for k, s, e in paragraphs if k in ("TITLE", "HEADING_1", "HEADING_2")]

    runs, run = [], []
    for kind, start, end in paragraphs + [("END", 0, 0)]:
        if kind == "BULLET":
            run.append((start, end))
            continue
        if run:
            runs.append((run[0][0], run[-1][1]))
            run = []

    bullets = [{"createParagraphBullets": {
        "range": {"startIndex": s, "endIndex": e},
        "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE",
    }} for s, e in runs]

    return text, headings, bullets, tables, pos


def main():
    md_path, comando = sys.argv[1], sys.argv[2]
    text, headings, bullets, tables, end = build(md_path)

    if comando == "corpo":
        sys.stdout.write(text)
        sys.stderr.write(f"\ncorpo: {len(text)} caracteres | fim do documento: {end} "
                         f"| titulos: {len(headings)} | listas: {len(bullets)} "
                         f"| tabelas: {len(tables)}\n")
        for t in tables:
            sys.stderr.write(f"  tabela {t['n']}: {t['rows']}x{t['columns']} "
                             f"no indice {t['index']}\n")
        return

    if comando == "titulos":
        inicio = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        fim = int(sys.argv[4]) if len(sys.argv) > 4 else len(headings)
        print(json.dumps({"requests": headings[inicio:fim]},
                         ensure_ascii=False, separators=(",", ":")))
        return

    if comando == "bullets":
        print(json.dumps({"requests": bullets}, ensure_ascii=False, separators=(",", ":")))
        return

    raise SystemExit(f"comando desconhecido: {comando}")


if __name__ == "__main__":
    main()
