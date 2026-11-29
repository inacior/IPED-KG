# Visão geral do IPED e percurso dos dados

O snapshot de referência é `3bf1af4743ef6e8fda76894c6be5116219af3ae5`, versão `4.4.0-SNAPSHOT`. A análise detalhada está no [catálogo técnico](catalogo/README.md). Este overview conecta os módulos e o percurso dos dados; os apêndices fornecem rastreio por símbolo.

## 1. Organização do repositório

Os nove módulos do [pom raiz](IPED/pom.xml) somam 1.217 arquivos Java de produção. Esses números são contagens de arquivos, não de classes ou conceitos do grafo.

| Módulo | Fontes Java | Responsabilidade e inventário |
|---|---:|---|
| iped-api | 32 | Contratos, propriedades, fonte, busca e streams: [símbolos](catalogo/gerado/iped-api.md) |
| iped-utils | 33 | Utilidades compartilhadas: [símbolos](catalogo/gerado/iped-utils.md) |
| iped-parsers | 440 | Parsers, modelos, handlers, decoders e DBF: [famílias](catalogo/gerado/README.md) |
| iped-engine | 313 | Readers, filas, tarefas, índice, busca, web API e grafo: [símbolos](catalogo/gerado/iped-engine.md) |
| iped-viewers | 60 | API e implementações de visualização: [símbolos](catalogo/gerado/iped-viewers.md) |
| iped-carvers | 35 | Contratos e implementação de carving: [símbolos](catalogo/gerado/iped-carvers.md) |
| iped-geo | 31 | Geodados, geometria, mapas e parsing geográfico: [símbolos](catalogo/gerado/iped-geo.md) |
| iped-bfac | 23 | Integração BFAC: [símbolos](catalogo/gerado/iped-bfac.md) |
| iped-app | 250 | Aplicação, interface, configuração e distribuição: [símbolos](catalogo/gerado/iped-app.md) |

Parser, carver e viewer possuem submódulos. As contagens incluem classes de pacotes de apoio dentro de cada módulo. O [manifesto](catalogo/dados/manifesto.json) e o [inventário de fontes](catalogo/dados/fontes.json) permitem reproduzir os totais.

## 2. Fontes e criação do item

[ItemProducer](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/ItemProducer.java#L47) seleciona readers como SleuthkitReader, FolderTreeReader, AD1DataSourceReader, UfedXmlReader e IPEDReader. O reader interpreta a fonte e cria os itens iniciais; isso ocorre antes do parser de arquivo/registro.

[DataSource](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/DataSource.java#L15) conserva identidade/localização da fonte. [Item](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L72) implementa IItem e circula pelo processamento. Pode representar arquivo, diretório, fragmento recuperado, entrada incorporada ou registro/relatório derivado.

O caso e a fonte não são o mesmo objeto. CaseData mantém estado de execução; IPEDSource abre os resultados persistidos. IDs locais, UUID da fonte, ID na origem e track IDs têm funções diferentes. Ver [identidade/proveniência](catalogo/nucleo-proveniencia-grafo.md).

## 3. Contrato comum

[IItemReader](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L21) expõe leitura de identidade, hierarquia, conteúdo, datas, estado forense, categoria, Metadata e extras. IItem acrescenta operações de escrita/controle; Item mantém estado adicional.

Há três espaços de informação: atributos básicos do item, Metadata Tika e extraAttributes. BasicProps/ExtraProperties/MediaTypes são vocabulários, não um único mapa. Parsing e indexação consomem/transformam alguns valores de controle.

Os [campos do núcleo](catalogo/gerado/iped-api.md) e os [pontos de escrita por chave](catalogo/gerado/propriedades.md) preservam nomes e tipos originais. Categoria da interface, MIME e classe de domínio são classificações diferentes.

## 4. Orquestração e enriquecimento

[Manager](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/core/Manager.java#L125) e [Worker](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/core/Worker.java#L50) coordenam filas e cadeias de tarefas. O perfil padrão instala a ordem de [TaskInstaller.xml](IPED/iped-app/resources/config/conf/TaskInstaller.xml); perfis e extensões podem substituí-la.

```text
reader -> item -> hash/assinatura/tipo/categoria
  -> transcrição/vídeo -> parsing/expansão
  -> QR/regex/idioma/NER
  -> exportação/preview/JumpList/imagens/scripts
  -> carving/fragmentação/entropia
  -> índice -> GraphTask -> exportadores/relatórios
```

Esse fluxo é um resumo da configuração padrão, não garantia de que toda tarefa esteja habilitada nem de passagem única de cada item. Novos filhos e reprocessamento alteram a execução.

O [registro extraído](catalogo/gerado/registros.md) mostra classes/scripts e parâmetros por perfil. O [pipeline revisado](processing-pipeline.md) e o [núcleo](catalogo/nucleo-proveniencia-grafo.md) detalham a semântica.

## 5. Detecção, parser e modelos intermediários

SignatureTask atribui MIME; SetTypeTask define a extensão detectada. [ParsingTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L139) monta o ParseContext e fornece o callback de documentos incorporados. [StandardParser](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L67) é CompositeParser: coordena parsers configurados e fallback, não uma superclasse universal dos parsers locais.

`getSupportedTypes`, registros XML e detecção precisam ser analisados juntos. Há implementação disponível sem registro padrão, registro de biblioteca sem código local e suporte dependente de ferramentas externas. O [registro de parsers](catalogo/gerado/registros.md) e o [inventário MIME](catalogo/gerado/tipos-mime.md) mantêm essas diferenças.

Os parsers podem construir modelos Java, carregar objetos de bibliotecas, percorrer tabelas ou montar mapas dinâmicos. O modelo UFED é aberto: tipos/campos desconhecidos podem continuar em GenericModel/BaseModel. Não é possível enumerar todo futuro tipo de entrada pela lista atual de subclasses.

## 6. Projeções e persistência

Um parser pode escrever metadados no item, emitir subitens, gerar HTML/XLS, vincular outros itens por consulta e conservar um modelo intermediário no container. São superfícies distintas.

- Modelos de mensagem possuem campos que não se tornam metadados independentes.
- EVTX pode emitir grupos de registros, e bancos genéricos podem produzir tabelas/HTML/blobs.
- OFX/OFC geram planilha derivada; não emitem um item semântico por transação.
- Relatório de chat pode ser fragmentado.
- Anexo ligado por hash/caminho pode permanecer em outro ramo da evidência.

[IndexItem](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L107) transforma item, Metadata e extras em documento Lucene. O tipo de indexação e suas conversões não substituem o datatype semântico do dado original. Há campos consumidos, normalizados ou não persistidos; o índice não é cópia completa do objeto de parsing.

## 7. Domínios para o catálogo

[Comunicações](catalogo/comunicacoes.md) cobre modelos e projeções de WhatsApp, Telegram, Threema, Skype, Discord, UFED, mail e vCard. [Artefatos](catalogo/artefatos.md) cobre browsers, Windows, bancos, GDrive, P2P, containers, APK, segurança, documentos, mídia, localização, Tor e VLC.

Cripto/financeiro exige distinguir endereço/chave/seed detectados, registro de hardware wallet, documento financeiro renderizado e relação do grafo operacional. O IPED não oferece um modelo universal Wallet com endereço, dono e saldo. Detalhes e limitações de validadores estão no [capítulo de núcleo](catalogo/nucleo-proveniencia-grafo.md).

As categorias/prévias UFED de aplicativos não são prova de parser nativo para cada banco. O catálogo registra a modalidade de suporte e a origem do campo.

## 8. Grafo operacional existente

[GraphTask](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L62) escreve dados para Neo4j a partir de metadados e regras de configuração. Possui filtros, agrupamentos, normalização e fusões heurísticas de identidade. Seus rótulos não abrangem todos os tipos/campos do IPED.

Um rótulo como MONEY_TRANSFER ou uma fusão de telefones deve ser entendido segundo a regra concreta, não interpretado literalmente como fato financeiro ou identidade confirmada. O [catálogo do GraphTask](catalogo/nucleo-proveniencia-grafo.md) rastreia cada mecanismo e os descompassos de configuração.

## 9. O que este projeto deriva do estudo

O grafo a construir deverá distinguir software/vocabulário, item de evidência, registro de domínio, representação, resultado de análise e interpretação de identidade. Cada elemento terá um mapeamento até commit, classe, método, chave e linha.

O [contrato de modelagem](catalogo/contrato-modelagem.md) confronta todas as classes/propriedades da ontologia preliminar com esse modelo. O [índice de dados](data-catalog.md) encaminha para cada família. A documentação e os dados do catálogo foram gerados sem processar um caso, popular uma ontologia ou alterar o código do IPED.
