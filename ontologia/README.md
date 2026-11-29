# Ontologia de artefatos do IPED

[Catálogo público](https://inacior.github.io/iped-kg/) · [Arquivo OWL em RDF/XML](iped.owl) · [Revisão pelo livro da disciplina](revisao-kgbook.md) · [Revisão das relações](revisao-relacoes.md) · [Publicação](publicacao.md) · [Método da primeira versão](metodologia.md) · [Cobertura e histórico por aplicativo](cobertura-iped.md) · [Consultas SPARQL](consultas/)

A versão 2.0.0 publica sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt-br) o esquema de **Grafos de conhecimento na perícia digital** para a INE410160 (UFSC). O núcleo inclui mensagens, conversas, contas, contatos, participantes e anexos, com especializações por aplicativo. A expansão também cobre navegação, Windows, sincronização, bancos de dados, P2P, documentos, mídia, geodados, segurança, detecções e registros financeiros.

A distribuição tem 203 classes, 99 propriedades de objeto, 58 propriedades de dados e seis anotações próprias. Os 360 termos de domínio têm rótulos em português e inglês, definição e 696 pares termo–referência no total, fixadas no código do IPED. As classes específicas distinguem a origem do artefato e a modalidade de suporte. O único arquivo necessário para abrir a ontologia é `iped.owl`. Ela contém zero instâncias e não importa outras ontologias.

## Abrir e consultar

- **Protégé:** abra `iped.owl` como ontologia OWL. Use as abas de classes e propriedades para navegar pelos axiomas.
- **WebVOWL:** baixe o arquivo e use a opção de carregar uma ontologia local no [WebVOWL](https://service.tib.eu/webvowl/). A verificação desta entrega foi feita por linha de comando.
- **ROBOT:** use Java 17, Python 3.9 ou superior e o [ROBOT 1.9.9](https://github.com/ontodev/robot/releases/tag/v1.9.9). Para verificar as linhas no código, mantenha disponível o snapshot do IPED indicado no [catálogo](../sources/IPED-arch/catalogo/README.md#reproduzir-e-conferir).

Na raiz deste repositório:

```sh
python3 ontologia/validar.py --robot-jar /caminho/robot.jar
java -jar /caminho/robot.jar query --input ontologia/iped.owl \
  --query ontologia/consultas/campos-mensagem.rq /tmp/campos-mensagem.csv
```

A verificação abre o RDF/XML, testa o perfil OWL 2 DL, executa o HermiT e roda consultas SPARQL sobre o esquema. A versão 1.4.0 cobre contas dos 11 aplicativos de mensagens catalogados. Veja [como cada rota sustenta os vínculos](cobertura-iped.md#correlação-com-contas-na-versão-140). O [perfil SHACL de exportação](perfil-exportacao.shacl.ttl) inclui verificações sobre contas de aplicativos e tentativas de resolução de anexos. O [procedimento de publicação](publicacao.md) descreve os testes complementares e a distribuição. Os arquivos intermediários da verificação são temporários. A consulta [relacoes.rq](consultas/relacoes.rq) lista as propriedades de objeto e seus axiomas. A consulta [contas-aplicativos.rq](consultas/contas-aplicativos.rq) distingue papéis e contextos de conta em um grafo de casos que use este vocabulário.

## Identificadores

A IRI escolhida é `https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/iped.owl`, com termos no espaço de nomes que termina em `#`. Os identificadores RDF foram preservados para manter a compatibilidade das consultas e dos dados. A [interface pública](https://inacior.github.io/iped-kg/) apresenta a documentação dos termos. Os arquivos [RDF/XML](https://raw.githubusercontent.com/inacior/IPED-KG/kg-v2.0.0/ontologia/iped.owl) e [Turtle](https://raw.githubusercontent.com/inacior/IPED-KG/kg-v2.0.0/ontologia/iped.ttl) são distribuídos pela versão pública do IPED-KG.

A versão 2.0.0 muda os identificadores dos termos. Os nomes locais e os axiomas de domínio foram preservados. Veja [como migrar consultas e dados](publicacao.md#migração-para-200).
