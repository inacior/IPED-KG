# Núcleo, proveniência, enriquecimentos e grafo operacional do IPED

Este capítulo descreve o contrato de dados que atravessa leitores, parsers, tarefas e índice, e os pontos em que o IPED transforma ou perde informação. A fonte é o código do IPED no commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Os links de código são permanentes para esse commit; os caminhos locais correspondentes começam em `../IPED/` a partir da pasta superior deste catálogo.

**Observado** significa comportamento ou declaração verificável no código. **Proposta KG** significa uma decisão recomendada para nosso futuro esquema; não é uma classe, propriedade ou garantia já implementada pelo IPED. Este capítulo cataloga estruturas; não cria uma ontologia nem popula um grafo.

## 1. O contrato central não é uma ontologia de domínio

**Observado.** `IItemReader` é a interface de leitura de um item; `IItem` a estende com operações de processamento; `Item` é a implementação mutável usada pelo motor. Um mesmo contrato transporta arquivos, diretórios, subitens extraídos, registros reconstruídos e relatórios derivados. A identidade, o conteúdo acessível por stream e o estado de processamento pertencem ao item. Os conceitos como mensagem, contato ou conta aparecem em modelos dos parsers e em metadados, sem que todos herdem uma classe Java universal de domínio. Fontes: [IItemReader][item-reader], [IItem][item-interface], [estado de Item][item-state].

Há quatro canais distintos que precisam continuar distintos no catálogo:

| Canal | Estrutura observada | Consequência para o KG |
|---|---|---|
| Propriedades centrais | Campos de `Item`, expostos por métodos de `IItemReader`/`IItem` | Identidade, hierarquia, arquivo, acesso ao conteúdo e estado forense |
| Metadados | `org.apache.tika.metadata.Metadata`, implementado com sincronização por `SyncMetadata` dentro de `Item`; chaves e valores múltiplos | Preservar chave literal, valores e estágio; uma constante `ExtraProperties` não determina em qual canal será gravada |
| Atributos extras | `Map<String,Object> extraAttributes`, um `ConcurrentHashMap` em `Item` | Pode transportar números, datas, coleções, vetores e objetos como `RegexHits`; pode ser indexado |
| Atributos temporários | `Map<String,Object> tempAttributes`, separado dos extras | Estado de execução, não uma fonte persistente equivalente ao índice |

Fontes dos canais: [declarações de Item][item-state], [get/set de atributos extras][item-extra], [metadados sincronizados][item-metadata], [indexação de extras e Metadata][index-extra-loop]. **Proposta KG:** registrar `storageChannel` em cada propriedade catalogada e `extractionStage` em cada regra; evitar uma propriedade genérica que junte os quatro canais.

`ExtraProperties` é um vocabulário de constantes e de algumas `Property` Tika tipadas; não é a superclasse dos metadados e não é o mapa onde os valores estão armazenados. `BasicProps` define nomes usados pelo índice e pelo processamento. `MediaTypes` define tipos MIME e operações sobre o registro MIME. Fontes: [ExtraProperties][extras-start], [BasicProps][basic], [MediaTypes][media].

## 2. Fonte de dados, caso e identidade do item

### 2.1 Fonte de dados

`IDataSource` expõe `name`, `sourceFile` e `UUID`. `DataSource(File)` gera inicialmente um UUID aleatório; o setter permite restaurar outro UUID. A classe representa uma imagem, dispositivo, pasta ou relatório de ferramenta. **`evidenceUUID` identifica essa fonte, não o caso inteiro.** Um caso pode conter várias fontes. Fontes: [IDataSource][datasource-api], [DataSource][datasource].

`IItemId` oferece ainda o par `sourceId` + `id` para identificar itens quando fontes IPED são consultadas em conjunto. `sourceId` é um identificador de fonte no contexto de consulta; não deve ser renomeado para UUID sem verificar sua implementação e escopo. Fonte: [IItemId][item-id].

### 2.2 Cinco identificadores diferentes

| Identificador | Regra observada | Escopo/limite para o KG |
|---|---|---|
| `id` | Inteiro; `Item` usa contador estático; na retomada pode recuperar o ID anterior pelo track ID | Usar com identidade do caso/processamento; não declarar identificador mundial |
| `idInDataSource` | String fornecida pelo leitor ou mecanismo de acesso à fonte | Localizador na fonte; significado depende do reader e de `inputStreamFactory` |
| `trackId` | MD5 de uma composição de localizador ou parent track ID, subitem/carved ID quando aplicáveis e caminho | Identidade técnica de processamento; não é hash de conteúdo nem inclui diretamente o UUID da fonte |
| `globalId` | MD5 da composição do track ID acrescida de `evidenceUUID` | Mais discriminante entre fontes, mas ainda depende da regra e estabilidade dos componentes; não é prova semântica de identidade |
| ID do domínio | Ex.: ID da mensagem, contato ou conta em um banco de aplicativo | Necessita namespace do aplicativo, conta, banco/extraction e tipo de registro; não confundir com os quatro anteriores |

Fontes: [contador e atribuição tardia][item-counter], [retomada e fragmentos][track-resume], [fórmula completa de track/global ID][track-generate], [indexação de id/localizador/UUID][index-identity].

A fórmula de `generateTrackID()` merece ser preservada como regra de catálogo:

1. Para item que não é carved/subitem/fragmento: inclui `idInDataSource`; para carved/subitem/fragmento: inclui `parentTrackId`.
2. Para subitem: inclui `subitemId`. Para carved: inclui `BaseCarveTask.CARVED_ID`.
3. Inclui `path` e aplica MD5 para obter `trackId`.
4. Acrescenta `evidenceUUID` à mesma composição e aplica MD5 para obter `globalId`.

O código exige os componentes esperados e lança exceção quando faltam; a fila chama o cálculo antes de aceitar o item. Fontes: [fórmula][track-generate], [entrada na fila][queue-track]. **Proposta KG:** guardar os componentes e a versão da regra junto ao identificador derivado. Reexecução com outra regra de nomeação ou outra ordem de emissão de subitens pode alterar identificadores derivados; não tratá-los como identidade independente do software.

### 2.3 Hash de conteúdo não identifica uma ocorrência

`HashTask.HASH` declara `md5`, `sha-1`, `sha-256`, `sha-512` e `edonkey`. Cada algoritmo calculado é escrito em `extraAttributes`; o **primeiro algoritmo configurado** também é copiado para o campo genérico `hash`. A configuração padrão lista `md5; sha-1; sha-256`, mas isso não torna `getHash()` um método semanticamente fixo de MD5. Não existem `getSha1()`, `getSha256()` ou `getSha512()` nas interfaces auditadas. Fontes: [algoritmos e configuração][hash-algorithms], [gravação e hash padrão][hash-write], [HashTaskConfig.txt][hash-config], [IItemReader][item-reader].

Quando o item já tem `hash`, não há algoritmos configurados ou há flag de hardlink ignorado, `HashTask` retorna sem recalcular. Para comprimento desconhecido, escreve hash vazio. Portanto hash ausente/vazio e conjunto parcial de algoritmos precisam de estado próprio. Fonte: [filtros de HashTask][hash-filter].

**Proposta KG:** modelar `ContentDigest(algorithm, value)` ligado a uma ou mais ocorrências `EvidenceItem`. Duas cópias com mesmo conteúdo continuam dois itens, com caminhos, fonte, datas e contexto próprios. Igualdade de hash não implica igualdade de pessoa, mensagem ou evento. `trackId`, `globalId`, `nodeId` do grafo e hashes de conteúdo precisam de tipos de identificador diferentes.

## 3. Catálogo do núcleo de `IItem` e `BasicProps`

As cardinalidades abaixo descrevem o contrato Java observado: `0..1` para uma referência nullable; `0..n` para coleção; `1 valor JVM` para primitivo. Elas **não são restrições OWL**. Por exemplo, `deleted=false` é o valor inicial do objeto e pode refletir falta de observação, não uma conclusão pericial de que o registro nunca foi apagado. A inicialização de booleanos está em [Item][item-state]; a API de leitura em [IItemReader][item-reader].

| Campo/chave persistida | Tipo/acesso Java e multiplicidade | Significado e ressalva | Fonte |
|---|---|---|---|
| `id` | `int getId()`, 1 valor JVM | ID do item no processamento/caso | [API][item-reader], [índice][index-identity] |
| `parentId` | `Integer`, 0..1 | Pai imediato | [API][item-reader], [índice][index-identity] |
| `parentIds` | `List<Integer>`, 0..n | Lista dos ancestrais acumulados por `setParent`, não lista de vários pais imediatos | [setParent][item-parent] |
| `subitemId` | `Integer`, 0..1 | Ordem do subitem no container; participa do track ID | [API][item-reader], [regra][track-generate] |
| `evidenceUUID` | `String` via `getDataSource().getUUID()` | UUID da fonte de dados | [fonte][datasource], [índice][index-identity] |
| `name` | `String`, 0..1 | Nome do item, inclusive nome sintético de registro/relatório | [API][item-reader] |
| `ext` | `String getExt()`, 0..1 | Extensão original; pode ser vazia para subitem com título | [API][item-reader], [subitem][embedded-fields] |
| `type` | `String getType()`, 0..1 | Extensão do tipo detectado; distinto do MIME e da extensão original | [API][item-reader] |
| `contentType` | `MediaType getMediaType()`, 0..1; serializado como String | Tipo detectado ou ajustado pelo parser; não assumir que sempre é formato físico | [API][item-reader], [ajuste após parse][parse-handle] |
| `path` | `String`, 0..1 | Caminho na fonte e/ou caminho reconstruído com separadores de container | [API][item-reader], [construção][embedded-parent] |
| `size` | `Long getLength()`, 0..1 | Bytes quando conhecidos; derivado pode ter tamanho desconhecido | [API][item-reader], [índice][index-core] |
| `hash` | `String`, 0..1 | Digest padrão; algoritmo depende da configuração ou do produtor do item | [HashTask][hash-write], [hash de subitem][embedded-fields] |
| `created` | `Date getCreationDate()`, 0..1 | Data do item; pode vir de metadados do subitem | [API][item-reader], [conversão][embedded-fields] |
| `accessed` | `Date getAccessDate()`, 0..1 | Acesso ao item | [API][item-reader] |
| `modified` | `Date getModDate()`, 0..1 | Modificação do item | [API][item-reader] |
| `changed` | `Date getChangeDate()`, 0..1 | Mudança de metadados do arquivo quando fornecida pelo leitor | [API][item-reader] |
| `category` | `HashSet<String>`, 0..n | Classificação de interface/processamento; não hierarquia Java nem classe ontológica automaticamente | [API][item-reader], [índice][index-core] |
| labels/marcadores | `List<String> getLabels()`, 0..n | Marcadores separados das categorias | [IItem][item-interface] |
| `deleted` | `boolean`, 1 valor JVM | Estado do item; subitem herda `deleted` do pai, podendo ser marcado pelo parser | [API][item-reader], [herança][embedded-fields] |
| `carved` | `boolean`, 1 valor JVM | Origem em carving | [API][item-reader] |
| `offset` | `long getFileOffset()`; sentinela `-1` | Offset do carving no pai; não offset genérico de mensagem ou de RegexHits | [IItem][item-interface], [índice][index-extra-loop] |
| `subitem` | `boolean isSubItem()` | Item extraído/gerado dentro de container | [API][item-reader], [conversão][embedded-fields] |
| `isDir`, `isRoot`, `hasChildren` | `boolean` | Estrutura da árvore; `hasChildren` também pode resultar de attachment count | [API][item-reader], [subitem][embedded-fields] |
| `timeout` | `boolean isTimedOut()` | Timeout no parsing, não ausência de conteúdo ou de entidade | [API][item-reader], [índice][index-core] |
| `content` | `Reader getTextReader()` | Texto extraído/indexável; não é um literal armazenado por `getExtractedText()` | [IItem][item-interface], [TextCache][parse-text] |
| `thumbnail` | `byte[] getThumb()`, 0..1 | Bytes de thumbnail, distintos do original | [API][item-reader], [índice][index-core] |
| `treeNode` | Constante sem getter homônimo no contrato de leitura | Campo de árvore usado por componentes; existência da constante não cria classe de domínio | [BasicProps][basic] |
| `metaAddress`, `MFTSequence`, `fileSystemId` | Nomes constantes; preenchimento depende do leitor | Identificação de estrutura do sistema de arquivos; não aplicar a todos os formatos | [BasicProps][basic] |
| `timeStamp`, `timeEvent` | Campos agregados do índice | Datas e tipos de evento sintetizados na indexação; não substituem a relação entre cada data e seu campo de origem | [BasicProps][basic], [agregação temporal][index-time] |
| `trackId`, `parentTrackId`, `containerTrackId` | Strings em extras | Linhagem técnica; pai lógico pode diferir do container que emitiu o subitem | [BasicProps][basic], [ParsingTask][embedded-parent] |

Campos de acesso ao conteúdo que precisam aparecer no catálogo técnico, mesmo quando não virarem propriedades do domínio: `idInDataSource`, `inputStreamFactory`, `dataSourcePath`, `dataSourceDecoder`, stream original, arquivo temporário, `viewFile`, `hasPreview`, `previewBaseFolder`, `previewExt`, stream de preview e thumbnail. A indexação guarda localizador/URI/decoder quando permitidos, para reconstruir o acesso. Fontes: [API de acesso][item-reader], [IndexItem][index-identity], [constantes de preview/localizador][index-config].

Estados de controle separados de fatos do domínio: `parsed`, `queueEnd`, `toIgnore`, `addToCase`, `isToExtract`, `sumVolume`, cache de texto, recursos temporários e o container aberto pelo Tika. Não transformar os recursos JVM em entidades como pessoas/dispositivos. `queueEnd` é inclusive um item sentinela criado pelo produtor. Fontes: [IItem][item-interface], [Item][item-state], [sentinela][reader-dispatch].

## 4. Vocabulário transversal de metadados e atributos

Esta seção cobre as constantes declaradas por `ExtraProperties` neste snapshot. Os campos específicos de cada parser e as chaves dinâmicas continuam nos respectivos capítulos de domínio. `String` na declaração de uma constante define o **nome da chave**; não prova que seu valor de runtime será um único String.

| Grupo | Chaves literais / declaração tipada | Uso verificável e distinção de modelagem | Fonte |
|---|---|---|---|
| Identidade/produtor | `globalId`, `X-Reader`, nome da chave `TikaCoreProperties.TIKA_PARSED_BY` | Produtor/leitor e identidade; parser usado é metadado, não um evento de execução completo | [constantes][extras-start] |
| Datas auxiliares | `IpedLastAccessedDate` (`Property` date), `visitDate` (date), `downloadDate` (date) | Distinguir acesso ao arquivo, visita e download | [declarações][extras-start] |
| Download | `totalBytes`, `receivedBytes`, `url`, `localPath`, `downloadedData` | Estado/URL/caminho; não confundir contagem esperada e recebida | [download][extras-start], [URLs][extras-link], [flags][extras-result] |
| Controle embedded | `IpedEmbeddeFolder`, `IpedDeletedEmbeddedItem`, `itemVirtualIdentifier`, `parentVirtualIdentifier` | Protocolo interno de emissão/parent; grafia de `IpedEmbeddeFolder` é a do código | [constantes][extras-start], [virtual][extras-link] |
| Conversa | `Conversation:id`, `Conversation:Account`, `Conversation:Name`, `Conversation:Type`, `Conversation:isOwnerAdmin` (boolean), `Conversation:Admins`, `Conversation:Participants`, `Conversation:messagesCount` (integer) | Conversa e visão/contagem extraída; não presumir todos os participantes conhecidos | [conversa][extras-communication] |
| Subcampos de participante | Sufixos `:id`, `:name`, `:phoneNumber`, `:username` | Componentes de identificadores/participantes; dependem da chave produtora | [sufixos][extras-communication] |
| Comunicação | `Communication:Direction`, `Communication:From`, `Communication:To`, `Communication:Date` (date), `Communication:Participants`, `GroupID`, `isGroupMessage` | `MESSAGE_DATE` é alias da mesma `Property` de `Communication:Date`; não cria `Message-Date` separado | [comunicação][extras-communication] |
| Mensagem/anexo | `Message-Subject`, `Message-Body`, chave de Tika `Message.MESSAGE_PREFIX + "IsEmailAttachment"`, `Message.MESSAGE_PREFIX + "AttachmentCount"` (integer) | Papel de anexo não determina por si só identidade/hierarquia da mídia; prefixo depende da constante de Tika importada | [mensagem][extras-communication] |
| Vínculos P2P/mídia | `sharedHashes`, `sharedItems`, `linkedItems`, `p2pHistoryEntries`, prefixo `p2p:` | Conteúdo compartilhado, consulta para itens relacionados e contagem são conceitos separados | [P2P e links][extras-link] |
| Correspondência hash | `childPornHashHits`, `hashDb:status`, `hashDb:set` | Resultados de matching/base externa; não uma inferência de autoria | [hash hit][extras-communication], [HashDB][extras-result] |
| Prefixos de conteúdo | `meta:`, `common:`, `audio:`, `image:`, `video:`, `pdf:`, `html:`, `office:`, `ufed:` | Namespaces de normalização usados pelo IPED; não inventar `basic:*` ou `extra:*` | [prefixos][extras-link], [normalização][metadata-normalize] |
| Referências UFED | `ufed:id`, `ufed:file_id`, `ufed:coordinate_id`, `ufed:jumpTargets`, `ufed:sourceModels` | Guardar namespace da extração e papel de navegação/origem; não tratar cada referência como item físico | [UFED][extras-link] |
| Localização | `common:geo:locations` | String(s) de coordenadas; a indexação tem interpretação própria de latitude/longitude | [constante][extras-link], [índice geo][index-values] |
| Usuário/contato | `phoneNumber`, `userName`, `userAccount`, `contactOfAccount`, `accountType`, `emailAddress`, `userAddress`, `userOrganization`, `userNotes`, `userUrls`, `userBirthday` (date) | Identificadores e descrição de registro de conta/contato; não garantia de identidade civil | [usuário][extras-user] |
| Apresentação/recuperação | `thumbnailBase64`, `parentViewPosition`, `CarvedBy`, `CarvedOffset` (integer) | `parentViewPosition` é posição em visualização, distinta do offset de bytes e da ordem do subitem | [apresentação][extras-user] |
| Transcrição | `audio:transcription`, `audio:transcriptConfidence` | Resultado/score da tarefa; preservar implementação e configuração | [resultado][extras-result], [tarefa][transcript] |
| Timeline | `timeEventOrds`, `timeEventGroups` | Estruturas de ordenação/agregação do índice | [resultado][extras-result], [geração][index-time] |
| Derivação | `isDecodedData`, `downloadedData`, `extractedFile`, `modToInternalTimeDiff` | Indicadores de origem/extração/tempo; não um único enum mutuamente exclusivo | [flags][extras-result] |
| Faces | `face_count`, `face_locations`, `face_encodings`, `faceAge:labels` | Contagem, região, embedding e rótulo de estimativa; não nome da pessoa | [resultado][extras-result], [script][faces] |
| Animação | `image:AnimationFrames` | Número de frames, apenas quando maior que um segundo o comentário do código | [resultado][extras-result] |
| Composição de propriedades | `COMMUNICATION_BASIC_PROPS` | Lista utilitária: assunto, corpo, Cc/Bcc, recipient address, flag/count de anexo; não nova classe semântica | [lista][extras-result] |

**Observado.** `MetadataUtil.normalizeMetadata()` remove valores vazios/duplicados, normaliza nomes e GPS, aplica prefixos, renomeia propriedades e reduz alguns campos a um valor. Também protege colisões com `BasicProps` movendo chaves de metadados para `meta:<nome>`. Isso significa que chave escrita pelo parser e chave efetivamente indexada podem divergir. Fontes: [normalização][metadata-normalize], [regras de rename][metadata-rename], [colisões/prefixos][metadata-prefix].

**Proposta KG:** cada entrada de dicionário deve guardar `producerKey`, `normalizedKey`, `storageChannel`, `producerType`, `indexType` e regra de transformação. A chave sozinha não define o domínio: `name` de um arquivo, `userName` de um contato e `Conversation:Name` pertencem a papéis diferentes.

## 5. Leitura, parsing, emissão de subitens e representação

### 5.1 Reader e parser têm responsabilidades diferentes

`DataSourceReader` lê uma fonte de dados e acrescenta/conta itens. O `ItemProducer` registra, nesta ordem, `SleuthkitReader`, `IPEDReader`, `UfedXmlReader`, `AD1DataSourceReader` e `FolderTreeReader`, escolhendo o primeiro `isSupported(source)`. O reader pode produzir diretamente registros com semântica, particularmente UFED; não pressupor que todo objeto do domínio nasceu em `iped-parsers`. Fontes: [contrato DataSourceReader][reader-api], [registro/dispatch][reader-dispatch].

`ParsingTask` acrescenta ao `ParseContext` o item corrente, fonte de streams, dados do caso, `ItemInfo`, busca de itens e um `EmbeddedDocumentExtractor`. Ele preenche tamanho/nome/tipo no Metadata, escolhe o parser pelo `StandardParser` e lê seu resultado textual para um `TextCache`. Fontes: [contexto e metadados de entrada][parse-context], [execução/cache][parse-text].

`StandardParser` estende **`CompositeParser`**, desembrulha `CompositeParser`/`ParserDecorator` ao identificar o parser folha e usa o registro MIME e seus supertypes para selecionar um parser. `RawStringParser` estende `AbstractParser`; não é subclasse de `StandardParser`. Fontes: [StandardParser][standard], [RawStringParser][raw].

A árvore de MIME também não é herança Java nem taxonomia ontológica pronta: `MediaTypes.getParentType()` pode acrescentar dinamicamente `x-metadata-entry` como supertype de MIME UFED que de outro modo teria `application/octet-stream`. `MediaTypes.isInstanceOf()` percorre esse registro, não classes do Java. Fonte: [registro MIME e UFED][media]. **Proposta KG:** catalogar separadamente `javaSuperclass`, `mimeSupertype` e `proposedSemanticSuperclass`.

A seleção de MIME, o parser e o resultado precisam ser rastreados separadamente: `StandardParser` pode aproveitar `Indexer-Content-Type`, detectar novamente quando ele falta, produzir fallback de strings brutas e marcar `parserException`/`encryptedDocument`. Ao final normaliza Metadata e, por padrão, acrescenta os metadados ao texto extraído. Logo, texto indexado não equivale sempre ao corpo literal do documento. Fontes: [detecção][standard-detect], [erro/fallback/normalização/texto][standard-result].

### 5.2 Subitem: pai lógico e container de emissão

`parseEmbedded()` procura `parentVirtualIdentifier` no mapa `idToItemMap`; na ausência usa `EmbeddedParent` do contexto; depois o item corrente como fallback. Constrói caminho usando `/` para pai virtual distinto e `>>` para o container corrente. Define `subitemId`, `parentTrackId` e **`containerTrackId` do item que está sendo parseado**. Fontes: [seleção do pai e criação][embedded-parent].

O objeto `Metadata` do subitem é convertido para `SyncMetadata`. `ParsingTask` promove determinadas chaves para campos centrais/atributos e remove suas formas auxiliares: MIME, `hasChildren`, hash, embedded-folder, criação/modificação/acesso, estado deleted e `isDecodedData`. O subitem herda a fonte, os ancestrais e o estado deleted do pai; é marcado `subitem=true` e `sumVolume=false`; seu conteúdo passa pelo `ExportFileTask`; entra novamente na fila. O `itemVirtualIdentifier` é usado no mapa de pais depois da entrada na fila e também é removido do Metadata. Fontes: [conversão/promoção][embedded-fields], [fila e mapa virtual][embedded-queue], [setParent][item-parent].

Consequências para o catálogo e para o esquema:

- `parentId` representa pai imediato, `parentIds` os ancestrais, `containerTrackId` a origem da emissão. São três relações técnicas diferentes.
- `itemVirtualIdentifier`/`parentVirtualIdentifier` são parte de um protocolo transitório do parser, não os identificadores finais de todos os itens virtuais no índice.
- `isSubItem`, `isDecodedData`, carved, diretório, relatório HTML e arquivo exportado não formam uma partição automática. Um registro reconstruído pode ter conteúdo HTML físico exportado no caso.
- `linkedItems` para mídia não faz o arquivo original virar automaticamente filho na árvore de mensagens. Hierarquia e referência transversal precisam de relações diferentes.
- A configuração de expansão pode impedir materialização do subitem; a existência de chamada `parseEmbedded` no código precisa ser catalogada separadamente da garantia de que a execução produzirá um item indexado.

Fontes das quatro primeiras consequências: [ParsingTask][embedded-fields], [referência hash Telegram][telegram-link], [referência por consulta WhatsApp][whatsapp-link]. Fonte da expansão condicional: [ParseContext][parse-context], [retorno antes de materialização][embedded-parent].

**Proposta KG:** distinguir `hasImmediateParent`, `hasAncestor`, `emittedFromContainer`, `derivedFrom`, `referencesItem` e `hasPresentation`. As últimas duas são propostas semânticas; a regra que as instancia dependerá do parser específico. Um enum único `physical|embedded|carved|virtual|report` perde sobreposições e deve ser substituído por facetas independentes, a menos que o projeto defina formalmente uma classificação derivada.

## 6. O índice Lucene é uma projeção com transformações

### 6.1 Indexação e tipos

`IndexItem.Document()` grava as propriedades básicas, depois os extras, depois Metadata. Um mesmo valor pode gerar `Point`, `StoredField` e `DocValues`; essas cópias existem para busca/ordenação e não representam três fatos. Extras podem registrar o tipo com base no primeiro valor Java observado. O mapa de tipos pode ser salvo como `metadataTypes.txt` e restaurado. Fontes: [tipos e persistência][index-config], [extras e Metadata][index-extra-loop], [representações tipadas][index-values].

| Entrada | Tratamento observado no índice | Cuidado de modelagem |
|---|---|---|
| `Date` | Formatação em String/data e inclusão na timeline | Preservar papel do campo e granularidade/fuso disponíveis; não deduzir precisão do literal formatado |
| `Byte`/`Short`/`Integer`, `Long`, `Float`, `Double` | Campos numéricos e doc values apropriados | Não converter identificadores de conta/telefone em número por aparência |
| `Collection<?>` em extras | Iteração de cada valor com flag multivalorado | Lista Java não prova ordem semântica preservada no índice |
| Metadata | Percorre `getValues(key)` e trata **sempre como multivalorado** | Uma observação única não autoriza cardinalidade máxima 1 do domínio |
| Metadata sem tipo registrado | Tenta também `<chave>:number` ou `<chave>:date`; preserva campo original | O campo derivado é conversão, não um conceito novo |
| Metadata com valor incompatível com tipo registrado | Usa `<chave>:string` | Pode haver misturas e falhas; registrar regra em vez de forçar conversão silenciosa |
| Texto/genérico | `toString()`, campo armazenado e valor normalizado para doc values | Objetos ricos podem perder estrutura; não reconstruir contrato Java apenas a partir do índice |
| `KnnVector` | Vetores float, binário armazenado e campo KNN; sufixa nome quando múltiplo | Embedding é artefato analítico, não entidade identificada |
| `common:geo:locations` | Divide `lat;lon`, verifica limites, grava campos geo e literal | Preservar ordem/CRS conforme produtor, e não tomar coordenada como endereço |

Fontes: [valores e KNN][index-values], [Metadata e coerções][index-metadata].

`IndexItem` ignora certas chaves duplicadas/técnicas (`Content-Type`, `Content-Length`, resource name, Indexer content type/timeout, `File Name`, `File Size`, `ocrCharCount` já movido para extra). Campos desconhecidos de HTML podem nem ser indexados se não tiverem tipo registrado, com exceção UFED prevista no código. Fontes: [ignoredMetadata][index-config], [filtro HTML][index-metadata]. **Proposta KG:** não usar o conjunto de campos de um índice como prova de cobertura de todos os dados do parser.

### 6.2 Um item não é necessariamente um documento Lucene

`IndexTask` grava documentos filhos para os fragmentos de `content`, com `fragNum` e `fragParentId`, e um documento pai para os metadados do item. A divisão usa tamanho e sobreposição configurados. Fontes: [fragmentação e bloco de documentos][index-fragments]. **Proposta KG:** `EvidenceItem` e `IndexedTextFragment` precisam de identidades separadas; contagem de documentos Lucene não é contagem de mensagens ou de arquivos.

### 6.3 `linkedItems` é consulta, não chave estrangeira

Telegram escreve `hash:<mediaHash>`; WhatsApp escreve uma consulta retornada por `getMediaQuery()` e pode acrescentar várias consultas. Outros parsers podem escrever outras formas. Fontes: [Telegram][telegram-link], [WhatsApp][whatsapp-link]. Uma consulta pode resolver zero, um ou muitos itens e pode depender do conjunto de evidências disponível. `sharedHashes` informa hashes, `sharedItems` consultas/itens compartilhados conforme o produtor e `linkedItems` consultas de referência; não promover todos para a mesma aresta `HAS_ATTACHMENT`.

**Proposta KG:** catalogar um `ItemReference` com `referenceKind`, `queryLanguage`, `rawQuery`, `producer`, `sourceItem`, e somente depois uma relação de resolução com cada candidato. O esquema pode conter o conceito de resolução sem executar consultas nem carregar evidências nesta etapa.

## 7. O grafo operacional existente: cobertura e regras reais

### 7.1 Execução e configuração

`GraphTask` é ativado por `enableGraphGeneration`, lê `GraphConfig.json`, escreve CSVs em `neo4j/csv`, normaliza os arquivos e gera o banco Neo4j em `neo4j/data`. A tarefa só processa itens `isToAddToCase()` e aceitos pelo filtro de categorias. Fontes: [GraphTaskConfig][graph-task-config], [inicialização/finalização][graph-init], [fluxo/filtro][graph-process].

O `GraphConfig.json` deste commit define `process-proximity-relationships=false`, nome `near_hit`, distância 100, região telefônica `auto`, inclusão `.*` e exclusão de categorias como Internet History, Programs and Libraries, Other files, Unallocated e discos. O código aplica o teste a cada categoria acumulando `include` com AND. Proximidade também é explicitamente desconsiderada em relatórios. Fontes: [configuração][graph-config], [filtro][graph-process], [limitação de relatório][graph-init].

### 7.2 Nós, identificadores e unificação

| Caminho | Nós/propriedades observados | Regra/limitação | Fonte |
|---|---|---|---|
| Endereço de e-mail | `EMAIL` / `emailAddress`; nome extraído do restante da string | Endereço convertido para lower case; se vários endereços forem encontrados, escolhe o primeiro do conjunto ordenado para o nó | [normalização][graph-phone-email] |
| Telefone | `PHONE` / `phoneNumber` | Libphonenumber, região configurada, `Leniency.POSSIBLE`, formato INTERNATIONAL; trata JID WhatsApp e adapta telefone brasileiro antigo com 9 | [telefones][graph-phone-email] |
| Conta por serviço | `PERSON` / `userAccount` = `account + " (" + service + ")"` | Serviço vem de UFED SourceApplication/ServiceType/Source ou accountType; WhatsApp direciona para telefone | [conta][graph-account] |
| Grupo de comunicação | `CONTACT_GROUP` / `name` | String do destinatário trim/lowercase; não ID de grupo com escopo de aplicativo | [grupo][graph-phone-email] |
| Fallback | `GENERIC` / `entity` | String trim/lowercase | [fallback][graph-phone-email] |
| Registro de contato/conta | `PERSON`, com telefones, e-mails, nomes, organização, endereços, notas, conta | Escolhe uma chave principal e cria replacements para outros identificadores; combina nós PHONE/EMAIL com PERSON | [pessoa/replacements][graph-person] |
| Proprietário genérico da fonte | `DATASOURCE` / `evidenceUUID`, nome raiz | Pode substituir o nó pelo telefone do primeiro MSISDN disponível; não prova de pessoa proprietária | [fonte/owner][graph-contacts-wifi] |
| Rede Wi-Fi UFED | `WIFI` / `mac_address` BSSId; fallback `SSID` | SSID não identifica univocamente uma rede mundial | [Wi-Fi][graph-contacts-wifi] |
| Entidades de regex configuradas | `DOCUMENT`, `PERSON`, `ORGANIZATION`, `EMAIL`, `URL`, `IP`, `MAC_ADDRESS`, `BANK_ACCOUNT`, `MONEY_TRANSFER`, `PHONE`, `CAR` | Só participam do caminho de proximidade quando habilitado e com chaves que casem com a configuração | [configuração][graph-config], [processamento][graph-proximity] |

`GraphConfiguration` também declara constantes para labels; labels dinâmicos continuam possíveis. A declaração de `BANK_ACCOUNT` ou `MONEY_TRANSFER` não prova extração de uma conta completa ou evento financeiro. Fonte: [labels e configuração][graph-configuration].

`GraphFileWriter` calcula `nodeId = MD5(label + "_" + uniquePropertyName + "_" + uniquePropertyValue)`. Esse hash não é o `hash` do conteúdo, `trackId` nem `globalId`. `writeNodeReplace()` registra redirecionamentos; a normalização posterior reescreve relacionamentos e une registros de nós, agregando propriedades. Fontes: [escrita e replacements][graph-writer], [nodeId e normalização][graph-id], [merge CSV][graph-merge].

**Proposta KG:** manter `Person`, `UserAccount`, `TelephoneIdentifier`, `EmailAddress` e `ContactRecord` separados. Vincular identificadores a registros observados e representar resolução de identidade como hipótese com regra e suporte. Não importar `writeNodeReplace()` como `owl:sameAs`: um número compartilhado/reciclado, conta de serviço ou contato com múltiplos nomes não determina identidade civil.

### 7.3 Arestas e suporte de evidência

| Caminho | Origem → destino / tipo observado | Propriedades de suporte | Fonte |
|---|---|---|---|
| Comunicação | Nó resolvido do `Communication:From` → cada `Communication:To`, Cc e Bcc; tipo `message`, `email`, `call` ou fallback | `relId = evidence.getId()`; `dataSource = evidence.getDataSource().getUUID()` | [emissão][graph-communication] |
| Contato | Conta `contactOfAccount` com serviço, ou owner genérico da fonte → nó do registro/pessoa | Mesmas `relId` e `dataSource` | [contato][graph-contacts-wifi] |
| Wi-Fi | Owner genérico da fonte → nó WIFI; `wirelessnetwork` | Mesmas `relId` e `dataSource` | [Wi-Fi][graph-contacts-wifi] |
| Proximidade regex | Entidade configurada de um hit → entidade de outro hit; `near_hit` configurável | Mesmo item como suporte; offsets comparados com distância máxima; evita par repetido por item | [proximidade][graph-proximity] |

As comunicações não viram necessariamente nós de evento nesse grafo: mensagem/e-mail/chamada é frequentemente uma aresta. Para mensagem UFED cujo remetente é SYSTEM_MESSAGE, o código ignora a comunicação. O remetente é obtido com `metadata.get()` e os destinatários com `getValues()`, portanto a regra operacional não preserva simetricamente multiplicidade. O MIME escolhe o tipo da relação em uma cadeia de condições; MIME UFED desconhecido pode produzir relação pelo sufixo do tipo. Fontes: [classificação MIME][graph-relation-type], [emissão][graph-communication].

**Proposta KG:** representar o evento/registro `Message`, `Email`, `CallRecord`, `ContactRecord` ou `NetworkObservation` explicitamente, com papéis dos participantes. Arestas compactas sender→recipient podem ser projeções futuras. Assim data, direção, corpo, status, origem e participantes múltiplos têm lugar sem precisar sobrescrever uma aresta agregada.

`relId` + `dataSource` permite voltar ao item, mas não fornece por si só caminho do campo, SQL/registro original, offset, parser/version/configuração ou justificativa de identity resolution. O CSV de relacionamentos prepara exatamente `start`, `end`, `type`, `dataSource`, `relId` e aceita propriedades adicionais. Fonte: [campos CSV][graph-csv]. Nosso esquema de proveniência deve ser mais explícito.

### 7.4 Descompassos de configuração que afetam a interpretação

Há nomes de regex antigos no `GraphConfig.json`: `Regex:CPF`, `Regex:CNPJ`, `Regex:TITULO_ELEITOR`, `Regex:PISPASEP`, `Regex:CNH`, `Regex:CONTA_BANCARIA`, `Regex:PLACA`. A configuração de regex fornecida no mesmo snapshot usa `BR_CPF`, `BR_CNPJ`, `BR_TITULO_ELEITOR`, `BR_PISPASEP`, `BR_CNH`, `BR_BANK_ACCOUNT`, `BR_CAR_PLATE`. `RegexTask` concatena `Regex:` ao nome literal da regra, e `getEntityWithMetadata()` faz lookup por nome. **Portanto não se deve declarar cobertura efetiva desses mapeamentos a partir da presença de ambos os arquivos.** Fontes: [GraphConfig][graph-config], [RegexConfig][regex-config], [nome produzido][regex-match], [lookup][graph-configuration].

`MONEY_TRANSFER` é mapeado a `Regex:SWIFT`; o validador SWIFT verifica existência do código em `SwiftCodeService`. Um código bancário citado em texto não constitui uma transação. Fontes: [mapeamento][graph-config], [SwiftCodeRegexValidatorService][swift].

Também há operações pós-importação com labels `EVIDENCIA`, `TELEFONE` e `FACEBOOK`, diferentes dos caminhos principais em inglês. O catálogo deve distinguir código existente de cobertura demonstrada por execução/teste: esses trechos não autorizam postular que todo item tem um nó `DOCUMENT` ligado a todas as entidades mencionadas. Fontes: [post-generation statements][graph-config], [GraphGenerator/groupContacts][graph-generator].

## 8. Enriquecimentos: estruturas, saída e limites

### 8.1 Regex e menções

`RegexHits` tem `hit:String` e vários `offsets:long[]`. `RegexTask` processa três streams em chamadas separadas: texto extraído, nome do item e String montada com atributos extras (excluindo certas chaves de hashes/IDs e resultados de regex). Em cada `processRegex()` o contador `totalOffset` recomeça em zero, mas os hits são agregados na mesma chave `Regex:<regra>`. Portanto o offset não é genericamente um offset de bytes do arquivo nem informa sozinho a qual stream pertence. Fontes: [RegexHits][regex-hits], [três streams][regex-streams], [match e agregação][regex-match].

A validação é plugável por `ServiceLoader`; se nenhum validador atender ao nome, `RegexValidator.validate()` retorna `true`. Existe opção de formatação/normalização e limite de resultados que pode escrever `maxHitsReached<chave>`. A indexação genérica usa `toString()` para `RegexHits`; esse método retorna somente o hit. Logo offsets e estrutura JVM não devem ser prometidos como recuperáveis do campo String indexado. Fontes: [loader/default][regex-validator], [registro de validadores][regex-services], [agregação/limite][regex-match], [toString][regex-hits], [indexação genérica][index-values].

**Proposta KG:** `PatternMention` com tipo de regra, texto observado, valor normalizado, estado de validação, canal textual e localização quando conhecida. Não tratar um hit como titularidade ou evento. A localização deve ter `offsetUnit` e `coordinateSpace`; quando o IPED não guardar o stream, registrar essa lacuna.

### 8.2 Criptomoedas e material de carteira

| Tipo detectado no snapshot | Produtor/estrutura | O que o código permite concluir | Fonte |
|---|---|---|---|
| Bitcoin address | `Regex:CRYPTOCOIN_BITCOIN_ADDRESS` | String compatível com regex e validador de Base58/Bech32; não saldo, titular ou transação | [regra][regex-config], [validador][bitcoin-validator] |
| Bitcoin BIP38, WIF, xprv/xpub | Regras `CRYPTOCOIN_BITCOIN_BIP38_ENC_PRIV_K`, `...WIF_PRIV_K_UNC_PUB_K`, `...WIF_PRIV_K_COMP_PUB_K`, `...BIP32_HD_XPRV_KEY`, `...BIP32_HD_XPUB_KEY` | Categorias diferentes de material de chave; o catálogo deve preservar cada regra e caminho de validação | [regras][regex-config], [serviço Bitcoin][bitcoin-validator] |
| Monero | `CRYPTOCOIN_MONERO` | Regex configurado; nenhum serviço específico Monero está listado no arquivo de serviços auditado; não promover para checksum validado | [regra][regex-config], [serviços][regex-services], [fallback validação][regex-validator] |
| Bitcoin Cash, Ripple, Ethereum, Dogecoin, Dash, Litecoin, Tron | Regras `CRYPTOCOIN_BITCOIN_CASH_CASHADDR`, `...RIPPLE`, `...ETHEREUM`, `...DOGECOIN`, `...DASH`, `...LITECOIN`, `...TRON`; serviços distintos registrados | Correspondência/validação de representação; preservar tipo e validador por rede | [regras][regex-config], [serviços][regex-services] |
| Ethereum | Validador EIP-55 com Keccak | Verificação de capitalização checksum; regras de compatibilidade específicas não são equivalentes a consultar blockchain | [Ethereum][ethereum-validator] |
| Seed phrase | `CRYPTO_POSSIBLE_SEED_PHRASE_<idioma>` e `CryptoSeedPhraseValidatorService` | BIP-39 verifica tamanho de 12/15/18/21/24 palavras e checksum; Electrum é caminho adicional para `_EN` | [regras][regex-config], [validação seed][seed-validator] |
| Vestígio de hardware wallet | `SearchHardwareWallets.py`, lista `hardwarewallets.json` | Busca VID/PID em relatório SYSTEM do RegRipper e em setupapi.dev*.log; indício de dispositivo identificado pela lista | [busca][hardware-search] |

O script de hardware gera um novo `Item` com pai/subitem/path, conteúdo textual exportado e Metadata: `Hardware-Wallet-Found`, `Hardware-Wallet-VendorID`, `Hardware-Wallet-ProductID`, `Hardware-Wallet-VendorName`, `Hardware-Wallet-DeviceName`. Não produz endereço, saldo, seed, transação ou prova de posse da carteira. Fonte: [emissão do subitem][hardware-output].

Há ainda um descompasso específico no validador Bitcoin deste snapshot: `getRegexNames()` registra as regras BIP38 e xprv, mas o mapa de prefixos inicializado contém apenas `1`, `3`, `5`, `K`, `L` e `xpub` (com duas versões para este último). `AltcoinBase58CheckValidator.validate()` retorna `false` quando nenhum prefixo cadastrado corresponde. Assim, a presença da regex BIP38/xprv não demonstra coleta efetiva dessas formas pelo caminho ativo desse serviço. Esta conclusão é uma leitura do fluxo estático, não resultado de executar uma suíte de carteiras. Fontes: [nomes/prefixos Bitcoin][bitcoin-validator], [decisão Base58][altcoin-validator].

**Proposta KG:** separar `CryptoAddressMention`, `KeyMaterialMention`, `SeedPhraseMention`, `HardwareDeviceTrace`, `CryptoWallet` e `BlockchainTransaction`. Os quatro primeiros têm suporte observado aqui; os dois últimos são conceitos possíveis do projeto, sem extração universal correspondente neste núcleo. Relações como `controlsAddress`, `ownsWallet` ou `transferredAsset` exigem outra fonte estruturada/regra com evidência; não derivá-las apenas da regex ou do USB.

### 8.3 Financeiro: OFX/OFC são decodificação estruturada para planilha

`OFXParser` suporta `application/x-ofx-v1` e `application/x-ofx-v2`, usa classes da dependência ofx4j e gera um XLS como subitem com `isDecodedData=true`. **A saída de contas/transações é conteúdo de células da planilha, não um conjunto de novos `EvidenceItem` FinancialTransaction com Metadata próprio.** `parse()` chama `decodeSignon()`, `decodeBank()`, `decodeCreditCard()` e `decodeInvestimentWarn()`. Apesar de existir `decodeInvestiment()` com código detalhado, ele não é chamado nesse caminho; o warning contém TODO de implementação. Fontes: [OFXParser/entrada e saída][ofx-parse], [warning][ofx-investment-warning].

| Estrutura OFX percorrida | Campos usados/produzidos pelo parser | Representação de saída | Fonte |
|---|---|---|---|
| Signon/status/instituição | StatusCode, Severity, Language, instituição ID/organization, timestamp, user key/expiration, profile/account last update, session/access key | Sheet Signon e células | [decodeSignon][ofx-signon] |
| Conta bancária/extrato | Bank ID, account number, branch ID, account type/key, moeda, ledger/available balance com data, intervalo de transações | Sheet Bank e sheet de transações por conta | [decodeBank][ofx-bank] |
| Transação bancária | Tipo, ID/FITID, data posted, amount, memo, check number, initiated/available date, correction/temp ID, reference number, SIC, payee ID/name/payee, currency/original currency e exchange rates | Uma linha de células por transação | [transações][ofx-transactions] |
| Cartão/extrato/transação | Conta/key, moeda, saldos, intervalo; campos de transação análogos aos bancários | Sheets CreditCard/Transactions | [cartão][ofx-card] |
| Investimento | Presença da mensagem de investimento detectada; método detalhado existe, mas não integra `parse()` | Warning no caminho ativo | [warning][ofx-investment-warning], [chamadas][ofx-parse] |

Para rastreio futuro, o método inativo `decodeInvestiment()` contém conta/broker ID, banco de transações e `BaseInvestmentTransaction` com type, transaction/server/reversal IDs, trade/settlement date e memo. Isso é **estrutura no código sem garantia de saída ativa**. Não foi encontrado suporte para afirmar genericamente que este parser gera ativo, quantidade e preço por transação em seu caminho ativo. Fonte: [método e campos][ofx-investment].

`OFCParser` define classes JAXB no mesmo arquivo:

| Classe | Campos Java observados | Multiplicidade Java | Fonte |
|---|---|---|---|
| `OFC` | `DTD`, `CPAGE`, `ACCTSTMT` | Strings e `Vector<ACCTSTMT>` | [OFC/ACCTSTMT][ofc-model-start] |
| `ACCTSTMT` | `ACCTFROM`, `STMTRS` | Vetores de contas/respostas | [OFC/ACCTSTMT][ofc-model-start] |
| `ACCTFROM` | `BANKID`, `BRANCHID`, `ACCTID`, `ACCTTYPE` | Strings; account type Integer | [conta e enum de código][ofc-account] |
| `STMTRS` | `DTSTART`, `DTEND`, `LEDGER`, `STMTTRN` | Strings; vetor de transações | [extrato/transação][ofc-transactions] |
| `STMTTRN` | `TRNTYPE`, `DTPOSTED`, `TRNAMT`, `FITID`, `CLTID`, `SRVRTID`, `CHKNUM`, `SIC`, `PAYEEID`, `NAME`, `PAYEE`, `ACCTTO`, `MEMO` | Tipo Integer; demais Strings | [campos e códigos][ofc-transactions] |

`ACCTTYPE` mapeia códigos para Checking, Savings, Credit card, Money market, Line of credit, Loan, Interbank transfer payee e Other. `TRNTYPE` mapeia Credit, Debit, Interest, Dividend, Service charge, Deposit, ATM withdrawal, Transfer, Check, Electronic payment, Cash withdrawal, Electronic payroll deposit e Other. `OFCParser` também cria workbook e emite um XLS derivado via `parseEmbedded()`. Fontes: [códigos da conta][ofc-account], [códigos de transação][ofc-transactions], [saída XLS][ofc-parse].

**Proposta KG:** `FinancialAccountRecord`, `StatementRecord`, `TransactionRecord`, `BalanceObservation`, `CurrencyAmount` e `FinancialInstitutionReference` podem ser extraídos dessas estruturas no projeto futuro, preservando conta/extrato/linha e campo de origem. Usar decimal e moeda para quantias no esquema do projeto, mantendo o valor bruto do parser; não copiar para a ontologia um `String TRNAMT` como decisão financeira definitiva nem um `double` de célula como representação exata. Manter `SWIFTCodeMention` separado de `TransactionRecord`.

### 8.4 OCR, QR Code, NER, transcrição e faces

| Produtor | Entrada/condições e saída observada | Elemento proposto no KG e limite | Fonte |
|---|---|---|---|
| `OCRParser` | OCR de imagens/PDFs via Tesseract, texto pelo handler, cache de resultados; `ocrCharCount` no Metadata | `OcrResult`/`TextRepresentation`; não uma transcrição manual ou verdade do domínio | [OCRParser][ocr] |
| `ParsingTask.handleMetadata` | Move `ocrCharCount` para extra Integer; imagem com ≥100 chars vira categoria scanned | Categoria é regra de processamento; preservar contagem e regra | [promoção OCR][parse-handle] |
| `QRCodeTask` | Imagem adicionável com hash; ImageIO, tamanho >80×80, `QRCodeReader.decode`; extras `QRCodeText`, `QRCodeHex`, `QRCodePoints` | `BarcodeObservation` com texto, bytes e pontos; código atual decodifica um resultado por chamada, não garantir multi-QR; não resolve automaticamente conteúdo como pagamento | [QRCodeTask][qr] |
| `NamedEntityTask` | Texto em fragmentos de até 100000 chars, escolha de modelo por idioma/score, cópia de chaves do prefixo Tika NER ao Metadata; remove resultados enormes | `NamedEntityMention`; não pessoa/organização resolvida; o fluxo não registra offsets/confiança por menção | [NER][ner] |
| `AudioTranscriptTask`/`AbstractTranscriptTask` | Implementação configurável, filtro MIME/tamanho/known files, cache por hash, Metadata `audio:transcription` e `audio:transcriptConfidence` | `TranscriptResult` com implementação/configuração/cache/score; score não é probabilidade universal nem timestamp por palavra | [filtros][transcript-filter], [transcrição][transcript] |
| `FaceRecognitionTask.py` | Resultado por imagem ou preview/frame de vídeo conforme configuração; contagem, regiões e encodings; cache por hash; conversão dos vetores para `IndexItem.KnnVector` | `FaceObservation`/`ImageRegion`/`FeatureVector`; não nome ou identidade de pessoa | [faces][faces], [KNN][index-values] |
| Constantes de idade | `faceAge:labels` em `ExtraProperties` | `AgeEstimate` se tarefa correspondente produzir; existência da constante não prova execução nem idade civil | [constantes][extras-result] |

Para qualquer enriquecimento, a ausência de campo pode significar tarefa desabilitada, filtro de entrada, dependência externa ausente, erro, timeout, cache vazio ou resultado sem correspondência. O catálogo deve registrar as condições observadas e evitar uma regra geral `não há campo ⇒ não há entidade`. Fontes de exemplos de filtros: [QR][qr], [NER][ner], [transcrição][transcript], [faces][faces].

## 9. Contrato recomendado para o catálogo e o esquema futuro

Estas são **propostas KG**, motivadas pelos mecanismos observados acima. Não são alegações de que o IPED já implemente essas classes.

1. **Separar suporte de evidência e objeto de domínio.** `EvidenceItem` representa a ocorrência técnica; `MessageRecord` ou `ContactRecord` representa uma leitura de domínio; uma pessoa/conta/objeto real é outro nível. Um relatório HTML pode apresentar muitos registros e um mesmo registro pode ter várias representações.
2. **Representar atividades de extração.** `ExtractionActivity` referencia reader/parser/task, classe, commit IPED, dependências, configuração e momento/estágio quando disponíveis. Um nome `X-Reader` ou `TIKA_PARSED_BY` é ponto de partida, não proveniência completa.
3. **Representar a asserção e sua origem.** Para cada valor: item-fonte, modelo/classe/campo produtor, chave original/normalizada, valor bruto/tipado, origem SQL/XML/arquivo/célula quando o código a expõe, método, validação/confiança e natureza observada/derivada/inferida.
4. **Usar relações de linhagem específicas.** Contenção do sistema de arquivos, parent virtual, extração embedded, carving, derivação de relatório e referência de mídia devem ser distinguíveis. Armazenar o container emissor e o pai lógico.
5. **Separar identificação e resolução.** Um `Identifier` tem esquema/serviço, namespace, valor original/normalizado e escopo; `IdentityResolutionAssertion` registra regra, evidências e candidatos. Deixar `sameAs` para equivalência efetivamente demonstrada.
6. **Preservar status e informação parcial.** Recuperação deleted, timeout, fallback, erro, truncamento/maxHitsReached e cobertura condicionada são propriedades da observação/atividade. Não converter falta de dado em negação.
7. **Guardar papéis temporais.** `created`, `modified`, `Communication:Date`, `visitDate`, `downloadDate`, data postada/liquidação e observação de saldo não são sinônimos. Uma entidade evento pode ter mais de um tempo e diferentes precisões/fusos.
8. **Aplicar validação de dados separada da semântica.** Cardinalidade de `List`, campo nullable ou `boolean` Java descreve implementação. Restrições fechadas do projeto devem ser justificadas por domínio/competency questions e eventualmente expressas em shapes. Não deduzir `owl:FunctionalProperty`, existência obrigatória ou disjunção de classes a partir de um getter.

Campos mínimos recomendados para cada **entrada do catálogo de schema**:

`entryId`, `domain`, `observedSymbol`, `symbolKind`, `qualifiedJavaClass`, `sourcePath`, `sourceStartLine`, `sourceEndLine`, `commit`, `inputMime`, `outputMime`, `producer`, `storageChannel`, `producerFieldOrKey`, `normalizedKey`, `javaType`, `javaMultiplicity`, `sourceRecordScope`, `identityRule`, `relationshipMechanism`, `representation`, `configurationGate`, `transformation`, `lossOrLimitation`, `semanticProposal`, `reviewStatus`.

Para cada propriedade futura do KG, conservar pelo menos uma entrada do catálogo como justificativa, ou marcá-la explicitamente como extensão do projeto. Isso permite revisar o esquema quando o IPED mudar sem perder a origem das decisões.

## 10. Correções incorporadas nas notas anteriores

As notas iniciais foram revistas junto com este catálogo. A tabela registra as afirmações substituídas e o código que fundamenta a correção.

| Nota anterior | Problema verificável | Correção e fonte |
|---|---|---|
| `data-model.md`, trecho da interface | Inventava `getSha1/getSha256/getSha512/getExtractedText`; `getHash` fixo MD5 | API real usa `getHash`, `getTextReader`, extras por algoritmo e configuração do hash padrão: [IItemReader][item-reader], [HashTask][hash-write] |
| `data-model.md`, ExtraProperties | Dizia que todas as propriedades ficam em `getExtraAttributeMap()` | Comunicação é usada via Metadata no próprio GraphTask; há canais separados: [GraphTask][graph-communication], [Item][item-state] |
| `data-model.md`, BasicProps | `HASCHILD` descrito como `hasChild` | Literal é `hasChildren`: [BasicProps][basic] |
| `data-model.md`, virtual items | Generalizava IDs virtuais persistentes e `isDecodedData=true` a todo virtual | Protocolo virtual é consumido/removido; flag decoded só é promovida quando fornecida: [ParsingTask][embedded-fields], [mapa virtual][embedded-queue] |
| `data-model.md`, links/consultas | Exemplo `hash:sha256:...` e namespaces `basic:*`, `extra:*`, `evidence:*`; sintaxe `==` | Índice usa nomes reais de campos; os parsers mostram consultas como `hash:<valor>`: [IndexItem][index-identity], [Telegram][telegram-link] |
| `parser-architecture.md`, herança | `StandardParser` abaixo de AbstractParser e `RawStringParser` abaixo de StandardParser | Standard estende CompositeParser; RawString estende AbstractParser: [declarações][standard], [RawString][raw] |
| `parser-architecture.md`, conteúdo | Equiparava XHTML produzido a XHTML armazenado como full text | ParsingReader/TextCache recebem texto para índice; HTML derivado/preview é outra representação: [ParsingTask][parse-text], [IndexTask][index-fragments] |
| `data-catalog.md`, identidade | `evidenceUUID` descrito como fonte/caso | É UUID de IDataSource, diferente do escopo de caso/consulta: [DataSource][datasource], [IndexItem][index-identity] |
| `data-catalog.md`, extras | Misturava estado temporário com extras | `tempAttributes` é outro mapa; indexação percorre extras e Metadata: [Item][item-state], [IndexItem][index-extra-loop] |
| `data-catalog.md`, materializationKind | Propunha enum único physical/embedded/carved/virtual/report sem discutir sobreposição | Modelar facetas: subitem decodificado também pode ser relatório com bytes exportados: [ParsingTask][embedded-fields] |
| `data-catalog.md`, finanças | Investimento/ativo/quantidade/preço apresentados como cobertura consolidada de OFX; SWIFT incluído em MoneyTransfer | Caminho ativo avisa sobre investimento e não chama decoder detalhado; SWIFT é menção de código; saída financeira é XLS: [OFX][ofx-parse], [warning][ofx-investment-warning], [SWIFT][swift] |
| `repository-overview.md` e catálogo inicial, grafo | Labels e GraphTask apresentados sem fórmulas de identidade/filtros/replacements | Grafo operacional é projeção filtrada e heurística; documentar suporte por item, regras e configuração: [GraphTask][graph-process], [writer][graph-writer], [GraphConfig][graph-config] |

## 11. Cobertura e limites desta auditoria

Foram auditados contratos centrais, todas as constantes de `BasicProps` e `ExtraProperties` neste snapshot, regras de identidade/hierarquia, emissão embedded, transformações de Metadata/índice, regras de GraphTask/GraphFileWriter/GraphConfig, enriquecimentos listados e o caminho ativo OFX/OFC. As classes de domínio de chats, e-mail, UFED, browsers, artefatos de sistema e demais parsers são detalhadas nos capítulos respectivos do catálogo.

O inventário estrutural extraído por AST complementa este capítulo: [tipos/campos da API](gerado/iped-api.md), [tipos/campos do engine](gerado/iped-engine.md), [parsers misc/financeiros](gerado/parsers-misc.md), [todos os campos em JSON](dados/campos.json), [métodos em JSON](dados/metodos.json), [projeções de metadados em JSON](dados/metadados.json) e [registro das fontes](dados/fontes.json). Esse inventário permite localizar cada declaração; o texto deste capítulo justifica como as declarações participam do fluxo e onde não equivalem a uma entidade do domínio.

Esta é auditoria estática: não executou IPED em evidências e não demonstra que todas as configurações opcionais estejam operacionais em uma instalação. Dependências Tika/ofx4j e ferramentas externas não foram clonadas como se estivessem no repositório IPED; seus símbolos aparecem como dependências, sem prometer definição local. Quando há método presente mas não chamado, configuração desatualizada ou estrutura que se perde na projeção para o índice, isso foi indicado no registro correspondente.

[item-reader]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L21-L170
[item-interface]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L32-L217
[item-state]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L105-L220
[item-extra]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L1022-L1033
[item-metadata]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L1346-L1365
[item-counter]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L80-L103
[item-parent]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L1125-L1157
[item-id]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemId.java#L12-L18
[datasource-api]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/datasource/IDataSource.java#L14-L24
[datasource]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/DataSource.java#L8-L46
[basic]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L8-L44
[media]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L9-L78
[extras-start]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L18-L40
[extras-communication]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L42-L89
[extras-link]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L91-L137
[extras-user]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L139-L167
[extras-result]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L169-L207
[track-resume]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/util/Util.java#L149-L183
[track-generate]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/util/Util.java#L195-L243
[queue-track]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/core/ProcessingQueues.java#L103-L139
[hash-algorithms]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashTask.java#L54-L97
[hash-filter]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashTask.java#L115-L129
[hash-write]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashTask.java#L181-L204
[hash-config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/HashTaskConfig.txt#L1-L3
[index-config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L111-L247
[index-identity]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L266-L319
[index-core]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L321-L457
[index-extra-loop]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L459-L497
[index-time]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L500-L559
[index-values]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L595-L677
[index-metadata]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L697-L764
[index-fragments]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexTask.java#L145-L215
[metadata-normalize]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L350-L417
[metadata-rename]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L161-L192
[metadata-prefix]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L626-L659
[reader-api]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/DataSourceReader.java#L30-L110
[reader-dispatch]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/ItemProducer.java#L71-L143
[parse-context]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L227-L290
[parse-text]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L298-L425
[parse-handle]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L430-L482
[embedded-parent]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L509-L570
[embedded-fields]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L573-L680
[embedded-queue]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L678-L705
[standard]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L62-L181
[standard-detect]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L218-L239
[standard-result]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L292-L347
[raw]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/RawStringParser.java#L38-L49
[telegram-link]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L113-L130
[whatsapp-link]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1083-L1146
[graph-task-config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTaskConfig.java#L8-L43
[graph-init]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L116-L195
[graph-process]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L206-L240
[graph-relation-type]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L243-L281
[graph-phone-email]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L307-L394
[graph-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L397-L443
[graph-communication]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L446-L483
[graph-person]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L517-L646
[graph-contacts-wifi]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L672-L760
[graph-proximity]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphTask.java#L764-L855
[graph-configuration]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphConfiguration.java#L33-L247
[graph-config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/GraphConfig.json#L1-L144
[graph-csv]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphFileWriter.java#L137-L157
[graph-writer]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphFileWriter.java#L230-L307
[graph-id]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphFileWriter.java#L460-L499
[graph-merge]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphFileWriter.java#L670-L765
[graph-generator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/graph/GraphGenerator.java#L118-L198
[regex-config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/RegexConfig.txt#L17-L107
[regex-hits]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexHits.java#L8-L54
[regex-streams]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexTask.java#L283-L314
[regex-match]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexTask.java#L315-L382
[regex-validator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexValidator.java#L32-L82
[regex-services]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/resources/META-INF/services/iped.engine.task.regex.RegexValidatorService#L1-L24
[swift]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/validator/swift/SwiftCodeRegexValidatorService.java#L10-L38
[bitcoin-validator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/validator/crypto/BitcoinAddressValidatorService.java#L9-L57
[altcoin-validator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/validator/crypto/AltcoinBase58CheckValidator.java#L14-L50
[ethereum-validator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/validator/crypto/EthereumAddressValidatorService.java#L13-L71
[seed-validator]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/validator/CryptoSeedPhraseValidatorService.java#L26-L154
[hardware-search]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/scripts/tasks/SearchHardwareWallets.py#L13-L118
[hardware-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/scripts/tasks/SearchHardwareWallets.py#L123-L152
[ofx-parse]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1120-L1199
[ofx-signon]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L181-L263
[ofx-bank]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L275-L402
[ofx-transactions]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L410-L503
[ofx-card]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L527-L740
[ofx-investment-warning]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L765-L785
[ofx-investment]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L788-L1044
[ofc-parse]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L356-L405
[ofc-model-start]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L415-L450
[ofc-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L470-L523
[ofc-transactions]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L529-L616
[ocr]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ocr/OCRParser.java#L336-L431
[qr]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/QRCodeTask.java#L121-L190
[ner]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L112-L207
[transcript]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L370-L415
[transcript-filter]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L92-L108
[faces]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/scripts/tasks/FaceRecognitionTask.py#L238-L386
