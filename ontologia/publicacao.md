# Distribuição e publicação do IPED-KG

A [interface pública](https://inacior.github.io/iped-kg/) oferece a navegação pelos termos da versão 1.4.1. O [repositório público](https://github.com/inacior/IPED-KG) hospeda os arquivos OWL e Turtle, o catálogo técnico do código, as consultas, os exemplos e o perfil SHACL.

- **IRI da ontologia:** https://inacior.github.io/knowledge-graph-ufsc/ontologia/iped.owl
- **IRI de versão:** https://inacior.github.io/knowledge-graph-ufsc/ontologia/versions/1.4.1/iped.owl
- **Distribuição:** [RDF/XML](iped.owl), [Turtle](iped.ttl), [SHACL](perfil-exportacao.shacl.ttl) e [citação](CITATION.cff).
- **Versão anterior:** [RDF/XML da versão 1.4.0](versions/1.4.0/iped.owl).

As IRIs da ontologia e dos termos conservam seus valores originais. Elas funcionam como identificadores nas triplas, nas consultas e nos exemplos. Para abrir o esquema, use os arquivos deste repositório ou da release pública. Os antigos endereços de download do Pages deixaram de servir RDF com a separação do front.

## Reproduzir QA e gerar o pacote

Na raiz do repositório, use Python 3.9 ou superior, Java 17, ROBOT 1.9.9 e o checkout do IPED fixado no submódulo.

    git submodule update --init
    python -m pip install -r ontologia/qa/requirements.txt
    python ontologia/validar.py --robot-jar /caminho/robot.jar
    python ontologia/qa/testar.py --robot-jar /caminho/robot.jar
    python ontologia/empacotar.py /tmp/iped-kg-distribuicao \
      --previous-owl ontologia/versions/1.4.0/iped.owl

A primeira checagem cobre as referências ao código, as consultas SPARQL, o perfil OWL 2 DL e a consistência. A segunda exercita o perfil SHACL e os exemplos semânticos. O empacotador confere a equivalência RDF/XML e Turtle e calcula os checksums.

## Atualizar a interface pública

Gere apenas a interface:

    python ontologia/empacotar.py /tmp/iped-kg-front --front-only

Copie o index.html gerado para a pasta iped-kg do repositório inacior.github.io. A raiz do Pages serve uma página vazia. Os links da interface apontam para a distribuição pública e para a revisão pública do IPED. A ontologia 1.4.1 e a documentação do seu vocabulário estão sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br).
