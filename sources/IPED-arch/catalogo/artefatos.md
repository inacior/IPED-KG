# Catálogo técnico de artefatos, arquivos e atividades

Base de rastreio: IPED no commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Os links para código são permanentes nesse commit. Este capítulo cobre navegadores, Windows, bancos de dados, nuvem, P2P, contêineres, aplicativos, documentos, mídia, geodados e material criptográfico. Comunicação e núcleo do processamento são tratados nos outros capítulos.

## 1. Como interpretar o catálogo

Há três níveis diferentes no código: **modelo em memória** (bean Java, árvore binária, objeto de biblioteca); **saída do parser** (texto/HTML, metadados e subitens); e **conceito proposto para o nosso grafo**. A existência de uma classe ou de uma coluna HTML não significa que IPED crie um nó ou um documento indexado independente para ela. Quando uma relação aparece abaixo como candidata, é uma decisão de modelagem nossa, sustentada pelos campos indicados, e não uma relação RDF já emitida por IPED.

`ITEM_VIRTUAL_ID`/`PARENT_VIRTUAL_ID` descrevem a árvore de subitens de uma execução do parser; não são identificadores globais do objeto representado. IDs de banco, caminhos, hashes, GUIDs e IDs de nuvem pertencem a espaços de identificação distintos. `LINKED_ITEMS` guarda consultas do índice, enquanto `SHARED_HASHES` guarda hashes associados a compartilhamento. Esses valores precisam ser preservados como evidência do vínculo antes de qualquer resolução de identidade.

O [ParserConfig.xml padrão][config] fixa implementações e opções; perfis podem sobrescrevê-las. A tabela abaixo descreve **capacidade estática observada no código**. Ela não atesta que um caso executado tenha todos esses tipos, dependências, plugins ou opções habilitados. Em particular, recuperação de registros, extração individual e parsers externos têm condições próprias.

O inventário AST complementa a leitura semântica deste capítulo com os membros e métodos de todas as classes de cada família: [browsers](gerado/parsers-browsers.md), [EventTranscript](gerado/parsers-eventtranscript.md), [EVTX](gerado/parsers-evtx.md), [Timeline](gerado/parsers-winx.md), [USN](gerado/parsers-usnjrnl.md), [Registro](gerado/parsers-registry.md), [LNK](gerado/parsers-lnk.md), [GDrive](gerado/parsers-gdrive.md), [database](gerado/parsers-database.md), [JDBC](gerado/parsers-jdbc.md), [SQLite](gerado/parsers-sqlite.md), [Ares](gerado/parsers-ares.md), [eMule](gerado/parsers-emule.md), [BitTorrent](gerado/parsers-bittorrent.md), [Shareaza](gerado/parsers-shareaza.md), [contêineres](gerado/parsers-compress.md), [APK](gerado/parsers-apk.md), [misc/documentos](gerado/parsers-misc.md), [plist](gerado/parsers-plist.md), [OCR](gerado/parsers-ocr.md), [image](gerado/parsers-image.md), [video](gerado/parsers-video.md), [geo](gerado/iped-geo.md), [security](gerado/parsers-security.md), [Tor](gerado/parsers-tor.md), [VLC](gerado/parsers-vlc.md). Esse apêndice inclui classes auxiliares binárias que não justificam automaticamente um conceito de domínio.

## 2. Navegadores

### 2.1 Contratos de dados

Os parsers SQLite de navegador compartilham [AbstractSqliteBrowserParser][browser-base], derivada de `SQLite3DBParser`, e `extractEntries=true` por padrão. Os seguintes modelos existem de fato; tipos de data são `java.util.Date` salvo indicação diferente.

| Modelo Java | Campos declarados e tipos | Papel no esquema |
| --- | --- | --- |
| [Visit][visit] | `id:long`, `title:String`, `url:String`, `visitDate:Date` | Uma visita; não confundir com agregação por URL. |
| [ResumedVisit][resumed-visit] | `id:long`, `title`, `url`, `visitCount:long`, `lastVisitDate:Date` | Resumo de visitas a um endereço. |
| [Search][search] | `id:long`, `terms`, `title`, `url`, `lastVisitDate:Date` | Busca armazenada no histórico Chrome. |
| [Download][download] | `id:String`, `urlFromDownload`, `downloadedLocalPath`, `downloadedDate:Date`, `totalBytes:Long`, `receivedBytes:Long` | Uma atividade de download com endereço e destino locais. |
| [FirefoxMozBookmark][ff-bookmark] | `id:long`, `title`, `url`, `dateAdded:Date`, `lastModified:Date` | Bookmark Firefox. |
| [FirefoxMozPlace][ff-place] | `id:long`, `title`, `url`, `visitDate:Date` | Visita Firefox individual. |
| [FirefoxMozVisit][ff-visit] | `id:long`, `title`, `url`, `visitCount:long`, `lastVisitDate:Date` | Agregação Firefox; nome da classe não garante granularidade de evento. |
| [SafariVisit][safari-visit] / [SafariResumedVisit][safari-resumed] | `id`, `title`, `url`, `visitDate`; ou `visitCount` e `lastVisitDate` | Evento e resumo Safari. |
| [SafariBookmark][safari-bookmark] | `id:long`, `title`, `url`, `uuid` | Bookmark lido de plist. |
| [EdgeVisit][edge-visit] | `id:long`, `fileSize:long`, `accessCount:long`, `url`, `filename`, `creationDate`, `modifiedDate`, `accessedDate` | Entrada de WebCache ESE; não representa o Edge Chromium moderno em geral. |
| [EdgeContainer][edge-container] | `tableName` e coleção de `EdgeVisit` | Agrupamento pela tabela do WebCache. |

### 2.2 Parsers, saídas e rastreio

| Implementação e entrada reconhecida | Saída efetiva e metadados | Relações candidatas e ressalvas |
| --- | --- | --- |
| [ChromeSqliteParser][chrome], `application/x-chrome-sqlite` | Três relatórios: Downloads (`x-chrome-downloads`), History (`x-chrome-history`) e Searches (`x-chrome-searches`). Entradas individuais só para downloads e visitas, se `extractEntries`. | `Visit → url`; `Download → url` e `→ downloadedLocalPath`; `Database → report → entry`. A busca tem bean e HTML, mas este parser não faz `parseEmbedded` de cada `Search`. |
| [FirefoxSqliteParser][firefox], `application/x-firefox-places` | Relatórios + subitens `x-firefox-bookmarks-registry`, `x-firefox-history-registry`, `x-firefox-downloads-registry`. | Bookmark aponta para URL, tem criação/modificação; visita tem data de acesso; download tem URL, destino, data e bytes quando disponíveis. |
| [SafariSqliteParser][safari-sqlite], `application/x-safari-sqlite` | Relatório de histórico + subitens `x-safari-history-registry`. | `Visit → URL`, data de visita e título. As constantes de download presentes na classe não são prova de extração de downloads por esse fluxo. |
| [SafariPlistParser][safari-plist], `application/x-safari-plist` | Histórico, downloads e bookmarks em relatórios e subitens. | Preservar qual plist originou os dados. Neste snapshot o relatório de bookmarks usa a constante MIME de downloads; classificar apenas por MIME perde a diferença. |
| [EdgeWebCacheParser][edge], `application/x-edge-web-cache` | ESE via `EsedbLibrary`; relatórios de histórico por contêiner e subitens `x-edge-history-registry`. | URL, filename, acessos, tamanho e timestamps no modelo; metadados individuais são subconjunto. Requer biblioteca nativa. |
| [IndexDatParser][ie], `application/x-msie-cache` | Executa `msiecfexport`; saída textual do utilitário. | Não há bean Java de visita nem emissão estruturada de uma visita por linha nesse parser. |
| [FirefoxSavedSessionParser][ff-session], `application/x-firefox-savedsession` | Descompacta JSON LZ4 e escreve tabelas de abas e cookies. | Sem classe de domínio de sessão/cookie nem subitem individual aqui. Chaves JSON e texto do relatório são o ponto de extração semântica. |
| [CacheIndexParser][chrome-cache], `application/x-chrome-cache-index` | Reutiliza `Index`/`CacheEntry` do pacote `discord.cache`; lê arquivos `data_0…data_5` e `f*` do mesmo contexto; emite o corpo de cada resposta como subitem. | URL da requisição, título/nome derivado da URL, `chromeCache:isChromeCacheEntry`, `chromeCache:chromeCacheUrl`, nome de cache, criação e headers HTTP com prefixo. Relação `CacheEntry → response payload`; não tratar o corpo como evidência de visita humana. |

O ponto de escrita dos downloads e visitas Chrome é [ChromeSqliteParser, linha 134][chrome-output]: `ExtraProperties.URL`, `LOCAL_PATH`, `DOWNLOAD_DATE`, `DOWNLOAD_TOTAL_BYTES`, `DOWNLOAD_RECEIVED_BYTES`, `ACCESSED`, `VISIT_DATE`, título e `PARENT_VIRTUAL_ID`. O ID original do registro é usado para consulta/modelo, mas não é copiado nesse bloco para um metadado de identidade. Logo o nosso ID de evento precisa incluir a fonte e uma chave do registro obtida na extração, não o título sequencial `Chrome History Entry N`.

Não existe nesta camada um único `WebAccount`, `Cookie`, `BrowserSession` ou `BrowserProfile` universal. Esses conceitos podem ser criados no schema, mas precisam ser marcados como generalizações nossas. Uma mesma URL visitada, favoritada, baixada e cacheada exige eventos/relações distintos.

### 2.3 Fixtures e verificações já presentes

[ChromeSqliteParserTest][test-chrome] usa `test_historyChrome`; [FirefoxSqliteParserTest][test-firefox] usa `test_places.sqlite`; [SafariPlistParserTest][test-safari] usa `test_history.plist`; [EdgeWebCacheParserTest][test-edge] usa `test_historyEdge`; [FirefoxSavedSessionParserTest][test-session] usa `test_sessionstore.jsonlz4`. Esses testes fornecem entradas concretas e expectativas existentes; não foram executados nesta auditoria estática.

## 3. Windows: eventos, atividade, Registro, atalhos e NTFS

### 3.1 EventTranscript.db

[EventTranscriptParser][eventtranscript] lê SQLite e produz seis grupos, cada um com relatório e registros opcionais. O próprio código constrói o contrato de metadados em [getHistoryEntryMetadata e métodos seguintes][event-output]. Há beans diferentes para cada família:

| Modelo real | Campos específicos, além de timestamps/localTime/timezone quando presentes | Metadados individuais efetivamente escritos |
| --- | --- | --- |
| [BrowserHistoryEntry][event-browser] | `userSID`, `correlationGuid`, `tagNames:String[]`, `eventNames:String[]`, `referUrl`, `url`, `pageTitles:String[]`, `appName`, `JSONPayload` | Título combinado; `ACCESSED`, `VISIT_DATE`, URL, `referUrl`, múltiplos `eventName`, `originalPayload`. SID, app e correlation GUID não são copiados individualmente nesse método. |
| [InventoryAppsEntry][event-inventory] | `tagName`, `eventName`, `type`, `name`, `packageFullName`, `version`, `publisher`, `rootDirPath`, `hidden`, `installDate`, `source`, `OSVersionAtInstallTime`, `userSID`, `userID`, `JSONPayload` | Título, `SOURCE_PATH`, timestamp de chave dinâmica, `installDate`, `version`, `publisher`, `eventName`, `originalPayload`. |
| [AppInteractivityEntry][event-interactivity] | `app`, `tagName`, `eventName`, `aggregationStartTime`, `aggregationDuration`, `appVersionDate`, `PEHeaderChecksum`, `type`, `windowSize`, `mouseInputSec`, `inFocusDuration`, `userActiveDuration`, `sinceFirstInteractivityMS`, `userOrDisplayActiveDuration`, `focusLostCount`, `programID`, `userID`, `userSID`, `JSONPayload` | Título, timestamp dinâmico, `eventName`, `aggregationDuration`, `userActiveDuration`, `userOrDisplayActiveDuration`, `inFocusDurationMS`, `programID`, `userID`, `userSID`, `originalPayload`. |
| [DevicesEntry][event-devices] | `model`, `tagName`, `eventName`, `provider`, `manufacturer`, `enumerator`, `instanceId`, `installDate`, `firstInstallDate`, `userSID`, `userId`, `JSONPayload` | Título/modelo, timestamp dinâmico, `instanceId`, `installDate`, `firstInstallDate`, `manufacturer`, `provider`, `eventName`, `enumerator`, `userSID`, `originalPayload`. |
| [CensusEntry][event-census] | `eventName`, `tagName`, `dataJSON`, `userID`, `userSID`, `JSONPayload` | Timestamp dinâmico, `eventName`, `jsonData`, `originalPayload`. |
| [NetworkingEntry][event-network] | `UTCTimestamp`, `eventName`, `seq`, `eventSource`, `eventReason`, `dataJSON`, `JSONPayload` | Timestamp dinâmico, `seq`, `eventName`, `eventSource`, `eventReason`, `originalPayload`. `dataJSON` fica disponível no modelo, não como campo individual nesse método. |

Cada bean conserva também a representação textual de certos timestamps (`timestampStr`, `installDateStr`, etc.). Durações e flags são em grande parte `String`; não assumir duração ISO 8601 nem booleano validado. Os MIME dos relatórios/subitens seguem `application/x-event-transcript-{history,inventory-app,app-interactivity,devices,census,networking}` e sufixo `-registry` para registros. IDs virtuais `0…5` conectam os registros aos seus relatórios.

A chave temporal é gerada por `getEventName`: `<eventName>Event` registrada como `Date`, ou `TranscriptDBEvent`. Portanto o vocabulário de propriedades indexadas é aberto e dependente dos dados. Para o grafo, convém normalizar `Event → eventType` + `Event → timestamp`, preservando `rawMetadataKey` e `originalPayload`. Relações sustentadas pelos beans: evento de inventário `→ SoftwarePackage`; interação `→ Program`/`UserIdentifier`; instalação `→ DeviceInstance`; navegação `→ URL`. Essas relações ainda não são resoluções de identidade.

Rastreio de entrada concreta: [EventTranscriptParserTest][test-event], fixture `test_EventTranscript.db`.

### 3.2 EVTX

[EvtxParser][evtx] reconhece `application/x-elf-file` e usa `application/x-elf-record` para saídas, apesar da sigla ELF no MIME. São tipos do Windows Event Log neste contexto, não o executável ELF Unix.

O modelo binário é `EvtxFile → EvtxChunk → EvtxRecord → EvtxBinXml`, com `EvtxElement`, atributos, valores, fragmentos XML e templates. [EvtxRecord][evtx-record] conserva `id`, `writtenTime`, `size` e a árvore BinXML e expõe getters para provider, GUID, event ID, record ID, data/hora e event data. SID/GUID têm representações auxiliares próprias em `evtx.windows`. Essas classes de decodificação não devem virar automaticamente tipos de domínio forense no grafo.

A [emissão real][evtx-output] cria pasta por provider e **grupos de registros**. A inicialização da classe usa `maxEventPerItem=50`, mas o [ParserConfig padrão][config-evtx] sobrescreve para **100** e agrupa também por EventID e Computer. `groupBy` sempre começa por `Event/System/Provider@Name` e pode receber caminhos extras. Cada grupo concatena XML, escreve `WinEvt:recordCount`, sequência `WinEvt:eventRecordID`, `WinEvt:ProviderGUID`, timestamps em `WinEvt:<provider>:<eventId>` e propriedades de EventData em `WinEvt:<nome>`. `PARENT_VIRTUAL_ID` liga o grupo à pasta do provider.

Consequência: um documento IPED pode conter até dezenas de eventos. Arrays de datas, IDs e valores não são uma tabela relacional que assegure associação posicional entre todas as propriedades. O schema deve prever `EventRecord` com provider, eventId, recordId, writtenTime, payload e fonte; reconstruí-lo por `EvtxRecord`/XML, sem criar um evento único a partir do grupo achatado. Rastreio de teste: [EvtxParserTest][test-evtx], `test_evtxLog.evtx`.

### 3.3 Windows Timeline

[WinXTimelineParser][timeline] identifica `ActivitiesCache.db` por tabelas `Activity`, `Activity_PackageId`, `ActivityOperation` (layout Windows 10 v1803+); layouts antigos seguem para SQLite genérico. Emite relatório e, quando habilitado, `application/x-win10-timeline-registry`.

[TimelineEntry][timeline-model] declara os seguintes campos, todos `String`: `etag`, `order`, `application`, `displayName`, `fileOpened`, `fullPath`, `content_url`, `info`, `appActivityId`, `payload_Timezone`, `activity_type`, `group`, `synced`, `platform`, `tileStatus`, `wasRemoved`, `uploadQueue`, `isLocalOnly`, `app_Uri`, `priority`, `activeDuration`, `calculatedDuration`, `startTime`, `lastModified`, `lastModifiedOnClient`, `endTime`, `createdInCloud`, `expiresIndays`, `expirationOnPackageID`, `expiration`, `tag`, `matchID`, `deviceID`, `packageIdHash`, `id`, `clipboardTextBase64`, `groupAppActivityId`, `enterpriseId`, `parentActivityId`, `originalPayload`.

[getEntryMetadata][timeline-output] copia esse conjunto para metadados, com `payload_Timezone → payload_OriginalTimezone`, e converte `startTime`/`lastModified` para criação/modificação Tika. Relações candidatas: atividade `→ application`, `→ deviceID`, `→ content_url`/`fullPath`, `→ parentActivityId`, `→ groupAppActivityId`. `clipboardTextBase64` é uma representação do conteúdo; não é uma classe `Clipboard` produzida separadamente. Fixture: [WinXTimelineParserTest][test-timeline].

### 3.4 Registro do Windows

Há dois caminhos distintos:

- [RegRipperParser][regripper] executa ferramenta externa e converte resultados em relatórios. É a implementação explicitamente registrada no ParserConfig padrão.
- [RegistryParser][registry] implementa leitura nativa por [RegistryFile][registry-file], `HiveCell`, `HiveBin`, `CellContent`, `DataCell`, `BigData`, `IndexRoot`, `SubKeysList`, [KeyNode][reg-key] e [KeyValue][reg-value]. Sua existência no código não significa ativação no arquivo padrão inspecionado.

`KeyNode` expõe nome, offset do pai, quantidade/offsets de subchaves, quantidade/coleção de valores e last-written FILETIME/Date. `KeyValue` expõe nome, tipo numérico, dados binários e conversões para int, string, datas; pode armazenar dados inline ou apontar para outras células. Tipos constantes: `REG_NONE`, `REG_SZ`, `REG_EXPAND_SZ`, `REG_BINARY`, `REG_DWORD`, `REG_DWORD_BIGENDIAN`, `REG_LINK`, `REG_MULTI_SZ`, `REG_RESOURCE_LIST`, `REG_FULL_RESOURCE_DESCRIPTOR`, `REG_RESOURCE_REQUIREMENTS_LIST`, `REG_QWORD` ([definição][reg-value]).

O parser nativo despacha caminhos por `RegistryKeyParserManager` e padrões configurados. Implementações especializadas: [HtmlKeyParser][reg-html], [MRUKeyParser][reg-mru], [UserAssistKeyParser][reg-userassist], [AresKeyParser][reg-ares], [CertificateKeyParser][reg-cert]. O HTML genérico emite subitem com last-written, título, decodedData, indicação de filhos e relação `EmbeddedParent`; MRU/UserAssist interpretam dados de valor; certificado de Registro gera subitem X.509.

A recursão nativa limita-se a caminhos registrados/que tenham descendentes registrados; não afirmar exportação completa de todas as chaves de todos os hives. `SystemRegistries` também conserva hives em contexto para outros componentes; `RegistryParser` usa `SYSTEM/.../TimeZoneInformation` para inferir fuso do caso. Para o schema, separar `RegistryHive`, `RegistryKey`, `RegistryValue`, `ExecutionArtifact`/`MRUArtifact` e `Certificate`. Data last-written da chave é observação da chave, não hora garantida de cada valor/execução. Fixtures: [RegistryParserTest][test-registry] e [RegRipperParserTest][test-regripper].

### 3.5 LNK e Jump Lists

[LNKParser][lnk-decoder] é o decodificador binário; [LNKShortcutParser][lnk] é o parser Tika que apresenta o resultado. O modelo existe como composição:

| Classe | Campos/papéis reais |
| --- | --- |
| [LNKShortcut][lnk-model] | Flags de dados/atributos, target ID list, criação/acesso/modificação, tamanho, índice de ícone, showWindow, hotKey, headerSize, description, relativePath, workingDir, commandLineArgs, iconLocation, `linkLocation`, `linkTracker`. |
| [LNKLinkLocation][lnk-location] | Volume label, local/common path ANSI/Unicode, serial do drive, net share/device ANSI/Unicode, location/network flags, provider type, drive type. |
| [LNKLinkTracker][lnk-tracker] | `machineId`, `droidVolumeId`, `droidFileId`, `birthDroidVolumeId`, `birthDroidFileId`. |
| [LNKShellItem][lnk-shell] | `name`, `type`, lista de valores, `fileEntry`, `networkLocation`, indicador `unparsed`. |
| [LNKShellItemFileEntry][lnk-file] | Tamanho, datas, flags, primary/secondary/localized names, shell GUID, NTFS reference, índice/sequência MFT, extension signatures. |
| [LNKShellItemNetwork][lnk-network] | `typeClass`, flags, `Location`, `Description`, `Comments`. |

Os [enums FileAttributeFlags/DataFlags][lnk-flags] preservam bitmasks. Incluem `READONLY/HIDDEN/SYSTEM/DIRECTORY/ARCHIVE/.../ENCRYPTED/VIRTUAL` e `HasTargetIDList`, `HasLinkInfo`, `HasName`, `HasRelativePath`, `HasWorkingDir`, `HasArguments`, `HasIconLocation`, `IsUnicode`, `RunAsUser`, `EnableTargetMetadata`, `AllowLinkToLink`, entre outros. O código é a lista normativa completa; o catálogo deve preservar valor bruto e conjunto de flags decodificadas. Os subobjetos do LNK são apresentados em HTML; não assumir nó indexado independente para cada shell item.

O [setMetadata do parser][lnk-output] efetivamente escreve `lnk:created`, `lnk:modified`, `lnk:accessed`, `description`, `workingDir`, `cmdLineArgs`, `targetSize`, `targetAttributes`, `linkAttributes`, `localPath`, `commonPath`, `volumeLabel`, `networkShare`, `networkDeviceName`, `driveType`, `driveSerial`, `fullLocalPath` (todos com prefixo `lnk:`). A [resolução de alvo][lnk-reference] usa sucessivamente MFT, relative path e full local path, ignora network shares e depende de `IItemSearcher`. Quando encontra alvo, marca `lnk:targetReferenced`, `lnk:targetReferenceStrategy` (`MFT`, `RelativePath`, `FullLocalPath`), consulta `LINKED_ITEMS` por `TRACK_ID`, e registra divergências em `lnk:targetDifferentMetadata` para criação/modificação/tamanho/nome. Assim `Shortcut → TargetMatchAssertion → EvidenceItem` pode conservar estratégia e divergências, em vez de tratar path bruto como identidade absoluta.

[JumpListTask][jumplist] é **task de enriquecimento**, não o parser binário do DestList. Para itens `x-automaticdestinations-entry`/`x-customdestinations-entry`, deriva AppID do nome do contêiner, adiciona `jumpList:appID`, `jumpList:appName` quando resolvível e `LINKED_ITEMS` consultando `jumpList:ids`. Para executáveis ativos, não carved e não subitem, calcula AppIDs e grava `jumpList:ids`. Assim há suporte explícito para relação entrada de Jump List `→ aplicação/executável`; não pressupor que toda combinação nome/AppID seja uma identificação inequívoca do software. Fixtures LNK: [LNKShortcutParserTest][test-lnk] e testes de referência/streaming no mesmo pacote.

### 3.6 USN Journal

[UsnJrnlParser][usn] trata `$UsnJrnl:$J`, MIME `application/x-usnjournal-$J`. [UsnJrnlEntry][usn-model] tem `offset:long`, `tam:int`, major/minor version, MFT reference e parent reference (`byte[]`), `USN:long`, `fileTime:Date`, `reasonFlag:long`, `sourceInformation:long`, `securityId:long`, `fileAttributes:long`, tamanho/offset do nome, `fileName`, `fullPath`.

Não há enum Java para razões: são mapas de bits para `DATA_OVERWRITE`, `DATA_EXTEND`, `DATA_TRUNCATION`, variantes `NAMED_DATA_*`, `FILE_CREATE`, `FILE_DELETE`, `EXTENDED_ATTRIBUTE_CHANGE`, `SECURITY_CHANGE`, `RENAME_OLD_NAME`, `RENAME_NEW_NAME`, `INDEXABLE_CHANGE`, `BASIC_INFO_CHANGE`, `HARD_LINK_CHANGE`, `COMPRESSION_CHANGE`, `ENCRYPTION_CHANGE`, `OBJECT_ID_CHANGE`, `REPARSE_POINT_CHANGE`, `STREAM_CHANGE`, `CLOSE` ([mapas][usn-flags]). Atributos NTFS também são mapas; preservar inclusive grafias do código como `OFFILINE_STORAGE`.

Saídas: HTML/CSV (`x-usnjournal-report-html/csv`) e registros opcionais `x-usnjournal-registry`. [Bloco de emissão][usn-output] escreve offset, nome, caminho, USN, razões, MFT ref, parent MFT ref, atributos, sourceInformation e securityId e cria timestamp por razão em `usnJrnl:<reason>`; os nomes exatos vêm de `ReportGenerator.cols`. A configuração padrão define `extractEntries=false`, portanto relatório presente não assegura documento individual por entrada. Relação forte de origem: registro `→ volume/fonte + MFT ref`, `→ parent MFT ref`; correlação de old/new rename exige USN/contexto, não mera igualdade de nome. Fixture: [UsnJrnlParserTest][test-usn], `test_UsnJrnl.bin`.

## 4. Google Drive e bancos locais de sincronização

[GDriveMainParser][gdrive-main] despacha `application/x-gdrive-cloud-graph`, `x-gdrive-snapshot`, `x-gdrive-account-info`. São artefatos locais SQLite do cliente Google Drive; não uma API de Google Drive nem cobertura de todo serviço de nuvem.

| Modelo real | Conjunto de campos | Saída e relações |
| --- | --- | --- |
| [CloudGraphEntry][cloud-entry] | Todos `String`: `parent`, `filename`, `size`, `md5`, `doc_type`, `shared`, `modified`, `version`, `acl_role`, `download_restricted`, `photos_storage_policy`, `down_sample_status`, `doc_id`, `parent_doc_id`. | [GDriveCloudGraphParser][cloud-parser] escreve tabela e subitem opcional `x-gdrive-cloud-graph-registry`. IDs `doc_id`/`parent_doc_id` sustentam hierarquia; nome de pai sozinho não é ID. |
| [SnapshotEntry][snapshot-entry] | Todos `String`: `aclRole`, `docType`, `parent`, `filename`, `md5`, `modified`, `cloudSize`, `originalSize`, `removed`, `shared`, `isFolder`, `localParent`, `localFilename`, `localSize`, `localMd5`, `localModified`, `md5Check`, `cloudLocalDatesCheck`, `volume`, `childVolume`, `parentVolume`. | [GDriveSnapshotParser][snapshot-parser] escreve tabela e subitem opcional `x-gdrive-snapshot-registry`, contendo lados cloud/local e comparação. |

[CloudGraph getEntryMetadata][cloud-output] escreve `parent`, `filename`, `size_bytes`, `md5_hash`, `doc_type`, `is_shared`, `version`, `acl_role`, `download_restricted`, `photos_storage_policy`, `down_sample_status`, `doc_id`, `parent_doc_id`; `modified` vira `TikaCoreProperties.MODIFIED`. [Snapshot getEntryMetadata][snapshot-output] usa `cloud_size`, `original_size`, `removed`, `is_folder`, `local_parent`, `local_filename`, `local_size`, `local_md5`, `local_modified`, `md5_check`, `cloud_local_dates_check`, `volume`, `child_volume`, `parent_volume`, além dos comuns.

Ambos podem consultar hashsets e associar metadados de hit; se compartilhado, escrevem `SHARED_HASHES` (Snapshot usa MD5 local quando não há cloud). Isso indica um estado observado no banco de sincronização, não acesso público confirmado nem transferência comprovada. `acl_role` é papel, não lista completa de sujeitos da ACL. Modelo de grafo sugerido: `CloudObject`, `LocalReplica`, `SyncObservation`, `ShareStateObservation`, `ContentDigest`; relacionar cloud/local preservando flags de comparação. As classes usam strings para tamanho/flags e não criam automaticamente nós `Account`, `ACLPrincipal` e `SyncEvent` separados.

Fixtures: [GDriveCloudGraphParserTest][test-cloud], [GDriveSnapshotParserTest][test-snapshot], [GDriveMainParserTest][test-gdrive].

## 5. Bancos de dados e estruturas tabulares

### 5.1 SQLite/JDBC

[SQLite3Parser][sqlite] é o ponto Tika, condicionado à disponibilidade de `org.sqlite.JDBC`. Delega para [SQLite3DBParser][sqlite-db], que é **interno**, retorna `null` de supported types e não deve ser registrado diretamente como parser. A classe copia o banco para temporário e procura arquivos `-wal`/`-journal` relacionados pelo caminho no índice, priorizando mesmo estado deleted. Isso é dependência de leitura; o código não emite uma aresta semântica de journal para cada registro.

[AbstractDBParser][db] itera tabelas, adiciona `Database.TABLE_NAME` ao pai e gera subitens HTML `application/x-database-table` com nome da tabela, column count, row count e `DECODED_DATA`. [JDBCTableReader][db-reader] lê `ResultSetMetaData` e as células via tipos JDBC (`BLOB`, `CLOB`, boolean, date, timestamp, integer, float etc.); blobs podem virar subitens. [SQLite3TableReader][sqlite-reader] especializa interpretação e datas heurísticas; o nome `hasDateGuessed()` distingue data inferida de tipo nativo. Esse fluxo não emite um documento por row, nem reconstrói automaticamente foreign keys como relações do grafo.

Recuperação está em [SQLiteUndelete][sqlite-undelete] e [SQLiteUndeleteTable][sqlite-undelete-table]: arquivo DB, WAL, rollback journal, `recoverOnlyDeletedRecords`, tabelas/linhas `SqliteRow`, colunas e validadores `SQLiteRecordValidator`. É infraestrutura usada por parsers especializados, não promessa de recuperação de todos os registros de todo SQLite. O schema deve distinguir `Database`, `Table`, `Column`, `RowObservation`, `CellValue`, `EmbeddedBlob`, com `recovered/deleted`, proveniência de página/registro quando disponível e método de interpretação temporal. A emissão HTML genérica é evidência insuficiente para inventar entidades de domínio com base no nome da tabela.

### 5.2 Outros formatos

| Parser | Implementação e saída efetiva | Implicações para o grafo |
| --- | --- | --- |
| [EDBParser][edb] | Executa `esedbexport`; converte tabelas TSV para HTML e extrai valores hexadecimais longos como binários; tipo `application/x-edb`, com tratamento específico de tabelas WebCache. | Tabela, coluna, linha e blob são estruturas físicas; parsers Edge/Win10Mail acrescentam semântica própria. Não generalizar o resultado como `Event` ou `Message`. |
| [MSAccessParser][access] | Jackcess: propriedades do banco, leitura de tabelas e células, OLE/byte arrays como embutidos. `application/x-msaccess`. | Conteúdo relacional é apresentado; não há modelo universal `AccessRecord` com entidades/relacionamentos exportados. |
| [XBaseParser][dbf] | `DBFReader` de `java-dbf`; cabeçalhos e records escritos como texto tabulado. `application/x-dbf`. | `DBFField`/header/records são o contrato de formato, sem subitem individual por linha neste parser. |

Fixtures: [SQLite3ParserTest][test-sqlite], [EDBParserTest][test-edb] (`test_EntClientDb.edb`), [MSAccessParserTest][test-access], [XBaseParserTest][test-dbf].

## 6. Redes P2P e compartilhamento

Hash de conteúdo, referência de arquivo no histórico P2P, estado de compartilhamento, quantidade transferida e arquivo encontrado no caso representam observações diferentes. A abstração candidata `P2PFileObservation` pode unificar conceitos, mantendo protocolo/cliente, tipo de artefato, algoritmo do hash e origem. `foundInCase`/hits em hashset são enriquecimentos calculados durante processamento, não atributos intrínsecos do arquivo remoto.

### 6.1 Ares

[AresParser][ares] trata `ShareH.dat`/`ShareL.dat` (`x-ares-galaxy`), usa [AresDecoder][ares-decoder] e [AresEntry][ares-entry]. Campos do bean: strings `hash`, `title`, `artist`, `album`, `category`, `year`, `language`, `url`, `comment`, `path`, `vdInfo`, `hashOfPHash`, `mimeType`; `fileSize:long`, `date:Date`, `shared:boolean`, `corrupted:boolean`, `foundInHashDB`, `foundInCase:boolean`.

Emite relatório, contagem `P2P_REGISTRY_COUNT`, `SHARED_HASHES` quando cabível, resultado de lookup e, se `extractEntries`, subitens `application/x-ares-galaxy-entry` por [BeanMetadataExtraction][bean]. O prefixo é `p2p:`; mappings/exclusões do parser definem quais propriedades viram metadados. O padrão de configuração ativa essa opção, embora o booleano inicial da classe seja false. Relações: registro `→ SHA-1`, `→ arquivo local encontrado`, `→ URL`, estado shared. Fixture: [AresParserTest][test-ares].

### 6.2 eMule/eDonkey

| Classe/parser | Modelo e campos/saídas |
| --- | --- |
| [KnownMetParser][knownmet] + [KnownMetEntry][known-entry] | `known.met`, `application/x-emule`; bean com `hash`, `name`, `fileType`, `partName`, `lastModified`, `lastPublishedKad`, `lastShared`, `fileSize`, `bytesTransfered`, `totalRequests`, `acceptedRequests`, `foundInHashDB`, `foundInCase`. Relatório + subitens `x-emule-known-met-entry` via BeanMetadataExtraction quando habilitado; contagens, hashes compartilhados e vínculos. |
| [PartMetParser][partmet] | `.part.met`, `x-emule-part-met`; reutiliza `KnownMetEntry`, emite observação de download parcial e subitem opcional `x-emule-part-met-entry`. Estado parcial não equivale a download completo. |
| [PreferencesDatParser][emule-preferences] | `preferences.dat`, `x-emule-preferences-dat`; apresenta versão/user hash. Identificador do cliente não é pessoa nem hash de conteúdo. |
| [EmuleCollectionParser][emule-collection] | Coleção binária/ED2K URL, `x-emule-collection`; `ECollection`/`ECollectionFile` abstraem coleções e arquivos; implementações `EmuleCollection`, `ED2KURLCollection` e suas entradas; nomes, tamanhos, hashes e autor quando presentes; links para itens por hash. |

Relações candidatas: `Collection → contains → FileReference`; `PeerClientIdentifier → observedIn → PreferencesArtifact`; `FileObservation → transfer statistics`. O algoritmo eDonkey deve acompanhar o valor; igualdade textual entre MD5 e ED2K não cria identidade de digest. Fixtures: [KnownMetParserTest][test-knownmet], [PartMetParserTest][test-partmet].

### 6.3 BitTorrent e Transmission

| Parser | Conteúdo e emissão |
| --- | --- |
| [TorrentFileParser][torrent] | `application/x-bittorrent`; `BencodedDict` lê dicionário, `TorrentInfo` interno agrega name, infoHash, announce, comment, createdBy, creationDate, pieceLength, numPieces e pieces; arquivos incluem caminho/tamanho e hashes opcionais. HTML + `p2p:torrentInfoHash`, `p2p:torrentCreationDate`, `p2p:torrentFilesFoundInCase`; `LINKED_ITEMS` por hash/arquivos resolvidos. |
| [BitTorrentResumeDatParser][bt-resume] | `x-bittorrent-resume-dat`; entradas bencoded, caminho/nome, estados/estatísticas/tempos, vínculos para torrent e arquivos, hashes compartilhados, contagem e flag `incompleteTorrent` quando aplicável. |
| [BitTorrentResumeDatEntryParser][bt-entry] | `x-bittorrent-resume-dat-entry`; representa uma entrada e estabelece os mesmos vínculos por buscas no caso. Não confundir com um peer observado. |
| [BitTorrentGenericDatParser][bt-generic] | Configurações `.dat`, dicionário bencoded em apresentação textual; algumas chaves de tempo têm conversão segundos/FILETIME. Não há classe de domínio estável para cada chave. |
| [TransmissionResumeParser][transmission] | `x-transmission-resume`; resume bencoded de Transmission, inclui caminho/tempos/estatísticas e vínculos a torrent/arquivos, hashes compartilhados quando aplicável. |

`TorrentInfo` é classe interna privada, não API pública de ontologia. A correspondência com arquivos do caso pode verificar hashes de peças e offset, além de hashes explícitos; tem limites de tamanho/número de candidatos no código. `infoHash` identifica o dicionário `info`, não o conteúdo de um único arquivo do torrent. Modelo sugerido: `TorrentDescriptor → contains → TorrentFileReference`, `TorrentDescriptor → tracker`, `ResumeObservation → TorrentDescriptor`, `FileMatchAssertion` com método/hash/peças e fonte. Esses parsers não exportam automaticamente uma topologia completa de peers/swarm. Fixtures: [TorrentFileParserTest][test-torrent], [BitTorrentResumeDatParserTest][test-bt-resume].

### 6.4 Shareaza

[ShareazaLibraryDatParser][shareaza-library] lê `Library.dat`, [ShareazaDownloadParser][shareaza-download] lê `.sd`, [ShareazaSearchesDatParser][shareaza-search] lê `Searches.dat`. São estruturas MFC próprias, decodificadas por `MFCParser`/`ShareazaEntity`; não SQLite.

| Modelo real | Propriedades e relações internas |
| --- | --- |
| [Library][shareaza-model] | `version`, maps, `indexToFile`, `folders`, `history`. Contém árvore de biblioteca. |
| [LibraryFolder][shareaza-folder] / [LibraryFolders][shareaza-folders] | Pastas/arquivos, path, shared, expanded, nFiles/nVolume, parentFolder, mapa por índice; raiz também contém album root. |
| [AlbumFolder][shareaza-album] | XML metadata, subálbuns, `albumFileIndexes`, schemaUri, collSha1, guid, name, expanded, autoDelete, bestView; associação com arquivos por índice. |
| [LibraryFile][shareaza-file] | name/index/size/time/shared; virtualSize/virtualBase; sha1/tiger/md5/ed2k/bth; verify/uri; metadataAuto/metadataTime/rating/comments/shareTags/metadataModified; hitsTotal/uploadsTotal/cachedPreview/bogus; parentFolder/sharedSources; estado de lookup e foundInCase. |
| [SharedSource][shareaza-source] | URL, time e URI parseada. Fonte compartilhada é diferente de arquivo. |
| [QuerySearch][shareaza-query] | guid, sSearch, sha1/tiger/ed2k/bth/md5, uri, XML, wantURL/wantDN/wantXML/wantCOM/wantPFS, minSize/maxSize. |
| [ManagedSearch][shareaza-managed] | allowG2/allowG1/allowED2K/allowDC, priority, active, receive, querySearch. |
| [QueryHit][shareaza-hit] | searchId/protocolId/clientId/address/port/speed/sSpeed/sCode; push/busy/stable/measured/upslots/upqueue/chat/browsehost; hashes, url/name/index/size/hitSources/partial/preview/sPreview/collection/schemaURI/XML; rating/comments/matched/exactMatch/bogus/download/nick. |
| [MatchFile][shareaza-match] / [MatchList][shareaza-matchlist] | Arquivo agregado por hashes/tamanho; estados busy/push/stable/existing/download/onevalid, preview/speed/total e hits; lista com filtros, regex, min/max size, sources, ordenação e arquivo(s). |

`Searches → SearchWnd → ManagedSearch` e `BaseMatchSearch → MatchList → MatchFile → QueryHit` são estruturas reais de busca/apresentação. `LibraryHistory` registra recentes e último torrent seeded; `LibraryMaps`/`LibraryDictionary` são estruturas auxiliares de índices, não fatos de atividade equivalentes a uma transferência.

Biblioteca: HTML e subitens `x-shareaza-library-dat-entry` via BeanMetadataExtraction, mesclando coleções de pastas/arquivos, omitindo backlinks/`sharedSources` e alguns resultados de hash para evitar ciclos/ruído. O [mapping explícito][shareaza-mapping] cria links por SHA-1, hashes shared e relação álbum/índice por consulta. O shared tem três estados (`true`, `false`, `unknown`) e pode ser inferido por uploads/pasta; preservar estado bruto e método de inferência.

Download: escreve `p2p:` com hashes, tamanho, downloaded total, estado shared e vínculos, e pode extrair torrent embutido. Searches: texto estruturado do grafo MFC, sem subitem para cada `QueryHit`. Logo não equiparar a classe QueryHit a documento já indexado por peer. Relações candidatas: busca `→ QueryHit`, hit `→ peer endpoint`, hit `→ FileReference`, biblioteca `→ álbum → arquivo`, download `→ torrent`. Fixtures: [ShareazaLibraryDatParserTest][test-shareaza-library], [ShareazaDownloadParserTest][test-shareaza-download], [ShareazaSearchesDatParserTest][test-shareaza-search].

## 7. Contêineres e APK

| Implementação | Contrato e dados de saída |
| --- | --- |
| [PackageParser][package] | ZIP/JAR/AR/CPIO/DUMP/TAR/7z/ARJ e variantes declaradas em `SUPPORTED_TYPES`; extrai entries como subitens. Nome/caminho, tamanho, timestamps quando disponíveis, estado de diretório e IDs virtuais preservam a árvore do contêiner. Não inferir autoria ou domínio semântico pela presença no ZIP. |
| [RARParser][rar] | `x-rar-compressed`, extração de entries e metadados de nome/tamanho/datas/atributos quando disponíveis pela biblioteca. Sua presença no código é distinta de seleção no ParserConfig: o padrão inspecionado registra SevenZipParser para RAR. |
| [SevenZipParser][sevenzip] | SevenZipJBinding; formatos efetivos são definidos por supportedTypes/biblioteca, incluindo ISO/UDF. Há constantes/comentários para formatos desabilitados; uma linha comentada não é suporte habilitado. |
| [LZFSEParser][lzfse] | `application/x-lzfse`, descompressão em subitem; mantém relação contêiner/componente, sem domínio próprio do payload. |
| [APKParser][apk] | `vnd.android.package-archive`, `CustomApkFile` e modelos de biblioteca `ApkMeta`, `ApkSigner`, `ApkV2Signer`, `CertificateMeta`, `UseFeature`, `Icon`. HTML com nome/label, packageName, versionName, compileSdkVersion, certificados de assinatura, features, permissões e manifest XML; certificados X.509 viram subitens. |

No APK, package/version/permissions/features são escritos no relatório, não em uma família de metadados `apk:*` no método inspecionado. A lista de permissões do manifest registra solicitações declaradas, não permissões efetivamente concedidas em um dispositivo; pacote APK não prova instalação. Modelo candidato: `ApplicationPackage → declares → Permission/Feature`, `→ signedBy → Certificate`, `→ contains → Manifest`; separar `InstalledApplicationObservation`, que deriva de artefatos de instalação.

Fixtures: [PackageParserTest][test-package], [RARParserTest][test-rar], [SevenZipParserTest][test-sevenzip]. Os testes de cada biblioteca/arquivo mostram limites reais de extração; não se executou build para validar dependências nativas nesta auditoria.

## 8. Documentos, plist, imagens, áudio e vídeo

### 8.1 Tipos nativos versus delegação ao Tika

O [ParserConfig][config-tika] registra parsers **Apache Tika** para texto/CSV, HTML, Office/OOXML, OneNote, RTF, OpenDocument, EPUB, iWork, XML especializado, MP3, MP4, áudio/MIDI e outros formatos. Eles não são classes de domínio criadas no repositório IPED. O catálogo de schema deve registrar uma camada `TikaMetadataObservation`/`EmbeddedDocument` e apontar para configuração + versão de dependência antes de declarar classes semânticas de página, planilha, slide ou autor como contratos nativos IPED.

| Implementação local | Extração real e limite |
| --- | --- |
| [PDFTextParser][pdf] | Usa PDFBox/Tika; texto, criação/modificação, título/assunto/criadores/creator tool/keywords, character count, OCR condicional e thumbnail. Flags para OCR, ordenação de caracteres e imagens inline afetam a saída. Não cria um nó de domínio por parágrafo, pessoa ou página. |
| [GenericOLEParser][ole] | Percorre diretórios/streams OLE e propriedades (`property_<id>`), emite streams como embutidos; fallback físico para formato sem parser semântico próprio. |
| [XMLParser][xml] | Texto/XML por SAX e detecção de encoding; não transforma todo XML em ontologia específica do vocabulário encontrado. |
| [PListParser][plist] / [NSKeyedArchiverParser][nskeyed] | Parse de plist e NSKeyedArchiver por objetos de biblioteca/árvore; saída de conteúdo serializado/HTML. Ausência de parser especializado significa ausência de contrato de domínio uniforme para todas as chaves. |
| [OCRParser][ocr] | Tesseract e conversões para imagem; texto reconhecido e cache/contagem/condições de execução. OCR é derivação textual com método/qualidade próprios, não conteúdo textual original do documento. |
| [TiffPageParser][tiff] | `image/tiff`, número de páginas `tiff:NumPages`, complemento de `exif:PageCount`; não um modelo Java completo de página/EXIF. |
| [FLVParserWrapper][flv] | Wrapper sobre parser Tika FLV para tratamento local. |
| [EmptyVideoParser][emptyvideo] | Fallback para tipos de vídeo sem parser; a presença desse parser não significa extração semântica de cenas, pessoas ou trilhas. |
| [MP4Detector][mp4] | Detector de tipo, não parser de entidade de vídeo. |
| [MultipleParser][multiple] | Compõe parsers e mescla metadados; imagens podem passar por OCR + parser Tika, executáveis por Tika + RawStringParser. Um único item pode ter várias origens de metadados. |

Para documentos/mídia, separar o **arquivo**, a **manifestação textual extraída**, as **observações de metadados** (autor declarado, tags, dimensões, duração, EXIF) e as **derivações** (OCR, transcript, thumbnail, frames). O núcleo das tasks de mídia acrescenta campos além do parser; não atribuir todo enriquecimento ao parser do formato. Autor metadata é string declarada pelo arquivo e não vínculo confirmado com pessoa do caso.

Fixtures: [PDFTextParserTest][test-pdf], [TiffPageParserTest][test-tiff], [FLVParserWrapperTest][test-flv]. Os metadados de formatos Tika precisam ser derivados da dependência e de saídas verificadas, pois não há fonte dessas classes externas inteiramente neste clone.

### 8.2 Geodados

[GeofileParser][geo] pertence a `iped-geo`, usa GeoTools `SimpleFeature` e JTS `Geometry/Point/Coordinate`. Suporta no conjunto retornado `application/gpx` e `application/vnd.google-earth.kml+xml`; existe constante `JSON_GOOGLE_MIME`, mas sua presença não adiciona esse tipo a `SUPPORTED_TYPES`.

[Folder][geo-folder] tem `features:List<Object>`, `name`, `isTrack`; as features podem conter outras pastas ou `SimpleFeature`. Factories KML/GPX constroem essas estruturas. Parser emite pastas/feições como subitens com IDs virtuais, timestamps herdados/feature timestamp, título e conteúdo de apresentação. `geo:isTrack` indica trilha; `geo:featureString` carrega GeoJSON da feature ou conjunto de features.

Para geometria não pontual, calcula centróide para a localização de exibição e conserva feature serializada. Escreve `ExtraProperties.LOCATIONS` como `lat;lon` somente se latitude e longitude não forem zero; isso exclui pontos válidos no equador/meridiano nesse bloco. Altitude pode ir a metadado específico Tika. O schema deve preservar geometria original, CRS quando conhecido, ordem/eixo, ponto de exibição e método `centroid`; não reduzir polilinha/polígono a localização única. Não há bean universal de endereço postal nessa família.

Relações candidatas: arquivo geográfico `→ contains → Folder/Feature`; track `→ ordered features`; feature `→ geometry`, `→ timestamp`. A ordenação, quando necessária, deve conservar posição da feature no arquivo, não ordem lexical de títulos gerados.

## 9. Certificados, keystores, CAPI e DPAPI

Esses artefatos são material criptográfico de segurança; não são modelos de carteira de criptomoeda.

| Implementação/modelo | Campos e saídas efetivas |
| --- | --- |
| [CertificateParser][certificate] | X.509 em PEM, DER/PKIX e PKCS#7. Usa `java.security.cert.X509Certificate`; metadados `certificate:notbefore`, `certificate:notafter`, `certificate:issuer`, `certificate:subject`, `certificate:subjectIsCertAuthority`. HTML inclui versão, serial, algoritmo, issuer, validade, subject e subject alternative names. |
| [KeystoreParser][keystore] | PKCS#12/Java keystore; lista aliases, tenta senhas, emite certificados/cadeias embutidas e metadados `keystore:password`, `certificate:privatekey` quando extraível (ou indicação de senha desconhecida). Não equivale a exportação garantida de toda chave protegida. |
| [CryptoAPIBlobParser][capi] | `application/crypto-api-file`; `capi:alias`, booleanos `capi:hasPrivateKey`/`capi:hasPublicKey` (baseados nos comprimentos das chaves de exchange). Emite observações de presença; não decripta automaticamente o material DPAPI. |
| [CapiBlob][capi-model] | version, nameLen/name, pubKeyLen/privKeyLen/exPubKeyLen/exPrivKeyLen, hashLen/hash, export-flag lengths; public key bytes, blobs DPAPI de private key e export flags. |
| [DPAPIBlob][dpapi-model] | version, guidProvider, masterKeyVersion/guidMasterKey, flags, descriptionLen/description, algCrypt/algCryptLen, saltLen/salt, hmacKeyLen/hmacKey, algHash/algHashLen, hmac2KeyLen/hmac2Key, dataLen/data, signLen/sign. Modelo binário, sem evento/conta por blob. |

Schema candidato: `Certificate → subject/issuer identifier`, `Certificate → validity interval`, `KeyContainer → contains → KeyEntry/Certificate`, `EncryptedKeyMaterial → protectedBy → DPAPI master-key reference`. Issuer/subject DN são identificadores declarados; não criar pessoa/organização confirmada só a partir do DN. Algoritmo criptográfico é vocabulário separado de `CryptocurrencyNetwork`. No ParserConfig padrão inspecionado não há registro explícito de CertificateParser/KeystoreParser/CryptoAPIBlobParser; classificar capacidade e ativação separadamente. Fixtures: [CertificateParserTest][test-cert], [KeyStoreParserTest][test-keystore].

## 10. Tor e VLC

[TorTcParser][tor] trata **fragmentos carved de respostas Tor Control Protocol**, `application/x-tor-tc-fragment`, não banco geral de navegação Tor. Escreve `TORTC:BUILD_FLAGS`, `PURPOSE`, `REND_QUERY`, `TIME_CREATED`, `SOCKS_USERNAME`, `SOCKS_PASSWORD`, `CircuitStatus`, `CircuitId` quando as condições do código encontram os valores. `TIME_CREATED` é registrado como Date e recebe sufixo UTC. O parser valida a presença de marcadores e lê a primeira linha. Não extrai lista completa de relays/arestas do circuito nem atribui automaticamente o circuito a usuário/host. Conceito candidato `TorCircuitStatusObservation`, com ID escopado à fonte/contexto e estado bruto. Fixture: [TorParserTest][test-tor], `testTor1`/`testTor2`.

[VLCIniParser][vlc] implementa `Parser` diretamente e lê `[RecentsMRL]` em `application/x-vlc-ini`: `list=` de mídias e `times=` de posição em milissegundos. Normaliza paths `file://`/Windows e escreve texto `Recent Medias` + `LastSkipPosition`. Não há bean de evento de reprodução, timestamp de reprodução ou subitem/metadado individual por mídia. A posição é offset de reprodução, não data. Modelo candidato `RecentMediaObservation → media URI/path`, com `lastSkipPositionMS` quando presente. Fixture: [VLCIniParserTest][test-vlc], `test_vlcParser.ini`.

## 11. Requisitos de schema derivados deste capítulo

1. **Proveniência por atributo/aresta:** fonte física, subitem/registro original, classe e método produtor, chave bruta, representação e transformação; parser usado e flags de configuração.
2. **Identidade escopada:** `(source, artifact, nativeId)` para eventos e registros; algoritmo + digest para hashes; volume/contexto para MFT/USN; conta/namespace para IDs cloud; perfil para URLs visitadas e IDs de navegador.
3. **Objeto versus observação:** arquivo remoto/local, referência histórica e observação de compartilhamento/execução devem permanecer distinguíveis.
4. **Representação composta:** subitem/HTML indexado pode agregar vários objetos e eventos; classe Java pode ter campos não exportados. Guardar mapeamento `model field → output key/content → candidate schema property`.
5. **Valores abertos e inferidos:** EventData/JSON/Registro/SQL têm chaves dinâmicas; flags, inferência de datas, centróide, shared inferido e correspondência de hash/peças precisam conservar o método.
6. **Granularidade e cardinalidade:** relatórios `1:N` registros; registro `0:N` valores de EventData, hashes, razões USN, nomes alternativos e arquivos; não converter uma lista achatada em relações binárias sem preservar qual registro sustenta cada valor.
7. **Cobertura explícita:** implementação presente, registrada no perfil, dependência disponível, opção habilitada, formato/layout compatível e campo realmente emitido são estados distintos. Ausência de saída não demonstra ausência do fato no dispositivo.

## 12. Correções incorporadas ao overview anterior

- Browser não é somente uma classe Visit universal: há agregados por URL, modelos Firefox/Safari próprios, ESE Edge, sessão JSON LZ4, cache e fallback textual externo.
- EVTX não gera necessariamente um item por evento; a classe inicia em 50, o arquivo padrão configura 100, e a saída achata arrays de metadados.
- O Registro nativo não exporta indiscriminadamente todas as chaves; percorre caminhos registrados. O padrão usa RegRipperParser.
- USN individual é opcional e está desligado no ParserConfig padrão.
- GDrive CloudGraph é artefato SQLite de sincronização, não o grafo de conhecimento do projeto nem API cloud; ACL role não é ACL completa.
- Bancos genéricos produzem tabelas/HTML e blobs; não criam domínio semântico para toda linha/tabela.
- P2P distingue compartilhamento observado/inferido, conteúdo, cliente, transferência parcial, coleção, torrent e hash de descritor.
- APK/certificados/mídia/geodados têm modelos de bibliotecas e saídas parciais; não há uma hierarquia Java global equivalente ao futuro schema.

## Referências permanentes

[config]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/ParserConfig.xml#L259
[config-tika]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/ParserConfig.xml#L25
[config-evtx]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/resources/config/conf/ParserConfig.xml#L34
[browser-base]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/AbstractSqliteBrowserParser.java#L7
[visit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/Visit.java#L9
[resumed-visit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/ResumedVisit.java#L9
[search]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/Search.java#L7
[download]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/Download.java#L7
[ff-bookmark]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxMozBookmark.java#L7
[ff-place]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxMozPlace.java#L9
[ff-visit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxMozVisit.java#L9
[safari-visit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariVisit.java#L9
[safari-resumed]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariResumedVisit.java#L9
[safari-bookmark]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariBookmark.java#L3
[edge-visit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeVisit.java#L9
[edge-container]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeContainer.java#L5
[chrome]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L50
[chrome-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L134
[firefox]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L52
[safari-sqlite]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L48
[safari-plist]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L52
[edge]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L49
[ie]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/ie/IndexDatParser.java#L50
[ff-session]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSavedSessionParser.java#L29
[chrome-cache]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L34
[eventtranscript]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L65
[event-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L436
[event-browser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/BrowserHistoryEntry.java#L8
[event-inventory]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/InventoryAppsEntry.java#L8
[event-interactivity]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/AppInteractivityEntry.java#L8
[event-devices]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/DevicesEntry.java#L8
[event-census]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/CensusEntry.java#L10
[event-network]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/NetworkingEntry.java#L8
[evtx]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L44
[evtx-record]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/model/EvtxRecord.java#L11
[evtx-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L128
[timeline]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L54
[timeline-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/TimelineEntry.java#L9
[timeline-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L156
[regripper]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L46
[registry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegistryParser.java#L34
[registry-file]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/RegistryFile.java#L26
[reg-key]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyNode.java#L14
[reg-value]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/model/KeyValue.java#L13
[reg-html]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L31
[reg-mru]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L32
[reg-userassist]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L31
[reg-ares]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L26
[reg-cert]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L25
[lnk-decoder]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKParser.java#L7
[lnk]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L68
[lnk-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L154
[lnk-reference]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L221
[lnk-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcut.java#L11
[lnk-location]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKLinkLocation.java#L3
[lnk-tracker]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKLinkTracker.java#L3
[lnk-shell]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShellItem.java#L6
[lnk-file]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShellItemFileEntry.java#L8
[lnk-network]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShellItemNetwork.java#L3
[lnk-flags]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcut.java#L233
[jumplist]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/jumplist/JumpListTask.java#L18
[usn]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L36
[usn-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlEntry.java#L8
[usn-flags]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlEntry.java#L29
[usn-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L176
[gdrive-main]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveMainParser.java#L25
[cloud-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/CloudGraphEntry.java#L9
[cloud-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L48
[cloud-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L137
[snapshot-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/SnapshotEntry.java#L9
[snapshot-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L45
[snapshot-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L126
[sqlite]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLite3Parser.java#L48
[sqlite-db]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLite3DBParser.java#L55
[db]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L47
[db-reader]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L60
[sqlite-reader]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLite3TableReader.java#L53
[sqlite-undelete]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLiteUndelete.java#L18
[sqlite-undelete-table]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/sqlite/SQLiteUndeleteTable.java#L10
[edb]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L42
[access]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L67
[dbf]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/XBaseParser.java#L42
[ares]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L60
[ares-decoder]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresDecoder.java#L10
[ares-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresEntry.java#L5
[bean]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L1
[knownmet]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L63
[known-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetEntry.java#L7
[partmet]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L45
[emule-preferences]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PreferencesDatParser.java#L20
[emule-collection]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/EmuleCollectionParser.java#L45
[torrent]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L47
[bt-resume]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L37
[bt-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L32
[bt-generic]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentGenericDatParser.java#L32
[transmission]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L31
[shareaza-library]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L53
[shareaza-download]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L44
[shareaza-search]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaSearchesDatParser.java#L42
[shareaza-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/Library.java#L33
[shareaza-folder]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/LibraryFolder.java#L34
[shareaza-folders]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/LibraryFolders.java#L37
[shareaza-album]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/AlbumFolder.java#L34
[shareaza-file]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/LibraryFile.java#L40
[shareaza-source]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/SharedSource.java#L28
[shareaza-query]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/QuerySearch.java#L26
[shareaza-managed]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ManagedSearch.java#L26
[shareaza-hit]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/QueryHit.java#L26
[shareaza-match]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/MatchFile.java#L28
[shareaza-matchlist]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/MatchList.java#L28
[shareaza-mapping]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L128
[package]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L84
[rar]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L59
[sevenzip]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L59
[lzfse]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L33
[apk]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/apk/APKParser.java#L50
[pdf]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L71
[ole]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L35
[xml]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/XMLParser.java#L48
[plist]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/PListParser.java#L17
[nskeyed]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L43
[ocr]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ocr/OCRParser.java#L82
[tiff]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/image/TiffPageParser.java#L24
[flv]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/FLVParserWrapper.java#L21
[emptyvideo]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/EmptyVideoParser.java#L43
[mp4]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/MP4Detector.java#L25
[multiple]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L42
[geo]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L45
[geo-folder]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/kmlstore/Folder.java#L5
[certificate]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L44
[keystore]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L44
[capi]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CryptoAPIBlobParser.java#L22
[capi-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/capi/CapiBlob.java#L7
[dpapi-model]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/capi/DPAPIBlob.java#L3
[tor]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L30
[vlc]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vlc/VLCIniParser.java#L20
[test-chrome]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/browsers/chrome/ChromeSqliteParserTest.java#L1
[test-firefox]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/browsers/firefox/FirefoxSqliteParserTest.java#L1
[test-safari]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/browsers/safari/SafariPlistParserTest.java#L1
[test-edge]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/browsers/edge/EdgeWebCacheParserTest.java#L1
[test-session]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/browsers/firefox/FirefoxSavedSessionParserTest.java#L1
[test-event]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/eventtranscript/EventTranscriptParserTest.java#L1
[test-evtx]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/evtx/EvtxParserTest.java#L1
[test-timeline]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/winx/WinXTimelineParserTest.java#L1
[test-registry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegistryParserTest.java#L1
[test-regripper]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/registry/RegRipperParserTest.java#L1
[test-lnk]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/lnk/LNKShortcutParserTest.java#L1
[test-usn]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/usnjrnl/UsnJrnlParserTest.java#L1
[test-cloud]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/gdrive/GDriveCloudGraphParserTest.java#L1
[test-snapshot]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/gdrive/GDriveSnapshotParserTest.java#L1
[test-gdrive]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/gdrive/GDriveMainParserTest.java#L1
[test-sqlite]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/sqlite/SQLite3ParserTest.java#L1
[test-edb]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/EDBParserTest.java#L1
[test-access]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/MSAccessParserTest.java#L1
[test-dbf]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/database/XBaseParserTest.java#L1
[test-ares]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/ares/AresParserTest.java#L1
[test-knownmet]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/emule/KnownMetParserTest.java#L1
[test-partmet]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/emule/PartMetParserTest.java#L1
[test-torrent]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/bittorrent/TorrentFileParserTest.java#L1
[test-bt-resume]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/bittorrent/BitTorrentResumeDatParserTest.java#L1
[test-shareaza-library]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/shareaza/ShareazaLibraryDatParserTest.java#L1
[test-shareaza-download]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/shareaza/ShareazaDownloadParserTest.java#L1
[test-shareaza-search]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/shareaza/ShareazaSearchesDatParserTest.java#L1
[test-package]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/PackageParserTest.java#L1
[test-rar]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/RARParserTest.java#L1
[test-sevenzip]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/compress/SevenZipParserTest.java#L1
[test-pdf]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/misc/PDFTextParserTest.java#L1
[test-tiff]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/image/TiffPageParserTest.java#L1
[test-flv]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/video/FLVParserWrapperTest.java#L1
[test-cert]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/security/CertificateParserTest.java#L1
[test-keystore]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/security/KeyStoreParserTest.java#L1
[test-tor]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/tor/TorParserTest.java#L1
[test-vlc]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/test/java/iped/parsers/vlc/VLCIniParserTest.java#L1
