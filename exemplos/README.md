# Exemplos de consulta e visualizações

O [cenário sintético](cenario-sintetico.ttl) usa o vocabulário do IPED-KG 1.4.1. As duas consultas obtêm [remetentes de mensagens](mensagens.rq) e [proveniência de linhas de banco](banco.rq). Para executá-las com RDFLib, rode na raiz do repositório:

    python - <<'PY'
    from pathlib import Path
    from rdflib import Graph

    grafo = Graph().parse("ontologia/iped.owl").parse("exemplos/cenario-sintetico.ttl")
    for arquivo in sorted(Path("exemplos").glob("*.rq")):
        print(arquivo.stem, *grafo.query(arquivo.read_text()), sep="\n")
    PY

As figuras dos recortes de [comunicações](comunicacao.pdf), [geodados](geodados.pdf) e [torrents](torrent.pdf) têm fontes SVG na mesma pasta. Para regenerar os PDFs vetoriais, use librsvg:

    for nome in comunicacao geodados torrent; do
        rsvg-convert -f pdf -o "exemplos/$nome.pdf" "exemplos/$nome.svg"
    done
