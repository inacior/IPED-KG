# Catálogo técnico de comunicações, contas e contatos

Este catálogo descreve o código do IPED no commit [`3bf1af4743ef6e8fda76894c6be5116219af3ae5`](https://github.com/sepinf-inc/IPED/tree/3bf1af4743ef6e8fda76894c6be5116219af3ae5). Os links de código usam esse commit, para que uma atualização futura do clone não altere as evidências do mapeamento. O objetivo é permitir construir o esquema de um grafo; nomes de classes candidatas e relações propostos aqui são decisões de modelagem, identificadas como tal.

O inventário estrutural gerado por AST complementa a leitura semântica deste capítulo: [UFED](gerado/parsers-ufed.md), [WhatsApp](gerado/parsers-whatsapp.md), [Telegram](gerado/parsers-telegram.md), [Threema](gerado/parsers-threema.md), [Skype](gerado/parsers-skype.md), [Discord](gerado/parsers-discord.md), [mail](gerado/parsers-mail.md), [vCard](gerado/parsers-vcard.md) e [formatadores de participantes](gerado/parsers-chat.md). Neles, cada campo/constante/getter tem seu próprio permalink, tipo e declaração; este capítulo explica o papel e o caminho de transformação desses dados.

## 1. Como ler este catálogo

Há quatro estruturas diferentes que precisam ser preservadas no projeto:

1. **Registro de origem:** tabela/coluna SQLite, XML UFED, JSON Discord, mensagem MIME, objeto PST ou propriedade vCard.
2. **Objeto de trabalho:** classe Java que o parser usa. Pode conter propriedades que nunca chegam ao índice.
3. **Projeção indexada:** chamadas `Metadata.set/add`, IDs virtuais, vínculos por query/hash e itens emitidos por `parseEmbedded`.
4. **Apresentação:** HTML, JSON renderizado ou texto. Pode mostrar propriedades ausentes de `Metadata`; o HTML de uma conversa pode ser fragmentado em vários itens.

Um `List<Party>` demonstra que o programa aceita vários participantes; não demonstra que todo evento real tem cardinalidade mínima 1. Um `long` com valor inicial zero não demonstra que zero é um identificador válido. `isDeleted`, recuperação de SQLite e rótulos de mensagem devem ser mantidos como estados/proveniência. Um MIME de saída como `message/x-whatsapp-attachment` descreve a classificação de um item emitido; não implica que exista uma subclasse Java `WhatsAppAttachment`.

O IPED não define uma única superclasse Java de mensagem compartilhada pelos parsers nativos. Há modelos independentes em `whatsapp`, `telegram`, `threema`, `skype`, `discord/json` e `ufed/model`, e há e-mails tratados principalmente com modelos de bibliotecas externas. A convergência ocorre sobretudo nas chaves de metadados e na infraestrutura de itens derivados. Compare [WhatsApp Message][wa-message], [Telegram Message][tg-message], [Threema Message][th-message], [SkypeMessage][sk-message], [DiscordRoot][dc-root] e [UFED InstantMessage][uf-message].

## 2. Entradas, extração e saídas

| Família | Entrada e ponto de entrada | Objetos de trabalho | Saídas efetivamente emitidas |
| --- | --- | --- | --- |
| UFED | [UfedModelHandler: fábrica e montagem][uf-factory], [UfedXmlReader: conclusão do modelo][uf-reader] | `BaseModel` e especializações, com escape para `GenericModel` | Modelo anexado a `Item.openContainer`; parsers específicos geram metadados, mensagens, anexos, contatos compartilhados e prévias. |
| WhatsApp | [MIMEs e seleção][wa-parser], [Android antigo][wa-old], [Android novo][wa-new], [iOS][wa-ios] | `Chat`, `Message`, `WAContact`, `WAAccount`, complementos | Contas, contatos, fragmentos de conversa, mensagens/anexos/chamadas, vCards e, quando habilitado, mídias baixadas. [Emissão de mensagens][wa-output]. |
| Telegram | [TelegramParser][tg-parser], [Extractor][tg-extractor] | `Contact`, `Chat`, `ChatGroup`, `Message`, `MessageMultiMedia`, `PoolData` | Contas, contatos, conversas, mensagens, itens com mídia vinculada e chamadas. [Emissão de mensagens][tg-output]. |
| Threema | [ThreemaParser][th-parser], [ExtractorIOS][th-extractor] | `ThreemaAccount`, `ThreemaContact`, `Chat`, `Message` | Conversas, mensagens/anexos/chamadas e extração opcional de arquivos de mídia do banco. [Saída][th-output]. |
| Skype | [SkypeParser][sk-parser], [SkypeStorageFactory][sk-factory] | `SkypeAccount`, `SkypeContact`, `SkypeConversation`, `SkypeMessage`, `SkypeFileTransfer` e versões | Contatos, contas, conversas, mensagens, mensagens classificadas como anexo e transferências de arquivo. [Saída][sk-output]. |
| Discord | [DiscordParser][dc-parser] | DTOs JSON, cache Chromium e objetos de mídia encontrados no caso | Conta recuperada do cache, prévia de conversa e itens de mensagem/anexo/chamada. [Saída][dc-output]. |
| E-mail | [RFC822Parser][mail-rfc], [MSGParser][mail-msg], [OutlookPSTParser][mail-pst], [LibpffPSTParser][mail-libpff], [Win10MailParser][mail-win] | MIME4J, Tika/POI, java-libpst/libpff e entradas ESE Win10 | Mensagens, pastas, anexos, contatos e outros objetos do armazenamento, com perdas diferentes em cada caminho. |
| vCard | [VCardParser][vcard] | `ezvcard.VCard` e propriedades da biblioteca | Campos `USER_*` no item atual e HTML; não cria automaticamente um filho para cada cartão. |

## 3. Contrato de metadados e identidade

Os parsers nativos usam nomes como `MESSAGE_DATE`, `MESSAGE_BODY`, `USER_ACCOUNT`, `PARTICIPANTS`, `PARENT_VIRTUAL_ID`, `PARENT_VIEW_POSITION`, `LINKED_ITEMS` e `SHARED_HASHES`, definidos em [ExtraProperties][extra]. Os handlers UFED mais recentes escrevem também `COMMUNICATION_DATE/FROM/TO/DIRECTION` e `CONVERSATION_*`. `MESSAGE_DATE` é alias de `COMMUNICATION_DATE`, ambos `Communication:Date`; `PARTICIPANTS` é `Communication:Participants`, distinto de `CONVERSATION_PARTICIPANTS` (`Conversation:Participants`). Já remetente/destinatário Tika (`Message.MESSAGE_FROM/TO`) e `COMMUNICATION_FROM/TO` não são a mesma constante. É necessário consultar a constante e o local de escrita, porque os caminhos não emitem a mesma projeção.

| Informação | Representação observada | Consequência para o esquema |
| --- | --- | --- |
| Identidade do item emitido | `ITEM_VIRTUAL_ID`, `PARENT_VIRTUAL_ID`, `PARENT_VIEW_POSITION`; [WhatsApp][wa-output], [Skype][sk-output], [UFED chat][uf-chat-output] | Escopar o ID virtual ao processamento/contêiner; não confundir posição de navegação na prévia com ID universal da entidade. |
| Identidade da aplicação | JID/suffix no [WAContact][wa-contact], `long id`/username no [Telegram Contact][tg-contact], Skype name e Discord snowflakes | Manter esquema do identificador, aplicação, conta e origem. Nome de exibição e telefone não são chaves universais de pessoa. |
| Remetente/destinatário | Frequentemente string formatada; [PartyStringBuilderFactory][party-factory] escolhe formatação específica por aplicação | Preservar identificador e nome separados quando existirem no objeto de origem; não depender do parsing inverso do texto de apresentação. |
| Direção | Flags `fromMe` ou `IsPhoneOwner` e, no UFED, metadado derivado; [InstantMessageHandler][uf-message-output] | Direção é relativa à conta/dispositivo da extração. Guardar a referência que a tornou outgoing/incoming. |
| Mídia | Campos no modelo, referência a `IItemReader`, hash e query em `LINKED_ITEMS`; [AttachmentHandler UFED][uf-attachment-handler] | Distinguir descritor de anexo, arquivo evidencial e resolução da referência. Query/hash pode não ter resultado. |
| Hash compartilhado | [WhatsApp storeLinkedHashes][wa-links], [Telegram storeLinkedHashes][tg-parser], [UFED BaseModelHandler][uf-base-output] | É uma marca produzida pelo parser segundo direção/origem; não equivale a prova independente de que a pessoa compartilhou o arquivo. |
| Estado | exclusão, origem da recuperação, edição, leitura, entrega, labels | Modelar valores de origem e interpretação do parser separadamente; estado desconhecido não é falso. |

## 4. UFED: modelo aberto e hierarquia real

### 4.1 Base e conversão de XML

[`BaseModel`][uf-base] possui `modelType:String`, `id:String`, `fields:Map<String,Object>`, `attributes:Map<String,String>`, `additionalInfo:List<KeyValueModel>`, `jumpTargets:Set<JumpTarget>`, `relatedModels:List<BaseModel>`, `otherModelFields:Map<String,List<BaseModel>>` e `referenceLoaded` transitório. O getter de MIME forma `application/` + prefixo UFED + `modelType`. Há atributos conhecidos `deleted_state`, `decoding_confidence`, `isrelated`, `source_index`, `extractionId`, `pa_id`. `isDeleted()` reconhece `Trash` e `Deleted`; o enum `DeletedState` contém `Unknown`, `Intact`, `Deleted`, `Missed`, `Trash`.

A [fábrica][uf-factory] instancia modelos especializados para `Email`, `Chat`, `InstantMessage`, `Party`, `QuotedMessageData`, `Attachment`, `ContactPhoto`, `MessageLabel`, `UserAccount`, `Contact`, `Coordinate`, `ForwardedMessageData`, `ReplyMessageData`, `ChatActivity` e `KeyValueModel`. Um tipo desconhecido em `Accountable.Entries` vira `ContactEntry(type)`; os demais viram [`GenericModel(type)`][uf-generic]. `Call`, `SMS` e `MMS` não têm classes Java especializadas nessa fábrica. O leitor UFED também mantém tratamento de itens e metadados para esses tipos; [preenchimento de interlocutores][uf-sms]. Portanto, enumerar apenas as classes Java não enumera todos os tipos de dados UFED aceitos.

O [conversor de valores][uf-factory] transforma XML `TimeStamp` em `Date`, `Boolean` em `Boolean`, e `Double` em **string** com ponto decimal; outros tipos permanecem strings. Modelos aninhados são anexados a listas/campos específicos ou preservados em `otherModelFields`; campos dinâmicos adicionais não são descartados só porque não têm getter Java. O [leitor][uf-reader] anexa o modelo a `Item.openContainer`, de onde os parsers o recuperam.

### 4.2 Todos os modelos UFED deste pacote

Os campos abaixo incluem getters sobre o mapa dinâmico e referências mantidas como membros Java; esses dois mecanismos não devem ser confundidos.

| Modelo e código | Campos/estruturas explicitamente tratados | Relações observadas |
| --- | --- | --- |
| [BaseModel][uf-base] | Campos e atributos abertos descritos acima; estados de exclusão e proveniência | additionalInfo, jumpTargets, relatedModels, otherModelFields. |
| [GenericModel][uf-generic] | Herda todo o contrato dinâmico; recebe o tipo externo | Preserva tipos sem classe especializada. |
| [Accountable][uf-accountable] | `Name`, `Source`, `Account`; `photos`; `contactEntries:Map<String,List<ContactEntry>>`; acessos dedicados `UserID`, `PhoneNumber`, `EmailAddress` | Base abstrata de Contact e UserAccount. |
| [Contact][uf-contact] | `Type`, `Group`, `InteractionStatuses`; referencedContact opcional | Especializa Accountable; pode ser contato compartilhado numa mensagem. |
| [UserAccount][uf-account] | `Username`, `Password`, `ServerAddress`, `TimeCreated` | Especializa Accountable; não é uma classe Pessoa. |
| [ContactEntry][uf-contact-entry] | `modelType` externo, `Category`, `Value`, `Domain` | Valor de uma entrada de contato/conta. Tipo pode ser aberto, não só telefone/e-mail/UserID. |
| [ContactPhoto][uf-photo] | `Name`, `PhotoNodeId`, `Url`; referência opcional a arquivo | Foto de conta/contato/chat; ligação ao arquivo é resolvida separadamente. |
| [Party][uf-party] | `Identifier`, `Name`, `DateDelivered`, `DateRead`, `DatePlayed`, `IsPhoneOwner`, `IsGroupAdmin`; referencedContact opcional | Participação em comunicação/conversa; estado de entrega/leitura pertence ao Party daquela comunicação. `System Message` identifica participante sintético. |
| [Chat][uf-chat] | `Source`, `ServiceIdentifier`, `Name`, `Id` do campo externo, `StartTime`, `LastActivity`, `Account`, `ChatType`; listas `participants`, `photos`, `messages`, `activityLog` | referencedAccount; índices transitórios messagesByIdentifier e messagesByUfedId. `isGroup()` aceita Channel e Group; constantes também incluem OneOnOne, Broadcast, Unknown. |
| [InstantMessage][uf-message] | `Body`, `Type`, `Platform`, `Identifier`, `TimeStamp`, `Source`, `Label`, `Labels`, `SourceApplication`, `IsLocationSharing`, `Subject`, `Status` | chat, from, to[], attachments[], sharedContacts[], messageExtraData, embeddedMessage, activityLog, position. |
| [InstantMessageExtraData][uf-extra-data] | messageLabels[], forwardedMessage, quotedMessage, replyMessage, otherData[] | Contêiner Java sem herdar BaseModel; preserva modelos extras de mensagens. |
| [MessageLabel][uf-label] | `Label` | Rótulo de mensagem; não é necessariamente seu tipo de conteúdo. |
| [ForwardedMessageData][uf-forward] | `Label`, `TimeCreated`, `originalSender:Party` | Proveniência de encaminhamento; distingue remetente original e remetente do evento atual. |
| [QuotedMessageData][uf-quote] | `OriginalMessageID`, `ReferenceId`, `Label` | Referência externa que pode permitir resolver a mensagem citada; pode ficar sem alvo. |
| [ReplyMessageData][uf-reply] | `Label`, `OriginalMessageID`, `instantMessage` | Resposta com mensagem incorporada ou referência. |
| [ChatActivity][uf-activity] | `Action`, `SystemMessageId:UUID`, `SystemMessageTimeStamp:Date`, `SystemMessageBody`, `participant:Party` | Evento de conversa com participante. |
| [Attachment][uf-attachment] | `Filename`, `ContentType`, `URL`, `Title`, `Transcript`, `attachment_extracted_path`; atributo `file_id` guardado em fileId; referencedFile, unreferencedContent | Descritor pode apontar para arquivo, conter bytes não indexados ou ser URL. Possui comparação `isSameAs` para deduplicar anexos próprios/incorporados. |
| [Coordinate][uf-coordinate] | `Longitude`, `Latitude`; referencedLocation | Localização vinculável a item que contém endereço e dados geográficos. |
| [Email][uf-email] | `Folder`, `Subject`, `Body`, `Snippet`, `TimeStamp`, `EmailHeader`, `Account`, `Status`, `Source`, `Labels` | from opcional; to[], cc[], bcc[], attachments[]. |
| [KeyValueModel][uf-key] | `Key`, `Value` | AdditionalInfo aberto. |
| [JumpTarget][uf-jump] | `id:String`, `isModel:boolean` | Referência declarada pelo relatório; não significa que o alvo foi resolvido no índice. |

`InstantMessage.MessageStatus` é exatamente `Unknown`, `Default`, `Unsent`, `Sent`, `Delivered`, `Read`, `Unread`; valor desconhecido vira `Unknown`, ausência retorna `null`. `CallStatus` é `Unknown`, `NotEstablishedUnknownReason`, `Established`, `Missed`, `Rejected`; o enum existe no arquivo, sem justificar sozinho uma hierarquia Java de chamadas. [Enums][uf-message].

### 4.3 Projeção dos handlers e referências

| Implementação | Transformação que o catálogo deve preservar |
| --- | --- |
| [BaseModelHandler][uf-base-output] | Copia atributos para `ufed:*`, campos com `add` (incluindo coleções), datas formatadas; renomeia campo `Id` para `<ModelType>Id` para evitar colisão com atributo `id`. `AdditionalInfo` vira `ufed:Info:<key>`, jump targets viram `UFED_JUMP_TARGETS`, modelos não especializados podem ser achatados em `ufed:<field>:<key>`. Ignora certos atributos de arquivo e campos de data/tags. |
| [BaseModelHandler pós-processamento][uf-base-output] | Para InstantMessage/Email/Call/SMS/MMS, move TimeStamp→COMMUNICATION_DATE, Subject→MESSAGE_SUBJECT, Body→MESSAGE_BODY. Se Body faltar, usa Snippet e marca `ufed:isBodyFromSnippet`. Não tratar snippet como corpo integral. |
| [ChatHandler][uf-chat-handler] | Escreve CONVERSATION_ID/TYPE/NAME/MESSAGES_COUNT/ACCOUNT, enriquecimento da conta, participantes e administradores com sufixos id/name/phone/username, counts e isOwnerAdmin. A contagem de mensagens exclui system messages. |
| [InstantMessageHandler][uf-message-output] | Direção por IsPhoneOwner; remetente; destinatário explícito quando há exatamente um, senão fallback para participantes/chat; labels próprias sem duplicatas; informações Forwarded/Reply/Quoted; indicador de system message; latitude/longitude. No fallback, o ramo de múltiplos participantes testa `otherParticipants.size() > 2`, detalhe que limita a projeção, não o modelo. |
| [AccountableHandler][uf-accountable-handler] | Entradas viram campos `ufed:<tipo>` mais category/domain, e fotos viram id/name/url. Coleções são achatadas: preservar no grafo o agrupamento original de cada ContactEntry. |
| [ContactHandler][uf-contact-handler] e [UserAccountHandler][uf-account-handler] | Especializam resolução/título; contato do tipo Shared tenta encontrar contato não-subitem por UFED_ID. UserAccountHandler usa Name/UserID/PhoneNumber e Source no título. Não projetam por si mesmos toda a conta no vocabulário USER_* dos parsers nativos. |
| [ContactPhotoHandler][uf-photo-handler] | Resolve PhotoNodeId contra UFED_ID e associa o primeiro arquivo encontrado; resultado múltiplo gera aviso. |
| [ChatActivityHandler][uf-activity-handler] | Projeta participante em `ufed:Party` e sufixos, além de `ufed:Party:isPhoneOwner`; campos comuns da atividade seguem BaseModelHandler. |
| [PartyHandler][uf-party-handler] | Escreve string de exibição e sufixos id/name/phone/username; tenta resolver conta/contato pelo identificador e origem. Não transforma Party automaticamente em Pessoa identificada. |
| [EmailHandler][uf-email-handler] | Direção, attachment count, From/To/Cc/Bcc e endereços agregados. **Divergência no snapshot:** o bloco Cc itera `getBcc()` nas linhas 82–87. O modelo possui cc[] correto; não usar a projeção Message-CC como única fonte do esquema. |
| [AttachmentHandler][uf-attachment-handler] | Busca arquivo primeiro por UFED_ID/file_id; depois local_path escopado por evidenceUUID; depois bytes/hash MD5, podendo preservar conteúdo sem arquivo previamente indexado. Referência ausente é um estado admitido. |

Os wrappers de resolução também são parte do contrato:

- [`AbstractReferencedItem`][uf-ref-base]: guarda `IItemReader` já encontrado.
- [`ReferencedAccountable`][uf-ref-account]: lê `Name`, `PhoneNumber`, `Username`, `UserID` do item-alvo.
- [`ReferencedFile`][uf-ref-file]: hash válido, comprimento, extensão reconhecida, thumbnail, transcrição, confiança, duração e classificação por hash. São atributos do arquivo-alvo/enriquecimento, não necessariamente do descritor UFED.
- [`ReferencedLocation`][uf-ref-location]: locations, Type, Name, Description, Street1, HouseNumber, City, State, Country, PositionAddress.

O [UfedChatParser][uf-chat-output] pode gerar várias prévias e depois mensagens/atividades como filhos. O [UfedMessageParser][uf-message-parser] recebe o objeto via openContainer, elimina mensagens órfãs duplicadas de mensagens extraídas de chat, serializa o objeto para JSON renderizado em `<pre>` e emite atividades/anexos/contatos compartilhados conforme configuração. Anexo com bytes não referenciados é emitido com seu ContentType e bytes; descritor sem bytes pode gerar item vazio com MIME UFED. Contato compartilhado já presente no caso não é duplicado.

Os MIMEs de prévia UFED incluem WhatsApp, Telegram, Skype, Facebook, Signal, Snapchat, Threema, TikTok, Viber, Discord e Instagram em [`appToMime`][uf-chat-apps]. Essa lista é de apresentação de relatório UFED; não prova parser nativo de banco de cada aplicativo. O tipo Source do relatório continua aberto.

### 4.4 Call, SMS e MMS

No código do [UfedXmlReader][uf-sms], comunicações sem interlocutor podem receber um MSISDN provável com marca textual de baixa confiança, usando Type Incoming/Missed/Outgoing, fromOwner e Status Read/Unread/Sent/Unsent. A seleção consulta tempos de troca de SIM/último uso. Essa informação é inferida pelo leitor. Para o grafo, registrar `interlocutor declarado` e `interlocutor sugerido pelo processamento` como asserções diferentes, com regra e confiança; não consolidar ambos numa pessoa por igualdade de string.

## 5. WhatsApp

### 5.1 Objetos, campos e variantes

| Classe/estrutura | Campos declarados ou comportamento que precisa entrar no catálogo |
| --- | --- |
| [WAContact][wa-contact] | id, suffix, status, displayName, givenName, waName, sortName, nickName, avatar, avatarPath, deleted. Sufixos conhecidos: `@s.whatsapp.net`, `@g.us`, `@status`, `@newsletter`, `@lid`; há `status@broadcast`. A identidade completa preserva o sufixo. |
| [WAAccount extends WAContact][wa-account] | `isUnknown`; métodos de leitura de preferências/configuração e herança do contato. Conta local é papel distinto de contato remoto. |
| [WAContactsDirectory][wa-directory] | Mapa de contatos, obtenção por ID e associação de LID→JID. A resolução entre formatos não é identidade humana provada. |
| [Chat][wa-chat] | id, remote:WAContact, subject, messages[], title, isGroupChat, isChannelChat, isBroadcast, isDeleted, recoveredFrom, groupMembers:Set<WAContact>. Grupo/canal/broadcast são flags do mesmo modelo, não subclasses. |
| [Message][wa-message] | Identificação: id, deletedId, callId, remoteId, remoteResource, localResource, uuid, sortId. Conteúdo/estado: status, data, fromMe, deleted, forwarded, timeStamp, messageType, messageStatus, recoveredFrom. Mídia: mediaUrl, mediaMime, mediaSize, mediaName, mediaHash, thumbOffset, thumbSize, mediaFile, mediaCaption, mediaThumbFile, thumbpath, mediaItem, mediaQuery, childPornSets. Localização: latitude, longitude, address, url. Interação: duration, vcards[], addOns[], idQuote, messageQuote, quoted, messageQuotedType, editId, quoteChatId, quotePrivateGroupName, metaData, groupInviteName, messageTemplate, pollOptions[], usersAction[], uiElements, product, editTimeStamp. |
| [MessageAddOn][wa-addon] | type:int, timeStamp:Date, status:int, remoteResource:String, FromMe:boolean, reaction:String. Reação é evento com ator/tempo, não só propriedade textual da mensagem. |
| [MessageTemplate e Button][wa-template] | content:String, buttons:List<Button>; Button text/extra. |
| [MessageProduct][wa-product] | seller, title, currency, amount:int, description. O inteiro amount deve conservar escala e origem; o modelo sozinho não documenta unidade monetária universal. |
| [PollOption][wa-poll] | name:String, total:int. Preserva agregado de votos; não representa relação nominal de cada votante. |
| [MessageWrapperForDuplicateRemoval][wa-dedup] | Wrapper de Message com equals/hashCode específico para deduplicação; não acrescenta uma entidade de comunicação. |

`MessageStatus`: `MESSAGE_UNSENT`, `MESSAGE_SENT`, `MESSAGE_DELIVERED`, `MESSAGE_VIEWED`. `MessageQuotedType`: `QUOTE_NOT_FOUND`, `QUOTE_FOUND`, `QUOTE_STATUS`, `QUOTE_PRIVACY_GROUP`, `QUOTE_PRIVACY_GROUP_NOT_FOUND`, `QUOTE_CATALOG`. [Enums][wa-enums]. `messageStatus` normalizado deve coexistir com `status:int` bruto; os dois não são o mesmo campo.

O enum `MessageType` é extenso e mistura conteúdo, chamadas e eventos administrativos. A lista completa deste snapshot, na ordem do código, está em [Message.java linhas 696–698][wa-enums]:

```text
TEXT_MESSAGE, IMAGE_MESSAGE, AUDIO_MESSAGE, VIDEO_MESSAGE, UNKNOWN_MEDIA_MESSAGE,
CONTACT_MESSAGE, LOCATION_MESSAGE, SHARE_LOCATION_MESSAGE, VOICE_CALL, VIDEO_CALL,
DOC_MESSAGE, GIF_MESSAGE, BLOCKED_CONTACT, UNBLOCKED_CONTACT, BUSINESS_CHAT,
BUSINESS_TO_STANDARD, MESSAGES_ENCRYPTED, MESSAGES_NOW_ENCRYPTED, ENCRYPTION_KEY_CHANGED,
MISSED_VOICE_CALL, MISSED_VIDEO_CALL, DELETED_MESSAGE, DELETED_BY_ADMIN, DELETED_BY_SENDER,
GROUP_CREATED, USER_ADDED_TO_COMMUNITY, USER_ADDED_TO_GROUP, USER_JOINED_GROUP_FROM_COMMUNITY,
USER_JOINED_GROUP_FROM_LINK, USER_JOINED_GROUP_FROM_INVITATION, USER_LEFT_GROUP,
USER_REMOVED_FROM_GROUP, USER_COMMUNITY_ADMIN, URL_MESSAGE, GROUP_ICON_CHANGED,
GROUP_ICON_DELETED, GROUP_DESCRIPTION_CHANGED, GROUP_DESCRIPTION_DELETED, SUBJECT_CHANGED,
YOU_ADMIN, YOU_NOT_ADMIN, USER_ADMIN, WAITING_MESSAGE, STICKER_MESSAGE, REFUSED_VIDEO_CALL,
REFUSED_VOICE_CALL, UNAVAILABLE_VIDEO_CALL, UNAVAILABLE_VOICE_CALL, UNKNOWN_VOICE_CALL,
UNKNOWN_VIDEO_CALL, VIEW_ONCE_AUDIO_MESSAGE, VIEW_ONCE_IMAGE_MESSAGE, VIEW_ONCE_VIDEO_MESSAGE,
CALL_MESSAGE, BUSINESS_META_SECURE_SERVICE, GROUP_INVITE, TEMPLATE_MESSAGE, TEMPLATE_QUOTE,
POLL_MESSAGE, EPHEMERAL_DURATION_CHANGED, EPHEMERAL_SETTINGS_NOT_APPLIED, EPHEMERAL_CHANGED,
EPHEMERAL_DEFAULT, EPHEMERAL_SAVE, GROUP_CHANGED_ONLY_ADMINS_CAN_ADD,
GROUP_CHANGED_ONLY_ADMINS_CAN_SEND, GROUP_CHANGED_ALL_MEMBERS_CAN_SEND,
GROUP_CHANGED_ONLY_ADMINS_CAN_EDIT, GROUP_CHANGED_ALL_MEMBERS_CAN_EDIT,
GROUP_ONLY_ADMINS_CAN_SEND, CHANGED_DEVICE, CHANGED_NUMBER_TO, CHANGED_NUMBER_CHATTING_WITH_NEW,
CHANGED_NUMBER_CHATTING_WITH_OLD, STANDARD_CHAT, SENDER_ADDED_TO_CONTACTS, SENDER_IN_CONTACTS,
BUSINESS_OFFICIAL, GROUP_ADDED_TO_COMMUNITY, GROUP_REMOVED_FROM_COMMUNITY,
COMMUNITY_MANAGEMENT_ACTION, COMMUNITY_WELCOME, UI_ELEMENTS, UI_ELEMENTS_QUOTE,
CHAT_ADDED_PRIVACY, CHANNEL_ADDED_PRIVACY, CHANNEL_CREATED, ORDER_MESSAGE, PRODUCT_MESSAGE,
BUSINESS_CHANGED_NAME, USER_JOINED_WHATSAPP, PINNED_MESSAGE, GROUP_NAME_CHANGED,
AI_THIRD_PARTY, NEW_PARTICIPANTS_NEED_ADMIN_APPROVAL, RESET_GROUP_LINK, COMMUNITY_RENAMED,
ANY_COMMUNITY_MEMBER_CAN_JOIN_GROUP, UNKNOWN_MESSAGE, OVER_256_MEMBERS_ONLY_ADMINS_CAN_EDIT,
SECURITY_NOTIFICATIONS_NO_LONGER_AVAILABLE, CONTACTED_FIND_BUSINESSES,
COMMUNITY_CHANGED_ONLY_ADMINS_CAN_ADD, COMMUNITY_CHANGED_ALL_MEMBERS_CAN_ADD,
COMMUNITY_DESCRIPTION_CHANGED, COMMUNITY_NOT_AVAILABLE, GROUP_NOT_PART_OF_COMMUNITY,
GROUP_CHANGED_ADMIN_APPROVAL_OFF, GROUP_CHANGED_ALL_MEMBERS_CAN_ADD,
USER_REQUEST_TO_ADD_TO_GROUP, CHAT_STARTED_FROM_AD, MESSAGE_ASSOCIATION, ADVANCED_PRIVACY_ON,
IGNORE_MESSAGE
```

Para o esquema, preservar o enum original como vocabulário do parser e criar, separadamente, categorias candidatas `MessageContent`, `CallEvent`, `ConversationAdministrationEvent`, `BusinessInteraction`, `PrivacySettingChange`. Não converter cada literal em classe sem analisar as consultas que o produzem.

### 5.2 Origem e emissão

| Caminho | Fonte que explica o registro |
| --- | --- |
| Android antigo | [ExtractorAndroid][wa-old]: `chat_list`/`chat_view`, `messages`, `message_thumbnails`, `messages_quotes`, `group_participants`; caminhos adaptam ausência de colunas/tabelas e registros recuperados. |
| Android novo | [ExtractorAndroidNew][wa-new]: `chat`, `jid`, `message_add_on`, reações, templates/botões, enquetes, ações de participantes, mudanças de número, revogação, produtos/pedidos, ephemeral setting, calls, `jid_map`. [Consultas de complementos][wa-new-queries]. |
| iOS | [ExtractorIOS][wa-ios]: `ZWACHATSESSION`, `ZWAMESSAGE`, `ZWAMEDIAITEM`, `ZWAMESSAGEINFO`, `ZWAGROUPMEMBER`, perfil/push names; há lógica de decodificação e recuperação distinta de Android. |
| Contatos Android | [WAContactsExtractorAndroid][wa-contact-android]: `wa_contacts`, `wa_vnames`, inclusive nome verificado. |
| Contatos iOS | [WAContactsExtractorIOS][wa-contact-ios]: `ZWAADDRESSBOOKCONTACT` ou `ZWAPHONE`/`ZWACONTACT`/`ZWASTATUS`. |

A [projeção de conversa][wa-chat-output] escreve chatId, título, MIME, ID virtual, deleted, hasChildren, participantes, group ID, created/modified a partir de mensagens, isEmpty; o HTML pode ser dividido em subconjuntos de mensagens. A [projeção de mensagem][wa-output] escreve data, corpo, from/to, mediaName/Mime/Size, URL, localização, messageStatus; muda o MIME para attachment quando resolve mídia e para call conforme o tipo, com duration. VCards podem ser emitidos com MIME `text/x-vcard`; não são necessariamente a própria mensagem textual. Reações, enquetes, produtos, templates, citação e edição existem no modelo e/ou relatório mas não são todos projetados como campos separados no método de emissão.

As [contas][wa-account-output] e [contatos][wa-contact-output] geram USER_NAME/PHONE/ACCOUNT/ACCOUNT_TYPE/NOTES, decoded e thumbnail; contato acrescenta CONTACT_OF_ACCOUNT e deleted. O código de [vínculos][wa-links] preserva queries para mídias e hashes compartilhados. Isso requer no grafo relações distintas entre conta local, contato registrado, papel numa mensagem, descritor de mídia e arquivo encontrado.

## 6. Telegram

| Modelo | Campos/semântica explícitos |
| --- | --- |
| [Contact][tg-contact] | id:long, groupId:int, name, lastName, username, phone, avatar, photos:List<PhotoData>, isGroup, isChannel. O mesmo modelo pode representar peers de grupo/canal; não inferir que todo Contact é pessoa. |
| [Chat][tg-chat] | contact, name, isChannel, isGroup, isDeleted, id, messages:ArrayList<MessageMultiMedia>; contém contato/peer remoto. |
| [ChatGroup extends Chat][tg-group] | members:Set<Long>, admins:Set<Long>, participantsCount:int. Count declarado pode ser maior que os IDs conhecidos. |
| [Message][tg-message] | id, mediaHash, mediaItem, mediaName, mediaExt, mediaComment, fromMe, type:String, from:Contact, chat:Chat, data, timeStamp, mediaMime, link, linkImage, thumb, hashThumb, names:List<PhotoData>, mediaSize, toId, latitude:Double, longitude:Double, childPornSets, url, linkTitle, poolData, isDeleted, recoveryString, expiredMedia, selfDestructTimer. |
| [MessageMultiMedia][tg-multi] | Wrapper com id, chat, message:Message, isDeleted, from, fromMe. Delega tempo/localização/destinatário/corpo/tipo ao único Message referenciado; o nome da classe não demonstra coleção de mídias. |
| [PoolData][tg-poll] | Classe no final de Message.java; title:String e options:List<String>. É esse o nome real no código. Não contém votos/identidades de votantes. |
| [PostBoxObject/PostBoxCoding][tg-postbox] | Estruturas/decoder do formato Postbox de iOS. São mecanismo de leitura binária e não classes de domínio equivalentes a Contact/Message. |

O [Extractor][tg-extractor] distingue bancos Android e iOS: Android lê users, chats/dialogs, mensagens/mídias e configurações de grupo/admins; iOS consulta T0 (conta), T2 (contatos), T7 (mensagens), T6 (mídia), T9 (conversas) e decodifica Postbox. As [consultas][tg-queries] documentam essas relações. Interfaces `DecoderTelegramInterface`, `MessageInterface`, `PhotoData` vêm de dependência externa `dpf.ap.gpinf.interfacetelegram`, portanto não se deve atribuir sua implementação ao pacote do clone sem localizar o artefato. A implementação é carregada por reflexão como `telegramdecoder.DecoderTelegram`; decodificação de payload não demonstra, sozinha, decriptação de conversas.

`Message.type` é string; [`MapTypeMSG`][tg-types] converte ações numéricas/iOS e nomes TL/Android para textos localizados: criação de grupo, inclusão/remoção de membro, foto/título, pin, entrada por link, migração grupo↔canal, limpeza de histórico, screenshot, auto remoção, placar de jogo, chamada, pagamento enviado, texto customizado, autorização de bot, valores seguros enviados, peer join, solicitação de telefone, proximidade geográfica, chamada em grupo/convite, tema, entrada por solicitação, cadastro de contato e exclusão de foto. Os códigos 1–25, 30–31 e nomes TL são vocabulário estável de origem mais apropriado que o texto traduzido para rastrear tipos.

A [saída Telegram][tg-output] preserva parent virtual ID, posição, data, from/to e group flag, corpo, localização; examina o Message do wrapper e adiciona linked hash se válido; classifica chamada pelo tipo textual. [Conversas e contatos][tg-parser] têm metadados de participantes/admins e contagem, deleted, thumbnail, USER_ACCOUNT_TYPE. [Conta Android][tg-account-output] escreve USER_ACCOUNT a partir do **username**, enquanto contatos usam o **id numérico** como USER_ACCOUNT. Essa diferença exige normalização explícita: id e username devem ser propriedades identificadoras distintas.

## 7. Threema

| Modelo | Campos |
| --- | --- |
| [ThreemaContact][th-contact] | suffix `@threema.ch`, deviceID, firstName, lastName, nickName, identity, avatar, deleted. |
| [ThreemaAccount extends ThreemaContact][th-account] | isUnknown e métodos de leitura da conta; herda os campos de contato. |
| [Chat][th-chat] | id, groupChat, title, subject, image, contact, participants:Set<ThreemaContact>, messages:List<Message>. |
| [Message][th-message] | id, remoteResource, status:int, text, fromMe, timeStamp, mediaMime, mediaSize, mediaName, mediaDescription, messageType, latitude, longitude, url, thumbnail, data:File, dataName, mediaDuration, messageStatus, childPornSets:Set<String>, mediaItem:IItemReader, mediaQuery. |

`MessageStatus` é `MESSAGE_UNSENT`, `MESSAGE_SENT`, `MESSAGE_DELIVERED`, `MESSAGE_VIEWED`. O [`MessageType` completo][th-enums] contém `TEXT_MESSAGE`, `IMAGE_MESSAGE`, `AUDIO_MESSAGE`, `VIDEO_MESSAGE`, `UNKNOWN_MEDIA_MESSAGE`, `LOCATION_MESSAGE`, `THREEMA_CALL`, `APP_MESSAGE`, `GIF_MESSAGE`, `SELF_ADDED_TO_GROUP`, `SELF_REMOVED_FROM_GROUP`, `SELF_LEFT_GROUP`, `GROUP_NOTE_STARTED`, `GROUP_NOTE_ENDED`, `GROUP_CREATOR_LEFT`, `GROUP_CALL_STARTED`, `GROUP_CALL_ENDED`, `REJECTED_CALL_BUSY`, `REJECTED_CALL_DISABLED`, `REJECTED_CALL_OFF_HOURS`, `WORK_CONSUMER_INFO`, `MISSED_CALL`, `USER_JOINED_GROUP`, `USER_LEFT_GROUP`, `USER_REMOVED_FROM_GROUP`, `URL_MESSAGE`, `GROUP_ICON_CHANGED`, `GROUP_ICON_DELETED`, `GROUP_RENAMED`, `WAITING_MESSAGE`, `REJECTED_CALL`, `REJECTED_CALL_TIMEOUT`, `UNKNOWN_CALL_RESPONSE`, `UNKNOWN_MESSAGE`.

O caminho nativo presente é [`ExtractorIOS`][th-extractor], com `ZCONVERSATION`, `ZCONTACT`, `ZMESSAGE`, `ZIMAGEDATA`, `ZFILEDATA`. Não há ExtratorAndroid no pacote que justifique afirmar cobertura nativa Android. O [parser][th-parser] faz uma passagem de extração de mídia do banco e uma de conversa, com opções próprias. [Saída de mensagens][th-output]: from/to, message body, URL, mediaName/Mime/Size, linked item, thumbnail, localização, messageStatus, MIME call e duration. Os eventos e estados tipados do modelo não são todos campos individuais de índice. Nesse snapshot, `USER_ACCOUNT_TYPE` da mensagem recebe o MIME THREEMA_MESSAGE em vez do nome textual do aplicativo; preservar origem e normalizar em camada explícita.

## 8. Skype

| Modelo | Campos |
| --- | --- |
| [SkypeUser][sk-user] | Interface de acesso ao Skype name e melhor nome. É contrato de apresentação/resolução. |
| [SkypeAccount][sk-account] | id, skypeName, about, mood, moodTimestamp, birthday, profileTimestamp, fullname, avatar, avatarTimestamp, email, phoneHome, phoneOffice, phoneMobile, city, country, province, registrationTimestamp. |
| [SkypeContact][sk-contact] | Id, skypeName, pstnNumber, fullName, city, about, displayName, assignedPhone, avatar, birthday, email, profileDate, avatarDate, lastOnlineDate, lastUsed. |
| [SkypeConversation][sk-chat] | id, creationDate, lastActivity, chatName, displayName, messages:List<SkypeMessage>, participantes:List<String>. |
| [SkypeMessage][sk-message] | id, conteudo, autor, destino, data, conversation, tipo:int, chatMessageStatus:int, SendingStatus:int, fromMe, dataEdicao, editor, idRemoto:int, anexoUri:SkypeMessageUrlFile. |
| [SkypeMessageUrlFile][sk-url] | id:int, localFile, filename, size:int, cacheFile:IItemReader, thumbFile:IItemReader, uri. |
| [SkypeFileTransfer][sk-transfer] | id:int, type:short, status:short, start, accept, finish, from, to, filePath, filename, fileSize:int, bytesTransferred:int, conversation, itemQuery, item:IItemReader. Transferência é objeto próprio, além de mensagem com anexo. |
| [SkypeContactV8][sk-contact-v8] | Herda SkypeContact e acrescenta thumbUrl, JSONdata. |
| [SkypeConversationV14][sk-chat-v14] | Herda SkypeConversation e acrescenta json. |
| [SkypeMessageV12][sk-message-v12] | Herda SkypeMessage e acrescenta JSONdata. |

[`SkypeMessage`][sk-message] declara constantes de tipo: POSTED_TEXT=61, POSTED_EMOTE=60, POSTED_CONTACTS=63, POSTED_VOICE_MESSAGE=67, POSTED_FILE=68, HAS_BIRTHDAY=110, ADDED_CONSUMERS=10, BLOCKED=53, INVITE_SENT=50, INVITE_ACCEPT=51, CALL_START=30, CALL_END=39, além de SE_MSG_NAO_ENVIADA=1. Não são subclasses. Os getters de enviado/recebido interpretam os inteiros de status; conservar os valores brutos.

[`SkypeSqlite`][sk-sqlite] consulta Accounts, Contacts, Conversations/Messages/Chats, Participants, Transfers e relaciona documents/cache/asset por URI. [`SkypeSqliteV12`][sk-sqlite-v12] usa internaldata, profilecachev8, messagesv12, conversationsv14/v13 e JSON; as mesmas classes-base não garantem campos com igual disponibilidade entre versões. A [`SkypeStorageFactory`][sk-factory] seleciona a implementação pela detecção do banco/MIME.

Na [saída][sk-output], mensagem tem from/to, corpo, data, messageStatus, sendingStatus, modified para edição, parent virtual ID e posição. Com URI resolvida vira MIME attachment e linked item. Transferências são emitidas com from/to, início/fim e vínculo ao arquivo, compartilhado quando aplicável. [Contatos e conta][sk-parser] têm USER_ACCOUNT_TYPE, USER_ACCOUNT, USER_NAME, telefones, e-mail, data de nascimento, endereço/notas e thumbnail. Eventos de chamada ficam representados pelos tipos de mensagem e pelo corpo/relatório; não há no pacote uma classe SkypeCall equivalente a SkypeFileTransfer.

## 9. Discord: DTO JSON, cache e projeção

O [parser][dc-parser] procura registros de cache Chromium e conteúdo JSON de endpoints Discord, correlaciona conta, avatar, stickers e anexos com outros itens do caso. A presença de um DTO no pacote não assegura que todo seu campo seja indexado ou exibido; a projeção de mensagem é consideravelmente menor.

| DTO/modelo | Campos explicitamente declarados |
| --- | --- |
| [DiscordRoot][dc-root] | id, type:int, messageContent (`content`), channel_id, author, referencedMessage, messageReference, activity, attachments[], embeds[], stickers[], mentions[], mention_roles:List<Object>, mention_everyone, pinned, tts, timestamp, editedTimestamp, flags:int, reactions[], call, webhookId, components:List<Object>. Representa uma mensagem; Root não significa conversa. |
| [DiscordReferencedMessage][dc-referenced] | id, type, messageContent, channel_id, author, messageReference, attachments[], embeds[], mentions[], mention_roles[], mention_everyone, pinned, tts, timestamp, editedTimestamp, flags, reactions[], call, webhookId, components[]. DTO separado, sem herança de DiscordRoot. |
| [DiscordMessageReference][dc-reference] | channel_id, guild_id, message_id. Permite referência sem cópia integral do alvo. |
| [DiscordAuthor][dc-author] | id, username, email, phone, avatar, avatarBytes, discriminator, public_flags, bot, name, url, icon_url, proxy_icon_url. Também reutilizado como author em embed. |
| [DiscordMention][dc-mention] | id, username, avatar, discriminator, public_flags, bot. Papel de menção, distinto de remetente. |
| [DiscordAttachment][dc-attachment] | id, filename, size:int, url, proxy_url, width, height, ephemeral, content_type, mediaHash, childPornSets. Hash/classificação são enriquecimento local. |
| [DiscordReaction][dc-reaction] | emoji:DiscordEmoji, count:int, me:boolean. Count é agregado e me é relativo à conta; não são lista de reatores. |
| [DiscordEmoji][dc-emoji] | animated:boolean, id:long, name. |
| [DiscordCall][dc-call] | participants:List<String>, endedTimestamp:Date. |
| [DiscordActivity][dc-activity] | type:String, party_id:String. |
| [DiscordSticker][dc-sticker] | id, name, formatType e hash:String (package-private), exposto por getMediaHash/setMediaHash; hash é preenchido pela correlação do parser com mídia do caso. |
| [DiscordEmbed][dc-embed] | type, description, fields[], author, thumbnail, footer, url, title, color:int, provider, video, image, timestamp. |
| [DiscordField][dc-field] | name, value, inline. Campo do embed. |
| [DiscordFooter][dc-footer] | text, proxyIconURL, iconURL. |
| [DiscordProvider][dc-provider] | name, url. |
| [DiscordThumbnail][dc-thumb] | url, proxy_url, width, height. |
| [DiscordImage][dc-image] | url, proxy_url, width, height. |
| [DiscordVideo][dc-video] | url, width, height, proxy_url. |

A [emissão][dc-output] escreve MESSAGE_DATE/BODY, USER_NAME, PARTICIPANTS, parent virtual ID e posição, from/to inferidos pelo conjunto de autores, decoded; classifica anexo se há hash de mídia encontrado e chamada se call não é nulo; inclui CallDetails e EndTime. O conjunto de autores das mensagens recuperadas é usado para derivar participantes/destinatários: não é a lista autoritativa de membros de canal/guild. IDs guild/channel/message de referência, flags, objetos de embed, reações e componentes devem ser catalogados a partir do JSON/DTO, sem alegar que já sejam propriedades indexadas separadas.

## 10. E-mail e armazenamentos de mensagens

### 10.1 Caminhos de parser

| Parser | Entrada e estrutura | Projeção/limites |
| --- | --- | --- |
| [RFC822Parser][mail-rfc] | `message/rfc822`, emlx e variantes parcial/Mac; MIME4J e partes MIME | From, To/Cc/Bcc, subject, date, raw headers, body preview, attachment count; partes MIME viram itens com content type/encoding/name e MESSAGE_IS_ATTACHMENT. Diferencia conteúdo textual usado como corpo de anexos. |
| [MSGParser][mail-msg] | MSG Outlook; estende OfficeParser da dependência Tika | Delega o conteúdo a OfficeParser e envolve EmbeddedDocumentExtractor para marcar/countar anexos. A classe IPED não contém uma classe Java própria com todos os campos MSG. |
| [MboxParser][mail-mbox] | `application/mbox`; múltiplas mensagens | Divide armazenamento em mensagens RFC822 e preserva subject/tipos de saída; mailbox não é a própria mensagem. |
| [IncrediMailParser][mail-incredi] | `application/x-incredimail` | Separa mensagens e as encaminha como RFC822; propriedades finais vêm também desse parser delegado. |
| [OutlookDBXParser][mail-dbx] | Armazenamento Outlook Express DBX e parser de biblioteca | Decora EmbeddedDocumentExtractor para identificar filhos RFC822. |
| [OutlookPSTParser][mail-pst] | `application/vnd.ms-outlook-pst`; java-libpst | Pastas com IDs virtuais/hierarquia; mensagens, contatos, anexos e objetos não-e-mail. Corpo HTML/texto vira preview; raw headers e importance. |
| [LibpffPSTParser][mail-libpff] | PST via ferramenta/libpff, incluindo recuperação conforme configuração | Reconstrói pastas, mensagens, contatos e anexos; marca deleted quando aplicável. Pode ficar desabilitado quando dependência não está disponível. |
| [Win10MailParser][mail-win] | `application/x-win10-mail-db`; ESE/Windows Mail | Store, Folder, Message, Recipient, Attachment, Contact, Appointment. Correlaciona corpo/arquivo externo ao banco e emite itens derivados; muitos campos são só HTML. |
| [UfedEmailParser][uf-email-parser] | `application/x-ufed-email` e Email em openContainer | Handler normaliza metadados e parser gera visualização/anexos; classe Email já descrita acima. |

No [RFC822Parser][mail-rfc], cabeçalhos não previstos permanecem sob MESSAGE_RAW_HEADER_PREFIX. Endereços podem ser formatados como nome+mailbox e faltar componentes separados. Corpo indexado pode ser preview; não confundir com o conteúdo MIME integral. Anexo inline, arquivo anexado e parte alternativa de corpo são papéis diferentes no multipart, ainda que compartilhem o mecanismo de parser embutido.

O [OutlookPSTParser][mail-pst-objects] trata `PSTContact` explicitamente e para outros `PSTObject` usa reflexão de getters para renderizar HTML. Para contato, projeta account, nomes, e-mails, telefones, endereços, aniversário, organização, URLs e notas. Outros objetos PST podem possuir compromissos, tarefas ou outras propriedades pela biblioteca; o código genérico não declara um esquema tipado completo para eles. A [emissão de e-mail/anexo PST][mail-pst-output] preserva sender/recipients, subject/date, body, count, IDs e raw headers; os campos de objeto renderizados por reflexão não se tornam automaticamente metadados individuais.

### 10.2 Todos os modelos Win10 Mail

Todos herdam [`AbstractEntry.rowId:int`][win-base]. Os campos que aparecem apenas em HTML continuam relevantes para o esquema e devem ser extraídos da estrutura original quando a implementação do grafo for feita.

| Modelo | Campos e referências |
| --- | --- |
| [StoreEntry][win-store] | displayName, address, protocol, synchOptionFlags:long, downloadNewEmailMins:long, downloadEmailFromDays:long, incomingEmailServer, outgoingEmailServer, outgoingEmailServerUsername, contactsServer, calendarServer. |
| [FolderEntry][win-folder] | storeId:int, parentFolderID:int, displayName, createTime:Date, allIds:List<Integer>; conserva IDs que representam a pasta, além do ID pai. |
| [MessageEntry][win-message] | storeId:int, conversationId:long, parentFolderId:int, messageSize:long, noOfAttachments:int, msgAbstract, subject, senderName, senderEmailAddress, msgDeliveryTime:Date, lastModifiedTime:Date, body, bodyFound:boolean, bodyOriginalPath, categoryNumber:char fixado em `'3'` (marcador técnico). |
| [RecipientEntry][win-recipient] | messageId:long, displayName, emailAddress, type:RecipientType. Enum exato: FROM, TO, CC, BCC. |
| [AttachmentEntry][win-attachment] | messageId:long, attachSize:long, attachCID, fileName, originalFileName, item:IItemReader, mimeTag, received:Boolean, caseQuery. |
| [ContactEntry][win-contact] | storeId:int, displayName, firstName, lastName, email, emailWork, emailOther, phone, workPhone, address, hasName:boolean, parentFolderId:int. |
| [AppointmentEntry][win-appointment] | storeId:int, parentFolderId:int, body, bodyFound, eventName, location, repeat:boolean, allDay:boolean, status:long, reminderTimeMin:long, organizer, account, link, durationMin:long, startTime:Date, additionalPeople:String, response:ResponseType, updateCount:long, bodyOriginalPath. Enum ResponseType: ACCEPTED, DECLINED, TENTATIVE, AWAITING. |

As [tabelas do leitor ESE][win-tables] atribuem valores às entradas por códigos de coluna definidos em [`ColumnCodes`][win-columns]; são o caminho para rastrear campo semântico→coluna binária do banco. As relações explícitas usam storeId, parentFolderId, messageId e conversationId; manter namespace do store/banco e não promover rowId a chave global.

Na [saída de mensagens/anexos][win-output], há Message-StoreId, Message-ConversationId, OriginalBodyPath, from/to/cc/bcc, date, attachment count, linked items e AttachmentMime/Cid/Size, IDs virtuais e flag attachment. Na [saída de contato/compromisso][win-presentation], `StoreId`, ID virtual, título e MIME são metadados; nome/email/telefone/endereço do contato e organizador/local/duração/resposta do compromisso são principalmente pares renderizados no HTML. Portanto, um coletor limitado a Metadata perderia boa parte desse domínio.

### 10.3 vCard e perda de granularidade

[`VCardParser`][vcard] lê `Ezvcard.parse(text).all()`, chama extractMetadata para **cada cartão no mesmo Metadata** e produz HTML com todos os cartões. O nome usa FormattedName, depois StructuredName (given/additional/family), depois nickname. Projeta telefone, e-mail, endereço formatado, organizações, notas, URLs, data e primeira foto com bytes. Tipos/rótulos dos telefones, componentes do endereço e agrupamento por cartão não são preservados como estruturas individuais na projeção.

Uma peculiaridade verificável: na ausência de BDAY, ANNIVERSARY é escrito em USER_BIRTH. Para o grafo, manter `birthDate` e `anniversaryDate` separados a partir da fonte vCard; não reproduzir essa sobrecarga sem indicar a transformação. Não unir nomes/e-mails de múltiplos cartões em uma única pessoa por estarem no mesmo item de arquivo.

## 11. Relações candidatas para o esquema do grafo

As linhas abaixo são **propostas de schema**, sustentadas pelas relações de código. Ainda não são uma ontologia implementada nem imposições de cardinalidade.

| Relação candidata | Domínio → alvo | Evidência no código e qualificador necessário |
| --- | --- | --- |
| `hasMessage` | Conversation → CommunicationEvent | [UFED Chat][uf-chat], [WA Chat][wa-chat], [SkypeConversation][sk-chat]; incluir origem, ID da conversa e fragmento de prévia. |
| `hasParticipation` | CommunicationEvent/Conversation → Participation | [Party][uf-party], [Message handlers][uf-message-output]; papel from/to/cc/bcc/admin/owner, timestamps de entrega/leitura, identificador declarado. |
| `identifiesAccount` | Participation → ApplicationAccount | [PartyHandler][uf-party-handler], [WAContact][wa-contact], [Skype account/contact][sk-account]; resolução pode ficar pendente/ambígua. |
| `registeredContactOf` | ContactRecord → ApplicationAccount | [WhatsApp contato][wa-contact-output], [Skype contato][sk-parser]; contato registrado não é participação observada numa conversa. |
| `hasAttachmentDescriptor` | CommunicationEvent → AttachmentDescriptor | [UFED InstantMessage/Email][uf-message], [DiscordAttachment][dc-attachment]; manter ordem/ID da fonte. |
| `resolvesToFile` | AttachmentDescriptor → EvidenceItem | [AttachmentHandler][uf-attachment-handler], [SkypeMessageUrlFile][sk-url]; registrar método file_id/path/hash/query, sucesso e evidência. |
| `quotes` / `repliesTo` / `forwards` | CommunicationEvent → CommunicationEvent ou MessageReference | [UFED quoted/reply][uf-quote], [WA Message][wa-message], [DiscordMessageReference][dc-reference]; referência pode não resolver. |
| `hasReaction` | CommunicationEvent → ReactionEvent/ReactionAggregate | [MessageAddOn][wa-addon] tem ator e tempo; [DiscordReaction][dc-reaction] tem count/me. São níveis de detalhe diferentes. |
| `hasPoll` / `hasOption` | CommunicationEvent → Poll → PollOption | [WA PollOption][wa-poll], [Telegram PoolData][tg-poll]; total de votos só onde presente. |
| `hasLocationAssertion` | CommunicationEvent → LocationAssertion | [UFED Coordinate][uf-coordinate], [mensagem WA][wa-message]; separar coordenadas compartilhadas e local inferido/extraído de arquivo. |
| `hasBusinessObject` | CommunicationEvent → Product/Order/Template | [WA Product][wa-product], [queries produto/pedido][wa-new-queries]; nome de tipo ORDER_MESSAGE não assegura objeto Order Java distinto. |
| `recordsAdministrationEvent` | Conversation → AdministrationEvent | [WA enum][wa-enums], [Telegram MapTypeMSG][tg-types], [UFED ChatActivity][uf-activity]; ator, alvo, ação e tempo podem estar incompletos. |
| `recordsCall` | Conversation/Account → CallEvent | [WA/Threema Message][wa-message], [DiscordCall][dc-call], [Skype tipos][sk-message], [UFED genérico][uf-factory]; duração/unidade/status dependem do parser. |
| `recordsTransfer` | Account/Conversation → FileTransfer | [SkypeFileTransfer][sk-transfer]; timestamps start/accept/finish e bytesTransferred distintos. |
| `storedInFolder` / `belongsToStore` | MailObject → Folder → MailStore | [PST IDs][mail-pst], [Win10 entries][win-folder]; IDs escopados ao banco. |
| `recordsAppointment` | Store/Folder → Appointment | [Win10 AppointmentEntry][win-appointment]; additionalPeople é texto bruto, não lista confiável de participantes. |
| `hasIdentifierAssertion` | Account/ContactRecord → IdentifierAssertion | [ContactEntry][uf-contact-entry], [WA JID/LID][wa-contact], [Telegram Contact][tg-contact]; conservar namespace, tipo, valor e origem. |

## 12. Cobertura, perdas e correções do overview anterior

Este documento cobre todos os modelos de domínio declarados nos pacotes `ufed/model`, `ufed/reference`, `discord/json`, `mail/win10/entries` e os modelos centrais dos parsers nativos WhatsApp/Telegram/Threema/Skype desse snapshot, além dos parsers de e-mail e vCard. Decodificadores, classes de relatório, fábricas, wrappers de deduplicação e biblioteca de cache foram distinguidos de entidades de domínio. O fato de o catálogo listar um campo não significa que ele esteja populado por todas as versões de banco nem que seja indexado como campo independente.

Pontos que precisam orientar o próximo artefato executável de schema:

- **Extensibilidade UFED:** `GenericModel`, fields/attributes/otherModelFields e tipo aberto de ContactEntry exigem extensão para propriedades e tipos não enumerados. [Fábrica][uf-factory].
- **Objeto versus índice:** WhatsApp e Discord contêm muitas relações que o método de saída não normaliza em Metadata; Win10 e objetos PST genéricos têm propriedades apenas em apresentação. [WhatsApp][wa-output], [Discord][dc-output], [Win10][win-presentation], [PST][mail-pst-objects].
- **Representações de anexo:** mensagem com mídia vinculada, descritor de anexo, arquivo extraído e arquivo já indexado são estruturas diferentes. [UFED emissão][uf-message-parser], [WhatsApp saída][wa-output].
- **Fontes nativas versus UFED:** uma prévia UFED de Signal/Viber/Instagram não constitui parser nativo de cada aplicativo. [Mapa de apresentação][uf-chat-apps].
- **Normalizações com perda/defeito:** Cc/Bcc no EmailHandler UFED, aniversário vCard, agrupamento de vários cartões, Telegram account username versus contact numeric ID, fallback UFED de destinatários e USER_ACCOUNT_TYPE Threema estão documentados com os locais exatos acima. Não devem virar regras semânticas do grafo.
- **Chamadas e eventos:** vários aplicativos os colocam no mesmo modelo de Message, com enum/código de ação; o esquema deve preservar esses discriminadores e permitir especialização posterior, sem supor subclasses inexistentes.
- **Proveniência:** cada futura definição de classe/propriedade/relação deve manter a cadeia parser→modelo→campo/getter→escrita/uso→commit, com `origin-only`, `in-memory`, `metadata`, `presentation`, `derived` ou combinação desses estados.

## Referências de código fixadas no snapshot

[extra]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L1
[uf-factory]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/ufed/UfedModelHandler.java#L187-L372
[uf-reader]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1529-L1569
[uf-sms]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1172-L1235
[uf-base]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/BaseModel.java#L24-L235
[uf-generic]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/GenericModel.java#L6-L13
[uf-accountable]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Accountable.java#L13-L49
[uf-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Contact.java#L13-L40
[uf-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/UserAccount.java#L8-L21
[uf-contact-entry]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactEntry.java#L8-L27
[uf-photo]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ContactPhoto.java#L12-L43
[uf-party]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Party.java#L15-L81
[uf-chat]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Chat.java#L19-L125
[uf-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessage.java#L19-L223
[uf-extra-data]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/InstantMessageExtraData.java#L12-L53
[uf-label]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/MessageLabel.java#L8-L25
[uf-forward]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ForwardedMessageData.java#L8-L27
[uf-quote]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/QuotedMessageData.java#L6-L18
[uf-reply]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ReplyMessageData.java#L5-L24
[uf-activity]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/ChatActivity.java#L9-L31
[uf-attachment]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Attachment.java#L14-L114
[uf-coordinate]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Coordinate.java#L11-L40
[uf-email]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/Email.java#L11-L49
[uf-key]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/KeyValueModel.java#L8-L25
[uf-jump]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/model/JumpTarget.java#L12-L56
[uf-base-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L128-L286
[uf-chat-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L40-L128
[uf-message-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L58-L205
[uf-accountable-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L24-L83
[uf-contact-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactHandler.java#L24-L102
[uf-account-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/UserAccountHandler.java#L12-L45
[uf-photo-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ContactPhotoHandler.java#L13-L36
[uf-activity-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L10-L49
[uf-party-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L26-L109
[uf-email-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L30-L102
[uf-attachment-handler]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AttachmentHandler.java#L20-L98
[uf-ref-base]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/AbstractReferencedItem.java#L5-L17
[uf-ref-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedAccountable.java#L7-L28
[uf-ref-file]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedFile.java#L14-L71
[uf-ref-location]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/reference/ReferencedLocation.java#L8-L53
[uf-chat-apps]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L48-L80
[uf-chat-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L142-L259
[uf-message-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L118-L269
[uf-email-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L62-L170
[party-factory]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L1-L43
[wa-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L101-L255
[wa-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/Message.java#L26-L85
[wa-enums]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/Message.java#L696-L706
[wa-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WAContact.java#L3-L178
[wa-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WAAccount.java#L25-L135
[wa-directory]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WAContactsDirectory.java#L1-L44
[wa-chat]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/Chat.java#L12-L174
[wa-addon]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/MessageAddOn.java#L5-L69
[wa-template]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/MessageTemplate.java#L6-L46
[wa-product]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/MessageProduct.java#L3-L37
[wa-poll]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/PollOption.java#L3-L19
[wa-dedup]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/MessageWrapperForDuplicateRemoval.java#L13-L69
[wa-old]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/ExtractorAndroid.java#L691-L810
[wa-new]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/ExtractorAndroidNew.java#L132-L419
[wa-new-queries]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/ExtractorAndroidNew.java#L1115-L1285
[wa-ios]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/ExtractorIOS.java#L1839-L1921
[wa-contact-android]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WAContactsExtractorAndroid.java#L20-L100
[wa-contact-ios]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WAContactsExtractorIOS.java#L19-L112
[wa-chat-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L313-L387
[wa-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1028-L1137
[wa-links]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1140-L1179
[wa-account-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L838-L858
[wa-contact-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1311-L1334
[tg-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L72-L237
[tg-extractor]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Extractor.java#L73-L159
[tg-queries]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Extractor.java#L760-L797
[tg-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Contact.java#L27-L197
[tg-chat]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Chat.java#L27-L110
[tg-group]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/ChatGroup.java#L24-L73
[tg-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Message.java#L32-L62
[tg-multi]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/MessageMultiMedia.java#L5-L89
[tg-poll]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/Message.java#L323-L342
[tg-postbox]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/PostBoxCoding.java#L1
[tg-types]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/MapTypeMSG.java#L25-L166
[tg-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L257-L331
[tg-account-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L446-L484
[th-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L76-L225
[th-extractor]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ExtractorIOS.java#L326-L346
[th-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaContact.java#L3-L106
[th-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaAccount.java#L11-L80
[th-chat]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/Chat.java#L12-L114
[th-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/Message.java#L15-L39
[th-enums]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/Message.java#L232-L238
[th-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L332-L414
[sk-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L54-L321
[sk-factory]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeStorageFactory.java#L14-L83
[sk-sqlite]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeSqlite.java#L175-L724
[sk-sqlite-v12]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/v8/SkypeSqliteV12.java#L76-L383
[sk-user]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeUser.java#L3-L9
[sk-account]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeAccount.java#L5-L24
[sk-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeContact.java#L11-L27
[sk-chat]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeConversation.java#L14-L88
[sk-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeMessage.java#L11-L179
[sk-url]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeMessageUrlFile.java#L12-L88
[sk-transfer]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeFileTransfer.java#L14-L160
[sk-contact-v8]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/v8/SkypeContactV8.java#L5-L26
[sk-chat-v14]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/v8/SkypeConversationV14.java#L5-L15
[sk-message-v12]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/v8/SkypeMessageV12.java#L5-L16
[sk-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L177-L285
[dc-parser]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L113-L335
[dc-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L337-L395
[dc-root]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordRoot.java#L13-L83
[dc-referenced]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordReferencedMessage.java#L7-L75
[dc-reference]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordMessageReference.java#L5-L45
[dc-author]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordAuthor.java#L8-L47
[dc-mention]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordMention.java#L9-L28
[dc-attachment]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordAttachment.java#L13-L45
[dc-reaction]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordReaction.java#L9-L19
[dc-emoji]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordEmoji.java#L9-L19
[dc-call]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordCall.java#L13-L60
[dc-activity]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordActivity.java#L9-L39
[dc-sticker]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordSticker.java#L5-L46
[dc-embed]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordEmbed.java#L11-L51
[dc-field]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordField.java#L9-L44
[dc-footer]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordFooter.java#L9-L45
[dc-provider]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordProvider.java#L9-L33
[dc-thumb]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordThumbnail.java#L9-L55
[dc-image]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordImage.java#L8-L55
[dc-video]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/json/DiscordVideo.java#L9-L55
[mail-rfc]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L85-L461
[mail-msg]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MSGParser.java#L19-L73
[mail-mbox]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L55-L157
[mail-incredi]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/IncrediMailParser.java#L53-L237
[mail-dbx]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookDBXParser.java#L24-L97
[mail-pst]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L91-L319
[mail-pst-objects]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L323-L428
[mail-pst-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L440-L711
[mail-libpff]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L51-L121
[mail-win]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L99-L169
[win-base]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/AbstractEntry.java#L3-L17
[win-store]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/StoreEntry.java#L3-L14
[win-folder]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/FolderEntry.java#L9-L67
[win-message]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/MessageEntry.java#L8-L24
[win-recipient]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/RecipientEntry.java#L3-L53
[win-attachment]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/AttachmentEntry.java#L5-L14
[win-contact]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/ContactEntry.java#L3-L15
[win-appointment]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/entries/AppointmentEntry.java#L5-L196
[win-tables]: https://github.com/sepinf-inc/IPED/tree/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/tables
[win-columns]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/ColumnCodes.java#L1
[win-output]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L631-L787
[win-presentation]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L418-L524
[vcard]: https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L82-L164
