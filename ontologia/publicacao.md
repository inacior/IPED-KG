# Distribuição e publicação do IPED-KG

A [interface pública](https://inacior.github.io/iped-kg/) permite navegar pelo esquema. O [repositório público IPED-KG](https://github.com/inacior/IPED-KG) hospeda os arquivos de pesquisa e as versões fixadas.

- **IRI da ontologia:** https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/iped.owl
- **IRI da versão 2.0.0:** https://raw.githubusercontent.com/inacior/IPED-KG/kg-v2.0.0/ontologia/iped.owl
- **Distribuição:** [release 2.0.0](https://github.com/inacior/IPED-KG/releases/tag/kg-v2.0.0), com RDF/XML, Turtle, SHACL, metadados de citação e checksums.
- **Versão anterior:** [release 1.4.1](https://github.com/inacior/IPED-KG/releases/tag/kg-v1.4.1), com o esquema e as consultas tal como publicados na época.

A ontologia e a documentação do vocabulário estão sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br). A versão 2.0.0 usa os mesmos axiomas de domínio e a mesma revisão do IPED que a 1.4.1.

## Migração para 2.0.0

Use o novo prefixo nas consultas SPARQL:

    PREFIX iped: <https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/iped.owl#>

Os nomes locais, como Message e sentBy, continuam os mesmos. Nos grafos já populados, substitua o espaço de nomes anterior em todas as posições em que ele identifica um recurso ou uma propriedade RDF. Em Turtle, atualizar a declaração do prefixo pode ser suficiente se todos os termos o usarem. Em RDF/XML ou em um triplestore, confira também as IRIs absolutas, tipos de dados, imports OWL e perfis SHACL. Preserve as IRIs de terceiros e as anotações históricas. Consultas e dados da 1.4.1 continuam disponíveis na tag anterior, com o espaço de nomes correspondente.

## Reproduzir e publicar

Na raiz do repositório, use Python 3.9 ou superior, Java 17, ROBOT 1.9.9 e o snapshot do IPED indicado no submódulo.

    git submodule update --init
    python -m pip install -r ontologia/qa/requirements.txt
    python ontologia/validar.py --robot-jar /caminho/robot.jar
    python ontologia/qa/testar.py --robot-jar /caminho/robot.jar
    python ontologia/empacotar.py /tmp/iped-kg-distribuicao
    python ontologia/empacotar.py /tmp/iped-kg-front --front-only

O empacotador confere a equivalência RDF/XML e Turtle e calcula os checksums. A tag da distribuição precisa conter o OWL idêntico ao servido pela IRI de versão. Para atualizar o site, copie apenas o index.html gerado no modo front para a pasta iped-kg do repositório inacior.github.io.
