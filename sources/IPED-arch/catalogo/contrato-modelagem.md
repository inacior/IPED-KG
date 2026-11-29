# Contrato de modelagem e ponte com a ontologia preliminar

Este documento propõe a transformação do catálogo de código em um esquema de conhecimento. As propostas são decisões de projeto para a etapa OWL/SHACL; não afirmam que o IPED já implementa essas classes ou relações.

A ontologia preliminar v2 do projeto declara 19 classes, 18 propriedades de objeto e quatro propriedades de dados, além de indivíduos sintéticos. Ela fornece um vocabulário inicial, mas precisa distinguir registros, representações, observações e identidade. Os exemplos sintéticos existentes não foram incorporados ao catálogo nem alterados.

## 1. Camadas do esquema

1. **Catálogo de software:** tipo Java, campo, método, parser, detector, tarefa, MIME, configuração, versão e localização no código. É a camada dos [inventários](gerado/README.md).
2. **Vocabulário de artefatos:** mensagem, conversa, contato, conta, visita, evento, arquivo, registro de banco, coordenada, identificador e resultado de análise.
3. **Proveniência de evidência:** item, fonte, representação, extração, projeção e relação observada, a instanciar em fase futura.
4. **Interpretação e identidade:** associação de participante a pessoa, titularidade de conta, equivalência entre registros e outros vínculos inferidos, com regras e evidências próprias.

Uma classe Java de UI, conexão JDBC ou cache não vira classe de artefato apenas por aparecer no inventário. Um objeto de domínio pode existir como mapa dinâmico, linha de banco ou célula de planilha sem ter classe Java própria.

## 2. Contrato de rastreio de cada elemento

Cada futura classe/propriedade do grafo deverá ter um registro de mapeamento com:

- identificador do mapeamento, elemento do esquema e estado: observado no código, candidato, decisão de normalização ou divergência;
- repositório, commit, arquivo, linha, classe e método de origem;
- família/aplicativo, reader, MIME de entrada, parser e parâmetros que habilitam a extração;
- representação: campo Java, getter, mapa UFED, coluna SQL, metadado, texto/HTML, planilha ou detector;
- expressão e chave originais, tipo/valor originais, transformação e nome exportado;
- saída: item pai, subitem, metadado, conteúdo renderizado ou consulta de ligação;
- tipo Java e forma de coleção, separados do datatype e da cardinalidade semântica propostos;
- regra de relação/identidade, origem da confiança, teste/fixture e limitações.

A cadeia verificável é:

```text
elemento do esquema -> mapeamento -> campo/método/chave
  -> parser/handler/task + configuração -> projeção
  -> snapshot + arquivo + linha + teste
```

[Campos](dados/campos.json), [métodos](dados/metodos.json), [projeções](dados/metadados.json), [campos dinâmicos](dados/campos-dinamicos.json) e [configurações](dados/registros-config.json) já fornecem essas referências de software. Não são evidências de um caso.

## 3. Objeto, item e representação

[Item](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L72) é a unidade processada. [whatsapp.Message](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/Message.java#L26) é um modelo intermediário. O parser pode gerar relatório de chat, fragmento de relatório e subitem de mensagem. Um anexo pode continuar em outro ramo da árvore, ligado por consulta.

Separar `EvidenceItem`, `ArtifactRecord`, `Representation`, `ExtractionActivity`, `AnalysisActivity` e `SourceReference`. Uma relação `representedBy` não equivale a `sameAs`. Fragmentos HTML da mesma conversa não são conversas diferentes. Anexo referenciado não implica extração física daquele arquivo da mensagem. Ver [comunicações](comunicacoes.md) e [proveniência](nucleo-proveniencia-grafo.md).

## 4. Identidade, tipos e cardinalidade

- `id` é local; `evidenceUUID` identifica fonte, não número judicial. Preservar também contexto de execução/reprocessamento.
- Hash caracteriza conteúdo sob um algoritmo. Não identifica automaticamente pessoa, conta, mensagem ou ocorrência única de arquivo.
- IDs UFED, IDs de aplicativo, `idInDataSource` e IDs virtuais têm namespaces diferentes.
- Nome e telefone de contato não provam identidade civil. Referência de Party a Contact é uma ligação do modelo.
- Ausente, vazio, padrão Java, desconhecido, apagado e não extraído são estados distintos.
- `List<T>` indica forma de coleção Java. Não autoriza mínimo um nem máximo OWL.
- `Metadata.add` e `set` indicam operações naquela chamada; loops, helpers e configurações podem mudar o resultado.
- Preservar enums por família: tipo de mensagem, estado de entrega, deleção, direção, conversa e MIME são eixos diferentes.
- Preservar valor/chave originais antes de qualquer normalização, inclusive datas, fusos e strings numéricas.

Fontes: [IItemReader](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItemReader.java#L21), [DataSource](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/DataSource.java#L15), [BaseModel](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L24) e [Party](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L15). As fusões heurísticas de GraphTask estão no [capítulo do núcleo](nucleo-proveniencia-grafo.md).

A [matriz estrutural](dados/relacoes-estruturais.csv) contém referências internas resolvidas conservadoramente: herança, interfaces e campos. Um parâmetro genérico não vira herança. Referências externas/não resolvidas estão [separadas](dados/tipos-nao-resolvidos.json). Nenhuma dessas arestas é automaticamente predicado ontológico.

OWL descreve significado sob hipótese de mundo aberto. Requisitos de integridade deverão ser validados por shapes/perfis de extração, preservando registros danificados ou incompletos.

## 5. Mapeamento das 19 classes preliminares

| Classe | Evidência no IPED | Ajuste necessário |
|---|---|---|
| `Case` | [CaseData](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/CaseData.java#L23) e [IPEDSource](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/IPEDSource.java#L92) | Separar caso investigativo, execução e fonte; contexto operacional não fornece toda a semântica jurídica |
| `Agent` | [Accountable](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L13) | Superclasse conceitual; não declarar equivalência automática à classe Java |
| `Person` | [Contact](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L13) e [Party](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L15) | Criar ContactRecord/Participant; identificação de Person exige suporte adicional |
| `Account` | [UserAccount](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L8) e contas nativas | Namespace, aplicação, ID e dono alegado separados |
| `Device` | [DataSource](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/DataSource.java#L15), UFED genérico e detectores USB | Fonte, dispositivo físico e registro sobre dispositivo são distintos |
| `Identifier` | [ExtraProperties](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L16) e [RegexHits](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexHits.java#L8) | Separar identificador, valor lexical e ocorrência |
| `PhoneNumber` | [phoneNumber e participantes](gerado/iped-api.md) | Original, normalização, app/conta e origem |
| `EmailAddress` | [metadados de mensagem/contato](comunicacoes.md) | Endereço, display name e papéis From/To/Cc/Bcc separados |
| `CryptoAddress` | [regex/validadores](nucleo-proveniencia-grafo.md) | Ativo/rede, hit e validação; endereço não cria Wallet |
| `EvidenceItem` | [IItem](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/data/IItem.java#L32) e [Item](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L72) | Âncora de proveniência; objeto intermediário não é sempre item independente |
| `ChatLog` | [Chat](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L19) e chats nativos | Separar Conversation, ConversationReport e fragmentos |
| `Communication` | [Communication:* e modelos por app](comunicacoes.md) | Superclasse conceitual com projeção específica de cada parser |
| `Message` | [Message](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/Message.java#L26) e [InstantMessage](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L19) | Perfis por app, citações, encaminhamentos, reações e status |
| `Email` | [Email](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L11) e bibliotecas MIME/PST | Mensagem, mailbox, pasta, destinatário e anexo separados |
| `SMS` | [MIME UFED SMS/MMS e modelos genéricos](gerado/iped-api.md) | Ausência de POJO dedicado não implica ausência do conceito; preservar modelType |
| `Document` | [Tika e núcleo do item](nucleo-proveniencia-grafo.md) | Facetas de formato, texto, assinatura, OCR e representação |
| `Event` | [Visit](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/Visit.java#L9), EVTX, Timeline e USN | Especializar ação e tipo de data; data do arquivo não equivale a data do evento |
| `Location` | [Coordinate](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L11) e geodados | Separar coordenada, endereço postal, lugar, geometria e observação |

## 6. Revisão das 18 propriedades de objeto preliminares

| Relação | Regra de modelagem proposta |
|---|---|
| `belongsToCase` | Vínculo contextual, separado de fromDataSource e processingRun |
| `extractedFrom` | O range atual Device é estreito: há banco, container, relatório e outro item como fonte |
| `seizedFrom` | Asserção de cadeia de custódia, não inferida da presença de contato/conta |
| `hasDevice` | Posse/uso exige evidência própria; IDataSource não basta |
| `ownsAccount` | Separar dono alegado, usuário do dispositivo, conta autenticada e associação inferida |
| `ownedBy` | Revisar junto da inversa; heurística não confirma titularidade |
| `hasIdentifier` | Informar namespace/escopo; valor compartilhado não determina identidade |
| `sentBy` | Range Person perde remetente conhecido apenas como conta/Party; usar Participant/Account |
| `receivedBy` | Destinatário não prova entrega/leitura; distinguir To/Cc/Bcc e status |
| `hasSenderAddress` | Preservar campo de origem e papel do endereço |
| `hasSenderNumber` | Preservar identificador sem deduzir Person automaticamente |
| `partOf` | Separar composição da conversa, item pai e fragmento de relatório |
| `mentionsPerson` | Texto/NER produz observação de menção, com resolução opcional de identidade |
| `mentionsIdentifier` | Preservar detector/contexto; RegexHits não garante offset de bytes |
| `mentionsLocation` | Distinguir local citado, GPS do arquivo e posição do remetente |
| `communicatesWith` | Relação derivada com evento/regra de suporte; simetria perde direção |
| `occurredAt` | Local observado/alegado com origem; data de arquivo é outro eixo |
| `involves` | Conservar papel: remetente, alvo, destinatário, proprietário alegado etc. |

As implementações que motivam essas decisões estão em [comunicações](comunicacoes.md), [artefatos](artefatos.md) e [núcleo/grafo](nucleo-proveniencia-grafo.md). A tabela propõe revisão da ontologia; não declara que esses predicados já existem no IPED.

## 7. Quatro propriedades de dados preliminares

- `caseNumber`: contexto do caso, sem substituição pelo UUID da fonte.
- `timestamp`: distinguir envio, recebimento, entrega, leitura, edição e normalização de fuso.
- `eventTime`: especializar tipo do evento; preservar unidade e precisão disponíveis.
- `content`: separar corpo, texto extraído, OCR, transcrição, HTML e serialização do modelo.

O [dicionário de propriedades](gerado/propriedades.md) aponta declarações e escritas candidatas. O [núcleo](nucleo-proveniencia-grafo.md) documenta transformações e perdas na indexação.

## 8. Relações adicionais e perguntas de competência

O catálogo sustenta perfis para citação/resposta/encaminhamento, reação, enquete, anexo, contato compartilhado, participante/administrador, observações de entrega/leitura/localização, download/cache, operação de arquivo, valor de Registry, certificado e detecção. Cada relação precisa de mapeamento próprio; MessageAddOn do WhatsApp não é o mesmo objeto que DiscordReaction.

O futuro esquema deverá responder:

1. Que parser, campo e configuração sustentam cada propriedade?
2. O dado está no objeto, no Metadata, no HTML ou em uma planilha?
3. O suporte ao app é nativo ou via UFED genérico?
4. Que parâmetros impedem emissão de mensagens/registros/anexos?
5. Como ligar fragmentos de um mesmo chat e anexos em outras fontes?
6. Como representar remetente conhecido apenas como conta/telefone?
7. Como preservar deleção, recuperação e ausência sem inferir falsos?
8. Como distinguir os eventos e timestamps de visita, download, execução e alteração?
9. Como separar endereço postal, e-mail, IP, cripto, URL e coordenada?
10. Como distinguir registro financeiro estruturado, célula de relatório e detector?
11. Como separar chave, endereço cripto, seed phrase e dispositivo de hardware wallet?
12. Que regra aproximada ligou identidades ou arquivos?
13. Como rastrear qualquer elemento até commit, arquivo, método e linha?
14. Como conservar campos novos UFED/Tika sem fechar o vocabulário indevidamente?

Essas perguntas validam a capacidade descritiva do esquema, sem exigir população com evidências nesta etapa.
