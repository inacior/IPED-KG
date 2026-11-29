# IPED-KG

Ontologia de artefatos de perícia digital baseada no código do IPED. Este repositório público reúne os artefatos de pesquisa associados à versão 1.4.1. A [interface pública](https://inacior.github.io/iped-kg/) permite consultar o vocabulário e os vínculos com o código do IPED.

- [Ontologia 1.4.1](ontologia/README.md), em [RDF/XML](ontologia/iped.owl) e [Turtle](ontologia/iped.ttl), com [perfil SHACL](ontologia/perfil-exportacao.shacl.ttl), [consultas SPARQL](ontologia/consultas/) e [metadados de citação](CITATION.cff).
- [Catálogo técnico do IPED](sources/IPED-arch/catalogo/README.md), com a análise dos parsers, os inventários em JSON e CSV, o manifesto e o gerador.
- [Exemplos reproduzíveis](exemplos/README.md), com consultas, dados sintéticos para demonstrá-las e fontes das figuras do grafo.

O catálogo e a ontologia usam a mesma revisão do [código oficial do IPED](https://github.com/sepinf-inc/IPED/tree/3bf1af4743ef6e8fda76894c6be5116219af3ae5), registrada como submódulo. Para reproduzir os inventários e a conferência das referências após clonar, execute:

    git submodule update --init
    python3 sources/IPED-arch/catalogo/ferramentas/gerar_catalogo.py --check
    python3 sources/IPED-arch/catalogo/ferramentas/validar_referencias.py

As instruções de validação, empacotamento e geração do front estão em [publicacao.md](ontologia/publicacao.md).

A versão 1.4.1 da ontologia e seu catálogo de termos são distribuídos sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). O código do IPED retém sua licença de origem.
