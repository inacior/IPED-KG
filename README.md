# IPED-KG

## IPED-KG: Uma ontologia de artefatos para perícia digital baseada no código do IPED

**Renan Inácio** · Universidade Federal de Santa Catarina (UFSC), Florianópolis, SC, Brasil

[PDF do artigo](artigo/artigo-final.pdf) · [Fonte LaTeX](artigo/artigo-final.tex)

### Resumo

O IPED-KG é um grafo de conhecimento pericial no nível de esquema, derivado do IPED, software de código aberto para processamento e análise de evidências digitais. Iniciado na Polícia Federal em 2012, o IPED reúne cerca de 14 anos de desenvolvimento. Inventariamos 1.336 arquivos Java e comparamos os modelos com as saídas dos parsers. O grafo publicado em OWL contém 203 classes, 99 propriedades de objeto e 58 propriedades de dados, com 696 vínculos a trechos de código. O vocabulário serve de base para um futuro exportador que poderá reunir artefatos de diferentes parsers em um grafo local e ligá-los aos itens de origem.

### Como referenciar

Inácio, R. (2026). *IPED-KG: Uma ontologia de artefatos para perícia digital baseada no código do IPED*. Trabalho da disciplina INE410160, Universidade Federal de Santa Catarina. [Versão do artigo](https://github.com/inacior/IPED-KG/blob/340daad58a33db9bd00c97e58905310acd6d2ceb/artigo/artigo-final.pdf).

```bibtex
@misc{inacio2026ipedkg,
  author = {In{\'a}cio, Renan},
  title = {{IPED-KG}: Uma ontologia de artefatos para per{\'i}cia digital baseada no c{\'o}digo do {IPED}},
  year = {2026},
  howpublished = {Trabalho da disciplina INE410160, Universidade Federal de Santa Catarina},
  url = {https://github.com/inacior/IPED-KG/blob/340daad58a33db9bd00c97e58905310acd6d2ceb/artigo/artigo-final.pdf}
}
```

## Artefatos de pesquisa

Ontologia de artefatos de perícia digital baseada no código do IPED. Este repositório público reúne os artefatos de pesquisa associados à versão 2.0.0. A [interface pública](https://inacior.github.io/iped-kg/) permite consultar o vocabulário e os vínculos com o código do IPED.

- [Ontologia 2.0.0](ontologia/README.md), em [RDF/XML](ontologia/iped.owl) e [Turtle](ontologia/iped.ttl), com [perfil SHACL](ontologia/perfil-exportacao.shacl.ttl), [consultas SPARQL](ontologia/consultas/) e [metadados de citação](CITATION.cff).
- [Catálogo técnico do IPED](sources/IPED-arch/catalogo/README.md), com a análise dos parsers, os inventários em JSON e CSV, o manifesto e o gerador.
- [Exemplos reproduzíveis](exemplos/README.md), com consultas, dados sintéticos para demonstrá-las e fontes das figuras do grafo.

O catálogo e a ontologia usam a mesma revisão do [código oficial do IPED](https://github.com/sepinf-inc/IPED/tree/3bf1af4743ef6e8fda76894c6be5116219af3ae5), registrada como submódulo. Para reproduzir os inventários e a conferência das referências após clonar, execute:

    git submodule update --init
    python3 sources/IPED-arch/catalogo/ferramentas/gerar_catalogo.py --check
    python3 sources/IPED-arch/catalogo/ferramentas/validar_referencias.py

As instruções de validação, empacotamento e geração do front estão em [publicacao.md](ontologia/publicacao.md).

A versão 2.0.0 da ontologia e seu catálogo de termos são distribuídos sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). O código do IPED retém sua licença de origem.
