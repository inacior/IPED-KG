# Pipeline, configuração e persistência

A ordem executável do perfil padrão está em [TaskInstaller.xml](IPED/iped-app/resources/config/conf/TaskInstaller.xml). Os [registros extraídos](catalogo/gerado/registros.md) preservam a ordem e distinguem o perfil padrão do triage.

## Fluxo principal

1. Readers criam fontes e itens; ItemProducer seleciona o leitor.
2. Manager/Worker orquestram filas e a cadeia de tarefas.
3. HashTask, SignatureTask, SetTypeTask e SetCategoryTask atribuem propriedades básicas e classificação.
4. Transcrição e vídeo precedem ParsingTask na configuração padrão.
5. ParsingTask/StandardParser despacham parsing e tratam subitens.
6. QR, regex, idioma e NER enriquecem o item antes da indexação.
7. Exportação, previews, JumpList, análise de imagens e scripts produzem resultados auxiliares.
8. Carving e fragmentação precedem IndexTask; entropia também vem antes da indexação.
9. IndexTask/IndexItem constroem documentos Lucene; outras integrações dependem de configuração.
10. GraphTask e exportadores/relatórios operam ao final da cadeia padrão.

Fontes de execução: [Manager](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/core/Manager.java#L125), [Worker](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/core/Worker.java#L50), [ParsingTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L139) e [configuração](IPED/iped-app/resources/config/conf/TaskInstaller.xml). A cadeia não significa uma passagem linear única de todos os itens: parsers/readers/tarefas podem produzir filhos e reprocessamento.

## Contratos distintos

[SignatureTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SignatureTask.java#L32) define MIME; [SetTypeTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SetTypeTask.java#L21) define extensão detectada. ParsingTask interpreta metadados de controle e emite/agenda itens. [IndexItem](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L107) combina atributos básicos, Metadata e extras em uma projeção persistida, com conversões e possíveis perdas.

Getters de um modelo de parser não são automaticamente indexados. Algumas relações existem como consultas para outros itens; outras aparecem apenas em apresentação; modelos UFED podem viajar em openContainer.

## Tarefas de análise

Detecção QR, regex, idioma, entidades nomeadas, transcrição, similaridade, PhotoDNA, classificação de imagem, faces e hardware wallets têm produtores/configurações diferentes. O [capítulo do núcleo](catalogo/nucleo-proveniencia-grafo.md) enumera seus campos e limitações; os [scripts](catalogo/gerado/extensoes.md) conservam os pontos de origem.

[DIETask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/die/DIETask.java#L45) é Explicit Image Detection, com pontuação de nudez; a nota anterior que a descrevia como detecção de criptografia por entropia estava incorreta. EntropyTask é uma tarefa distinta.

## Configuração e extensão

Os perfis são diretórios sob [config/profiles](IPED/iped-app/resources/config/profiles/), que podem substituir ParserConfig/TaskInstaller e outras configurações. Não há um contrato geral de arquivos forensic.xml/triage.xml como afirmava a antiga nota.

`@Field` é usado no mecanismo de configuração Tika de parsers; não descreve universalmente a configuração de todas as tarefas do engine. Parsers externos, Python/JavaScript, plugins e disponibilidade de bibliotecas podem alterar comportamento.

## Persistência e rastreabilidade

O índice conserva uma projeção pesquisável; relatório, preview, banco Sleuth Kit e grafo operacional conservam outras representações. O grafo interno possui filtros e fusões heurísticas e não é uma cópia de todos os modelos de domínio.

O [catálogo de núcleo/proveniência](catalogo/nucleo-proveniencia-grafo.md) explica IDs, hashes, hierarquia, metadataTypes, valores multivalorados, campos removidos e relações Neo4j. O [inventário engine](catalogo/gerado/iped-engine.md) e o [registro completo de tarefas](catalogo/gerado/registros.md) oferecem arquivo/linha para cada componente.

Nenhum build ou processamento de caso foi executado nesta etapa; as verificações do catálogo analisam sintaxe, cobertura e referências de código.
