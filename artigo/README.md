# Artigo IPED-KG

[PDF final](artigo-final.pdf) · [Fonte LaTeX](artigo-final.tex) · [Bibliografia BibTeX](referencias-finais.bib)

Para recompilar com TeX Live, execute nesta pasta:

```sh
latexmk -pdf artigo-final.tex
```

No Overleaf, envie o conteúdo desta pasta preservando a estrutura de `exemplos/` e selecione `artigo-final.tex` como documento principal.

A pasta `exemplos/` contém as figuras usadas no artigo, os SVGs dos subgrafos, as consultas SPARQL e o cenário sintético usado nas demonstrações. Para regenerar os PDFs vetoriais a partir dos SVGs, use `rsvg-convert`:

```sh
for nome in comunicacao contatos formatos geodados torrent; do
    rsvg-convert -f pdf1.5 -o "exemplos/$nome.pdf" "exemplos/$nome.svg"
done
```
