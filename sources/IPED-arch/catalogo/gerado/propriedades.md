# Dicionário de propriedades e pontos de escrita

Agrupa constantes públicas do núcleo e chamadas sintáticas de set/add/remove/setExtraAttribute. Expressões não resolvidas permanecem com prefixo `expression:`. `set` e `add` indicam operação no código, não cardinalidade universal. Chaves dinâmicas e de bibliotecas externas não podem ser fechadas por esta análise.

## `:id`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_SUFFIX_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L60)

## `:name`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_SUFFIX_NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L61)

## `:phoneNumber`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_SUFFIX_PHONE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L62)

## `:username`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_SUFFIX_USERNAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L63)

## `CallDetails`

- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `d.getCall().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L387)

## `CarvedBy`

- Declaração `iped.properties.ExtraProperties.CARVEDBY_METADATA_NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L165)
- `iped.carvers.standard.AbstractCarver::carveFromHeader` · `offsetFile.getMetadata().add` · `this.getClass().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L113)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `this.getClass().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L201)

## `CarvedOffset`

- Declaração `iped.properties.ExtraProperties.CARVEDOFFSET_METADATA_NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L167)
- `iped.carvers.standard.AbstractCarver::carveFromHeader` · `offsetFile.getMetadata().add` · `Long.toString(offsetFile.getFileOffset())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-carvers/iped-carvers-impl/src/main/java/iped/carvers/standard/AbstractCarver.java#L114)

## `Communication:`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L65)

## `Communication:ChannelAdmins`

- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.add` · `e.getContact(id).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L217)

## `Communication:Date`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_DATE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L73)
- Declaração `iped.properties.ExtraProperties.MESSAGE_DATE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L75)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().set` · `date` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L951)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `d.getTimestamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L353)
- `iped.parsers.mail.LibpffPSTParser::writeHeader` · `metadata.set` · `df.parse(value.substring(0, value.length() - 14))` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L518)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `date` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L518)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.set` · `dateField.getDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L323)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `sent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L697)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `sm.getData()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L207)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `t.getStart()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L252)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L268)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L352)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.set` · `date` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L269)
- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.set` · `metadata.get(TikaCoreProperties.CREATED)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L569)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1050)

## `Communication:Direction`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_DIRECTION` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L67)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_OUTGOING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L58)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_INCOMING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L60)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_INCOMING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L64)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_OUTGOING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L76)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_INCOMING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L78)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `ConversationConstants.DIRECTION_INCOMING` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L82)

## `Communication:From`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_FROM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L69)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L983)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillMissingInfo` · `item.getMetadata().set` · `likelyMsisdn` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1215)

## `Communication:Participants`

- Declaração `iped.properties.ExtraProperties.PARTICIPANTS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L77)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.add` · `participants.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L356)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.add` · `e.getContact(id).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L214)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.add` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L282)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.add` · `member.getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L286)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.add` · `c.getContact().getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L291)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.add` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L344)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.add` · `formatContact(member, cache)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L348)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.add` · `formatContact(c.getRemote(), cache)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L354)

## `Communication:ParticipantsCount`

- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.add` · `String.valueOf(participantsCount)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L222)

## `Communication:To`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_TO` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L71)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L985)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillMissingInfo` · `item.getMetadata().set` · `toList.get(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1194)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillMissingInfo` · `item.getMetadata().set` · `parentChat.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1196)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillMissingInfo` · `item.getMetadata().set` · `likelyMsisdn` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1212)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `new ChatHandler(model.getChat()).getTitle(false, false)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L116)

## `Communication:To:id`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `chatId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L120)

## `Communication:To:name`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L125)

## `Communication:isEmpty`

- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Boolean.valueOf(isEmpty).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L377)

## `Conversation:`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L42)

## `Conversation:Account`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_ACCOUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L46)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `model.getAccount()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L72)

## `Conversation:Account:id`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `a.getUserID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L74)

## `Conversation:Account:name`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `a.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L75)

## `Conversation:Account:phoneNumber`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `a.getPhoneNumber()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L76)

## `Conversation:Account:username`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `a.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L77)

## `Conversation:Admins`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_ADMINS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L54)

## `Conversation:Admins:count`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `Long.toString(groupAdminsCount)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L99)

## `Conversation:Name`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L48)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `model.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L65)

## `Conversation:Participants`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_PARTICIPANTS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L56)

## `Conversation:Participants:count`

- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.add` · `Integer.toString(model.getParticipants().size())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L85)

## `Conversation:Type`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L50)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `model.getChatType()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L61)

## `Conversation:id`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L44)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `model.getFieldId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L58)

## `Conversation:isOwnerAdmin`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_IS_OWNER_ADMIN` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L52)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L104)

## `Conversation:messagesCount`

- Declaração `iped.properties.ExtraProperties.CONVERSATION_MESSAGES_COUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L58)
- `iped.parsers.ufed.handler.ChatHandler::fillMetadata` · `metadata.set` · `(int)model.getMessages().stream().filter((m)->!m.isSystemMessage()).count()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatHandler.java#L69)

## `EndTime`

- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `DateUtil.dateToString(d.getCall().getEndedTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L389)

## `File Modified Date`

- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L353)

## `File Name`

- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L156)
- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L352)

## `File Size`

- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L157)
- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L354)

## `GroupID`

- Declaração `iped.properties.ExtraProperties.GROUP_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L79)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.add` · `"Conversation_" + c.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L288)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.add` · `c.getRemote().getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L351)

## `Indexer-Content-Type`

- `iped.engine.task.ParsingTask::fillMetadata` · `metadata.set` · `evidence.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L278)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L153)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `downloadsMetadata.add` · `CHROME_DOWNLOADS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L117)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `CHROME_DOWNLOADS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L140)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `historyMetadata.add` · `CHROME_HISTORY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L161)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.add` · `CHROME_HISTORY_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L184)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `searchesMetadata.add` · `CHROME_SEARCHES.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L201)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `historyMetadata.add` · `EDGE_HISTORY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L156)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.add` · `EDGE_HISTORY_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L177)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `bookmarksMetadata.add` · `MOZ_BOOKMARKS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L109)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `MOZ_BOOKMARKS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L131)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `historyMetadata.add` · `MOZ_HISTORY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L149)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `MOZ_HISTORY_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L171)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `downloadsMetadata.add` · `MOZ_DOWNLOADS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L189)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `MOZ_DOWNLOADS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L211)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `historyMetadata.add` · `SAFARI_HISTORY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L112)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `SAFARI_HISTORY_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L135)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `downloadMetadata.add` · `SAFARI_DOWNLOADS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L158)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `SAFARI_DOWNLOADS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L181)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `bookmarkMetadata.add` · `SAFARI_DOWNLOADS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L210)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `SAFARI_DOWNLOADS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L233)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `historyMetadata.add` · `SAFARI_HISTORY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L96)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `SAFARI_HISTORY_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L119)
- `iped.parsers.database.EDBParser::parse` · `tableMetadata.set` · `"application/x-webcache-table"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L130)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.set` · `CHAT_MIME_TYPE_HTML` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L238)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `DISCORD_ACCOUNT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L323)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `MSG_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L352)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `ATTACH_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L379)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `CALL_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L386)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `metadataHistory.add` · `EVENT_TRANSCRIPT_HIST.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L152)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `inventoryAppsMeta.add` · `EVENT_TRANSCRIPT_INVENTORY_APP.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L191)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `appInteractMeta.add` · `EVENT_TRANSCRIPT_APP_INTERACT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L229)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `devicesMeta.add` · `EVENT_TRANSCRIPT_DEVICES.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L267)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `censusMeta.add` · `EVENT_TRANSCRIPT_CENSUS.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L305)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `networkingMeta.add` · `EVENT_TRANSCRIPT_NETWORKING.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L342)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `EVENT_TRANSCRIPT_HIST_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L439)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.add` · `EVENT_TRANSCRIPT_INVENTORY_APP_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L463)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `EVENT_TRANSCRIPT_APP_INTERACT_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L484)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `EVENT_TRANSCRIPT_DEVICES_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L508)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `EVENT_TRANSCRIPT_CENSUS_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L532)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `EVENT_TRANSCRIPT_NETWORKING_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L549)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `EVTX_RECORD_MIME_TYPE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L134)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.set` · `EVTX_RECORD_MIME_TYPE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L156)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `GDRIVE_CLOUD_GRAPH_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L141)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `GDRIVE_SNAPSHOT_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L130)
- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `TABLE_REPORT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L85)
- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `OutlookPSTParser.OUTLOOK_MSG_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L288)
- `iped.parsers.mail.LibpffPSTParser::writeOtherProps` · `metadata.set` · `OutlookPSTParser.OUTLOOK_CONTACT_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L382)
- `iped.parsers.mail.MboxParser::getMailMetadata` · `finalMetadata.set` · `"message/rfc822"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L152)
- `iped.parsers.mail.OutlookDBXParser$EmbeddedDocumentExtractorDecorator::parseEmbedded` · `metadata.set` · `"message/rfc822"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookDBXParser.java#L91)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `OUTLOOK_CONTACT_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L335)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `OUTLOOK_MSG_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L356)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `OUTLOOK_MSG_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L465)
- `iped.parsers.mail.win10.Win10MailParser::parse` · `metadataStore.add` · `WIN10_MAIL_STORE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L240)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `WIN10_MAIL_APPT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L425)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.set` · `WIN10_MAIL_CONTACT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L479)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `WIN10_MAIL_MSG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L632)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.add` · `WIN10_MAIL_ATTACH.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L779)
- `iped.parsers.misc.MultipleParser::getNewMetadata` · `newMetadata.set` · `metadata.get(StandardParser.INDEXER_CONTENT_TYPE)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L160)
- `iped.parsers.misc.OFCParser::parse` · `meta.set` · `MediaType.parse("application/vnd.ms-excel").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L379)
- `iped.parsers.misc.OFXParser::parse` · `meta.set` · `MediaType.parse("application/vnd.ms-excel").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1171)
- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.add` · `APPLE_LOCATION.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L320)
- `iped.parsers.registry.RegRipperParser::runCmdAndCreateReport` · `reportMetadata.set` · `"application/x-windows-registry-report"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L243)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `"text/html"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L88)
- `iped.parsers.registry.keys.CertificateKeyParser::parseCertificateKey` · `kmeta.set` · `MediaType.application("pkix-cert").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L78)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `"text/html"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L51)
- `iped.parsers.security.KeystoreParser::parseCertificate` · `kmeta.set` · `MediaType.application("pkix-cert").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L162)
- `iped.parsers.security.KeystoreParser::parsePKCS7` · `kmeta.set` · `MediaType.application("pkcs7-signature").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L179)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `CONTACT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L125)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `CONVERSATION_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L178)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `MESSAGE_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L200)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `ATTACHMENT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L222)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `FILETRANSFER_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L241)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `ACCOUNT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L292)
- `iped.parsers.standard.StandardParser::parse` · `metadata.set` · `contentType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L234)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `TELEGRAM_CONTACT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L148)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `TELEGRAM_CHAT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L206)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `TELEGRAM_MESSAGE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L264)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `TELEGRAM_ATTACHMENT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L309)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `TELEGRAM_CALL.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L323)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `TELEGRAM_CONTACT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L357)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `TELEGRAM_ACCOUNT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L464)
- `iped.parsers.threema.ThreemaParser::extractChatList` · `metadata.set` · `extractorIOSFactory.getType2().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L178)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `m.getMediaMime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L200)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `THREEMA_CHAT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L273)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `THREEMA_MESSAGE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L348)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `THREEMA_ATTACHMENT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L384)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `THREEMA_CALL.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L406)
- `iped.parsers.ufed.UfedChatParser::parse` · `chatPreviewMeta.set` · `previewMime.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L184)
- `iped.parsers.ufed.UfedChatParser::extractMessages` · `messageMeta.set` · `message.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L217)
- `iped.parsers.ufed.UfedChatParser::extractActivityLog` · `activityMeta.set` · `activity.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L238)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `attach.getContentType()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L158)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `attach.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L163)
- `iped.parsers.ufed.UfedMessageParser::extractActivityLog` · `activityMeta.set` · `activity.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L214)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `attach.getContentType()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L237)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `attach.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L242)
- `iped.parsers.ufed.UfedMessageParser::extractSharedContacts` · `shareContactMeta.set` · `sharedContact.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L264)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `cMetadata.set` · `USNJRNL_REPORT_CSV.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L156)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `cMetadata.set` · `USNJRNL_REPORT_HTML.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L160)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `USNJRNL_REGISTRY.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L180)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `mimeType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L124)
- `iped.parsers.util.Util::getContentPreview` · `m.set` · `mimeType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L58)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `WHATSAPP_CHAT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L332)
- `iped.parsers.whatsapp.WhatsAppParser::parseAndCheckIfIsMainDb` · `metadata.set` · `extFactory.getType2().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L571)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `WHATSAPP_ACCOUNT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L839)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `WHATSAPP_MESSAGE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1046)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `WHATSAPP_ATTACHMENT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1092)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `WHATSAPP_CALL.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1114)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `VCardParser.VCARD_MIME.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1125)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `WHATSAPP_CONTACT.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1312)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `WIN10_TIMELINE_REG.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L160)

## `Indexer-Timeout-Occurred`

- `iped.engine.task.ParsingTask::fillMetadata` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L281)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L154)

## `IpedDeletedEmbeddedItem`

- Declaração `iped.properties.ExtraProperties.DELETED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L36)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L642)
- `iped.parsers.mail.LibpffPSTParser::processFolder` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L266)
- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L293)
- `iped.parsers.mail.LibpffPSTParser::handleAttachment` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L592)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `Boolean.toString(c.isDeleted())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L208)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L272)
- `iped.parsers.ufed.handler.BaseModelHandler::fillCommonMetadata` · `metadata.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L202)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L336)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1054)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `Boolean.toString(c.isDeleted())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1322)

## `IpedEmbeddeFolder`

- Declaração `iped.properties.ExtraProperties.EMBEDDED_FOLDER` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L24)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L628)
- `iped.parsers.compress.PackageParser::createParent` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L374)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L424)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L149)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L372)
- `iped.parsers.compress.SevenZipParser::parseMissingSubFolder` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L393)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L136)
- `iped.parsers.mail.LibpffPSTParser::processFolder` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L264)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L296)
- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L403)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L127)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L254)

## `IpedLastAccessedDate`

- Declaração `iped.properties.ExtraProperties.ACCESSED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L26)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L187)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.set` · `ev.getAccessedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L181)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L174)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.set` · `v.getLastVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L138)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L122)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `((X000A_NTFS)zef).getAccessJavaTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L413)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `((X5455_ExtendedTimestamp)zef).getAccessJavaTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L417)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `header.getATime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L154)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `item.getLastAccessTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L370)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.set` · `historyEntry.getTimestamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L446)

## `KNOWN-CONTENT-ENCODING`

- `iped.parsers.util.Util::getContentPreview` · `m.set` · `"UTF-8"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L83)

## `MFTSequence`

- Declaração `iped.properties.BasicProps.MFT_SEQUENCE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L37)
- `iped.engine.datasource.SleuthkitReader::addItem` · `evidence.setExtraAttribute` · `Long.toString(absFile.getMetaSeq())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L976)

## `Message-`

- Declaração `iped.properties.ExtraProperties.MESSAGE_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L38)

## `Message-Body`

- Declaração `iped.properties.ExtraProperties.MESSAGE_BODY` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L83)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().set` · `body` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L963)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `d.getMessageContent()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L354)
- `iped.parsers.mail.LibpffPSTParser::writeBody` · `metadata.set` · `Util.getContentPreview(text, MediaType.TEXT_HTML.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L349)
- `iped.parsers.mail.LibpffPSTParser::writeBody` · `metadata.set` · `Util.getContentPreview(text, MediaType.TEXT_PLAIN.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L369)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `Util.getContentPreview(bodyHtml, MediaType.TEXT_HTML.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L539)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `Util.getContentPreview(text, MediaType.TEXT_PLAIN.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L559)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::body` · `metadata.set` · `msg` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L254)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `Util.getContentPreview(body, MediaType.TEXT_HTML.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L427)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `Util.getContentPreview(bodyHtml, MediaType.TEXT_HTML.toString())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L743)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `sm.getConteudo()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L210)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L253)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `m.getData()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L296)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `ATTACHMENT_MESSAGE + media.getMediaMime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L303)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `m.getType().toUpperCase()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L327)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getText()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L375)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `MESSAGE_TYPE_PREFIX + m.getMessageType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L411)
- `iped.parsers.ufed.UfedEmailParser::parse` · `xhtmlMetadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L122)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.set` · `body` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L284)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getData()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1083)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `MESSAGE_TYPE_PREFIX + m.getMessageType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1119)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.add` · `m.getMediaCaption()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1122)

## `Message-Subject`

- Declaração `iped.properties.ExtraProperties.MESSAGE_SUBJECT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L40)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L955)
- `iped.parsers.mail.LibpffPSTParser::writeHeader` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L548)
- `iped.parsers.mail.MboxParser::getMailMetadata` · `finalMetadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L153)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L464)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L312)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L631)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L273)
- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L566)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.add` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L587)

## `NumEmails`

- `iped.parsers.mail.OutlookPSTParser::safeParse` · `metadata.set` · `numEmails + ""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L171)

## `QRCodeHex`

- `iped.engine.task.QRCodeTask::process` · `evidence.setExtraAttribute` · `rawBytes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/QRCodeTask.java#L174)

## `QRCodePoints`

- `iped.engine.task.QRCodeTask::process` · `evidence.setExtraAttribute` · `points` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/QRCodeTask.java#L178)

## `QRCodeText`

- `iped.engine.task.QRCodeTask::process` · `evidence.setExtraAttribute` · `texts` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/QRCodeTask.java#L173)

## `StoreId`

- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.add` · `"" + folder.getStoreId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L405)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.add` · `"" + appointment.getStoreId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L430)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.add` · `"" + contact.getStoreId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L481)

## `TORTC:CircuitId`

- `iped.parsers.tor.TorTcParser::parse` · `metadata.add` · `circuitId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L109)

## `TORTC:CircuitStatus`

- `iped.parsers.tor.TorTcParser::parse` · `metadata.add` · `itemText.substring(0, nextSpace)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L101)

## `URL`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `requestUrl` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L120)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.set` · `item.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L236)

## `WinEvt:ProviderGUID`

- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `providerGUID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L140)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.add` · `providerGUID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L172)

## `WinEvt:eventRecordID`

- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.add` · `(int)evtxRecord.getEventRecordId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L171)

## `WinEvt:recordCount`

- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.set` · `groupRecordCount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L187)

## `X-Reader`

- Declaração `iped.properties.ExtraProperties.DATASOURCE_READER` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L22)
- `iped.engine.datasource.FolderTreeReader$FolderVisitor::visitFile` · `item.setExtraAttribute` · `this.getClass().getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/FolderTreeReader.java#L171)
- `iped.engine.datasource.UfedXmlReader::addRootItem` · `rootItem.setExtraAttribute` · `this.getClass().getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L381)
- `iped.engine.datasource.UfedXmlReader::addVirtualDecodedFolder` · `decodedFolder.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L402)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::getParent` · `parent.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L580)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::startElement` · `item.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L633)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::startElement` · `item.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L673)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::createModelItem` · `item.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L703)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.setExtraAttribute` · `UfedXmlReader.class.getSimpleName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1128)

## `accessed`

- Declaração `iped.properties.BasicProps.ACCESSED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L17)

## `accountType`

- Declaração `iped.properties.ExtraProperties.USER_ACCOUNT_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L147)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `"Discord"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L312)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `"Outlook"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L403)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `"Outlook"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L336)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `SKYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L131)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `SKYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L206)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `SKYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L249)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `SKYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L298)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `TELEGRAM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L153)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `TELEGRAM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L267)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `TELEGRAM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L362)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `TELEGRAM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L469)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `THREEMA_MESSAGE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L351)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `WHATSAPP` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L844)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `WHATSAPP` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1049)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `WHATSAPP` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1317)

## `acl_role`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getAcl_role()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L159)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getAclRole()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L142)

## `activeDuration`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getActiveDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L192)

## `activity_type`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getActivity_type()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L182)

## `aggregationDuration`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getAggregationDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L493)

## `ai:classificationStatus`

- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_FAIL_NO_CLASS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L506)
- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_SUCCESS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L539)
- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_FAIL_NO_RESULTS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L573)
- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_FAIL_NO_RESULTS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L588)
- `iped.engine.task.RemoteImageClassifierTask::markBatchAsFailNoResults` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_FAIL_NO_RESULTS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L774)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_SKIP_SIZE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L805)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_SKIP_DIMENSION` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L839)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_SKIP_HASHDB` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L848)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `AI_CLASSIFICATION_SUCCESS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L859)

## `ai:label`

- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `label` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L558)

## `appActivityId`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getAppActivityId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L180)

## `app_Uri`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getApp_Uri()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L190)

## `application`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getApplication()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L174)

## `application/vnd.ms-outlook`

- Declaração `iped.properties.MediaTypes.OUTLOOK_MSG` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L23)

## `application/x-disk-image`

- Declaração `iped.properties.MediaTypes.DISK_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L24)

## `application/x-e01-image`

- Declaração `iped.properties.MediaTypes.E01_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L28)

## `application/x-ewf-image`

- Declaração `iped.properties.MediaTypes.EWF_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L26)

## `application/x-ewf2-image`

- Declaração `iped.properties.MediaTypes.EWF2_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L27)

## `application/x-ex01-image`

- Declaração `iped.properties.MediaTypes.EX01_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L29)

## `application/x-iso9660-image`

- Declaração `iped.properties.MediaTypes.ISO_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L30)

## `application/x-metadata-entry`

- Declaração `iped.properties.MediaTypes.METADATA_ENTRY` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L11)

## `application/x-mspublisher`

- Declaração `iped.properties.MediaTypes.MS_PUBLISHER` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L37)

## `application/x-raw-image`

- Declaração `iped.properties.MediaTypes.RAW_IMAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L25)

## `application/x-ufed-attachment`

- Declaração `iped.properties.MediaTypes.UFED_ATTACHMENT_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L15)

## `application/x-ufed-call`

- Declaração `iped.properties.MediaTypes.UFED_CALL_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L16)

## `application/x-ufed-contact`

- Declaração `iped.properties.MediaTypes.UFED_CONTACT_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L19)

## `application/x-ufed-deviceinfo`

- Declaração `iped.properties.MediaTypes.UFED_DEVICE_INFO` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L21)

## `application/x-ufed-email`

- Declaração `iped.properties.MediaTypes.UFED_EMAIL_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L13)

## `application/x-ufed-instantmessage`

- Declaração `iped.properties.MediaTypes.UFED_MESSAGE_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L14)

## `application/x-ufed-mms`

- Declaração `iped.properties.MediaTypes.UFED_MMS_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L18)

## `application/x-ufed-sms`

- Declaração `iped.properties.MediaTypes.UFED_SMS_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L17)

## `application/x-ufed-useraccount`

- Declaração `iped.properties.MediaTypes.UFED_USER_ACCOUNT_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L20)

## `application/x-unallocated`

- Declaração `iped.properties.MediaTypes.UNALLOCATED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L22)

## `application/x-vdi`

- Declaração `iped.properties.MediaTypes.VDI` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L36)

## `application/x-vhd`

- Declaração `iped.properties.MediaTypes.VHD` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L34)

## `application/x-vhdx`

- Declaração `iped.properties.MediaTypes.VHDX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L35)

## `application/x-vmdk`

- Declaração `iped.properties.MediaTypes.VMDK` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L31)

## `application/x-vmdk-data`

- Declaração `iped.properties.MediaTypes.VMDK_DATA` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L32)

## `application/x-vmdk-descriptor`

- Declaração `iped.properties.MediaTypes.VMDK_DESCRIPTOR` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L33)

## `audio:`

- Declaração `iped.properties.ExtraProperties.AUDIO_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L103)

## `audio:transcriptConfidence`

- Declaração `iped.properties.ExtraProperties.CONFIDENCE_ATTR` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L171)
- `iped.engine.task.transcript.AbstractTranscriptTask::process` · `evidence.getMetadata().set` · `Double.toString(prevResult.score)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L385)
- `iped.engine.task.transcript.AbstractTranscriptTask::process` · `evidence.getMetadata().set` · `Double.toString(result.score)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L409)

## `audio:transcription`

- Declaração `iped.properties.ExtraProperties.TRANSCRIPT_ATTR` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L169)
- `iped.engine.task.transcript.AbstractTranscriptTask::process` · `evidence.getMetadata().set` · `prevResult.text` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L386)
- `iped.engine.task.transcript.AbstractTranscriptTask::process` · `evidence.getMetadata().set` · `result.text` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/transcript/AbstractTranscriptTask.java#L410)

## `bean:className`

- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `bean.getClass().getCanonicalName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L128)

## `bitrate`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Long.toString(bitrate)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L513)

## `calculatedDuration`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getCalculatedDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L193)

## `capi:alias`

- `iped.parsers.security.CryptoAPIBlobParser::parse` · `metadata.set` · `cb.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CryptoAPIBlobParser.java#L46)

## `capi:hasPrivateKey`

- `iped.parsers.security.CryptoAPIBlobParser::parse` · `metadata.set` · `cb.getExPrivKeyLen() > 0` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CryptoAPIBlobParser.java#L47)

## `capi:hasPublicKey`

- `iped.parsers.security.CryptoAPIBlobParser::parse` · `metadata.set` · `cb.getExPubKeyLen() > 0` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CryptoAPIBlobParser.java#L48)

## `carved`

- Declaração `iped.properties.BasicProps.CARVED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L28)

## `carvedId`

- `iped.engine.task.carver.BaseCarveTask::addOffsetFile` · `offsetFile.setExtraAttribute` · `numCarved` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/carver/BaseCarveTask.java#L126)

## `category`

- Declaração `iped.properties.BasicProps.CATEGORY` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L21)

## `certificate:issuer`

- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `cert.getIssuerX500Principal().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L119)

## `certificate:notafter`

- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `cert.getNotAfter()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L118)

## `certificate:notbefore`

- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `cert.getNotBefore()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L117)

## `certificate:privatekey`

- `iped.parsers.security.KeystoreParser::parse` · `kmeta.add` · `Base64.getEncoder().encodeToString(key.getEncoded())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L129)
- `iped.parsers.security.KeystoreParser::parse` · `kmeta.add` · `"Protegida por senha desconhecida."` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L134)

## `certificate:subject`

- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `cert.getSubjectX500Principal().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L120)

## `certificate:subjectIsCertAuthority`

- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `Boolean.FALSE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L122)
- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L124)

## `changed`

- Declaração `iped.properties.BasicProps.CHANGED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L19)

## `chatId`

- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `Long.toString(c.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L271)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Long.toString(c.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L330)

## `childPornHashHits`

- Declaração `iped.properties.ExtraProperties.CSAM_HASH_HITS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L89)
- `iped.parsers.ares.AresParser::parse` · `metadata.set` · `Integer.toString(hashAlertHits)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L275)
- `iped.parsers.emule.KnownMetParser::parse` · `metadata.set` · `Integer.toString(hashDBHits)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L261)
- `iped.parsers.emule.PartMetParser::parse` · `metadata.set` · `Integer.toString(hashDBHits)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L164)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.set` · `"1"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L292)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.set` · `Integer.toString(hashDBHits)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L179)

## `child_volume`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getChildVolume()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L160)

## `chromeCache:cacheEntryName`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `ce.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L126)

## `chromeCache:chromeCacheUrl`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `requestUrl` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L127)

## `chromeCache:isChromeCacheEntry`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L125)

## `chromeCache:numEntries`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `metadata.set` · `Integer.toString(index.getEntriesCont())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L91)

## `clipboardTextBase64`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getClipboardTextBase64()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L207)

## `cloud_local_dates_check`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getCloudLocalDatesCheck()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L158)

## `cloud_size`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getCloudSize()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L147)

## `codec`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `codec` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L519)

## `common:`

- Declaração `iped.properties.ExtraProperties.COMMON_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L101)

## `common:geo:locations`

- Declaração `iped.properties.ExtraProperties.LOCATIONS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L133)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `lat + ";" + lon` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L224)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `location` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L276)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getLatitude() + ";" + m.getLongitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L398)
- `iped.parsers.threema.ThreemaParser::storeLocations` · `metadata.add` · `m.getLatitude() + ";" + m.getLongitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L448)
- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.add` · `lat + ";" + lon` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L471)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getLatitude() + ";" + m.getLongitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1106)
- `iped.parsers.whatsapp.WhatsAppParser::storeLocations` · `metadata.add` · `m.getLatitude() + ";" + m.getLongitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1175)

## `compressRatioLZ4`

- `iped.engine.task.EntropyTask::process` · `evidence.setExtraAttribute` · `compression` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/EntropyTask.java#L61)
- `iped.engine.task.ParsingTask::handleMetadata` · `evidence.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L480)
- `iped.engine.task.ParsingTask::handleMetadata` · `evidence.setExtraAttribute` · `Double.valueOf(compressRatio)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L481)
- `iped.parsers.standard.RawStringParser::safeParse` · `metadata.set` · `Double.toString(compression)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/RawStringParser.java#L239)

## `contactOfAccount`

- Declaração `iped.properties.ExtraProperties.CONTACT_OF_ACCOUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L145)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `account.getSkypeName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L132)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `account.getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1318)

## `containerTrackId`

- Declaração `iped.properties.BasicProps.CONTAINER_TRACK_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L44)

## `content`

- Declaração `iped.properties.BasicProps.CONTENT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L23)

## `contentType`

- Declaração `iped.properties.BasicProps.CONTENTTYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L33)

## `content_url`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getContent_url()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L178)

## `created`

- Declaração `iped.properties.BasicProps.CREATED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L16)

## `createdInCloud`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getCreatedInCloud()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L198)

## `deleted`

- Declaração `iped.properties.BasicProps.DELETED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L22)

## `deviceID`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getDeviceID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L204)

## `displayName`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getDisplayName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L175)

## `doc_id`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getDoc_id()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L163)

## `doc_type`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getDoc_type()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L156)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getDocType()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L143)

## `down_sample_status`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getDown_sample_status()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L162)

## `downloadDate`

- Declaração `iped.properties.ExtraProperties.DOWNLOAD_DATE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L30)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.set` · `d.getDownloadedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L145)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.set` · `d.getDownloadedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L216)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.set` · `d.getDownloadedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L187)

## `download_restricted`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getDownload_restricted()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L160)

## `downloadedData`

- Declaração `iped.properties.ExtraProperties.DOWNLOADED_DATA` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L179)
- `iped.parsers.whatsapp.WhatsAppParser$<anonymous@1780>::run` · `downloadMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1795)

## `duration`

- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getMediaDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L407)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `ReportGenerator.formatMMSS(m.getDuration())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1115)

## `emailAddress`

- Declaração `iped.properties.ExtraProperties.USER_EMAIL` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L149)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `me.getEmail()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L313)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L417)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getEmail()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L133)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `account.getEmail()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L299)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `e.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L139)

## `encrypted`

- `iped.engine.task.ParsingTask::handleMetadata` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L434)

## `encryptedDocument`

- `iped.engine.task.ParsingTask::handleMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L435)
- `iped.parsers.standard.StandardParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L296)

## `endTime`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getEndTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L197)

## `enterpriseId`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getEnterpriseId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L209)

## `enumerator`

- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `entry.getEnumerator()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L522)

## `etag`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getEtag()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L172)

## `eventName`

- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `eventName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L452)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `entry.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L475)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.set` · `entry.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L492)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `entry.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L521)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `entry.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L539)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `entry.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L557)

## `eventReason`

- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `entry.getEventReason()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L559)

## `eventSource`

- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `entry.getEventSource()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L558)

## `evidenceUUID`

- Declaração `iped.properties.BasicProps.EVIDENCE_UUID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L11)

## `exif:PageCount`

- `iped.parsers.util.MetadataUtil::removeDuplicateKeys` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L442)

## `expiration`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getExpiration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L201)

## `expirationOnPackageID`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getExpirationOnPackageID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L200)

## `expiresIndays`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getExpiresIndays()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L199)

## `expression:"maxHitsReached" + key`

- `iped.engine.task.regex.RegexTask::processRegex` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexTask.java#L364)

## `expression:"property_" + prop`

- `iped.parsers.misc.GenericOLEParser::recurseDir` · `metadata.add` · `p.getValue().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L117)

## `expression:(BasicProps.LENGTH)`

- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L185)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L138)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L178)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L222)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L142)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L194)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L239)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L126)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L149)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L139)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L169)

## `expression:CONTENT_TYPE`

- `iped.parsers.compress.PackageParser::parse` · `metadata.set` · `type.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L177)

## `expression:Database.COLUMN_COUNT`

- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `Integer.toString(trg.getCols())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L87)

## `expression:Database.COLUMN_NAME`

- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `columnName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L196)

## `expression:Database.PREFIX + "CLOB_LENGTH"`

- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `Long.toString(clob.length())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L199)

## `expression:Database.PREFIX + "IS_CLOB"`

- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L198)

## `expression:Database.PREFIX + "IS_CLOB_TRUNCATED"`

- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `Boolean.toString(truncated)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L200)

## `expression:Database.PREFIX + "ROW_NUM"`

- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `Integer.toString(rowNum)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L197)

## `expression:Database.ROW_COUNT`

- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `Integer.toString(trg.getRows())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L88)

## `expression:Database.TABLE_NAME`

- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `reader.getTableName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L86)
- `iped.parsers.jdbc.AbstractDBParser::parse` · `metadata.add` · `tableName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L112)
- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `tableName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L195)

## `expression:EMBEDDED_RESOURCE_LIMIT_REACHED`

- `iped.parsers.fork.RecursiveMetadataContentHandlerProxy::endDocument` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/fork/RecursiveMetadataContentHandlerProxy.java#L78)

## `expression:ExtraProperties.COMMON_META_PREFIX + key`

- `iped.parsers.util.MetadataUtil::prefixCommonMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L668)

## `expression:ExtraProperties.GENERIC_META_PREFIX + key`

- `iped.parsers.util.MetadataUtil::prefixBasicMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L633)

## `expression:ExtraProperties.HASHDB_PREFIX + key`

- `iped.engine.task.HashDBLookupTask::process` · `evidence.setExtraAttribute` · `list` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashDBLookupTask.java#L227)

## `expression:ExtraProperties.MESSAGE_ATTACHMENT_COUNT`

- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `attachNames.size()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L319)
- `iped.parsers.mail.MSGParser::parse` · `metadata.set` · `delegate.attachCount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MSGParser.java#L45)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `email.getNumberOfAttachments()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L531)
- `iped.parsers.mail.RFC822Parser::parse` · `metadata.set` · `mch.attachmentCount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L146)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `noOfAttachments` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L726)

## `expression:ExtraProperties.MESSAGE_IS_ATTACHMENT`

- `iped.parsers.mail.LibpffPSTParser::handleAttachment` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L590)
- `iped.parsers.mail.MSGParser$DelegatingExtractor::parseEmbedded` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MSGParser.java#L70)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L695)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L783)

## `expression:ExtraProperties.UFED_META_PREFIX + attName`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillCommonMeta` · `item.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L737)

## `expression:ExtraProperties.UFED_META_PREFIX + key`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1061)

## `expression:ExtraProperties.UFED_META_PREFIX + nameAttr`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `chars.toString().trim()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L823)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L836)

## `expression:ExtraProperties.UFED_META_PREFIX + property`

- `iped.parsers.ufed.util.UfedUtils::removeUfedMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/util/UfedUtils.java#L30)

## `expression:ExtraProperties.UFED_META_PREFIX + role`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L991)

## `expression:ExtraProperties.UFED_META_PREFIX + type`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1009)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1025)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1030)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1078)

## `expression:ExtraProperties.VIDEO_META_PREFIX + key`

- `iped.parsers.video.FLVParserWrapper::parse` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/FLVParserWrapper.java#L57)

## `expression:FILE_FRAGMENT`

- `iped.engine.task.FragmentLargeBinaryTask::addFragmentFile` · `fragFile.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/FragmentLargeBinaryTask.java#L111)

## `expression:Geographic.LATITUDE`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `model.getPosition().getLatitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L194)

## `expression:Geographic.LONGITUDE`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `model.getPosition().getLongitude()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L195)

## `expression:HAS_THUMB`

- `iped.engine.task.video.VideoThumbTask::process` · `evidence.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L340)
- `iped.engine.task.video.VideoThumbTask::process` · `evidence.setExtraAttribute` · `r.isSuccess()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L359)
- `iped.engine.task.video.VideoThumbTask::process` · `evidence.setExtraAttribute` · `r.isSuccess()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L447)

## `expression:HTTP_META_PREFIX + entry.getKey()`

- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `entry.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L131)

## `expression:HttpHeaders.CONTENT_TYPE`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `"text/plain"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L138)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `"text/plain"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L192)
- `iped.parsers.apk.APKParser::parse` · `metadata.set` · `apkMimeType.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/apk/APKParser.java#L78)
- `iped.parsers.ares.AresParser::parse` · `metadata.set` · `ARES_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L111)
- `iped.parsers.bittorrent.BitTorrentGenericDatParser::parse` · `metadata.set` · `SETTINGS_DAT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentGenericDatParser.java#L61)
- `iped.parsers.bittorrent.BitTorrentResumeDatEntryParser::parse` · `metadata.set` · `RESUME_DAT_ENTRY_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L68)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.set` · `RESUME_DAT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L74)
- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.set` · `TORRENT_FILE_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L95)
- `iped.parsers.bittorrent.TransmissionResumeParser::parse` · `metadata.set` · `TRANSMISSION_RESUME_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L64)
- `iped.parsers.database.MSAccessParser::parse` · `metadata.set` · `ACCESS_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L93)
- `iped.parsers.emule.EmuleCollectionParser::parse` · `metadata.set` · `EMULE_COLLECTION_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/EmuleCollectionParser.java#L112)
- `iped.parsers.emule.KnownMetParser::parse` · `metadata.set` · `EMULE_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L107)
- `iped.parsers.emule.PartMetParser::parse` · `metadata.set` · `EMULE_PART_MET_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L73)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `"text/plain"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L135)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.set` · `"text/plain"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L157)
- `iped.parsers.lnk.LNKShortcutParser::parse` · `metadata.set` · `LNK_MEDIA_TYPE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L101)
- `iped.parsers.misc.PDFTextParser::parse` · `metadata.set` · `"application/pdf"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L137)
- `iped.parsers.registry.keys.CertificateKeyParser::parseCertificateKey` · `kmeta.set` · `MediaType.application("pkix-cert").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L77)
- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `"text/plain"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L126)
- `iped.parsers.security.KeystoreParser::parseCertificate` · `kmeta.set` · `MediaType.application("pkix-cert").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L161)
- `iped.parsers.security.KeystoreParser::parsePKCS7` · `kmeta.set` · `MediaType.application("pkcs7-signature").toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L178)
- `iped.parsers.shareaza.ShareazaDownloadParser::parse` · `metadata.set` · `SHAREAZA_DOWNLOAD_META` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L87)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.set` · `LIBRARY_DAT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L76)
- `iped.parsers.shareaza.ShareazaSearchesDatParser::parse` · `metadata.set` · `SEARCH_DAT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaSearchesDatParser.java#L58)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `CONTACT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L126)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `CONVERSATION_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L179)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `ACCOUNT_MIME_TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L293)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `mimeType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L125)

## `expression:ImageThumbTask.HAS_THUMB`

- `iped.app.ui.SimilarFacesFilterActions$FaceFeatureExtractor::call` · `item.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L262)

## `expression:IndexItem.CONTAINER_TRACK_ID`

- `iped.engine.datasource.SleuthkitReader::setSubitemProperties` · `item.setExtraAttribute` · `Util.getTrackID(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L1103)
- `iped.engine.task.ParsingTask::parseEmbedded` · `subItem.setExtraAttribute` · `Util.getTrackID(evidence)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L554)

## `expression:IndexItem.PARENT_TRACK_ID`

- `iped.engine.data.Item::setParent` · `this.setExtraAttribute` · `parenttrackID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L1148)
- `iped.engine.data.Item::setParent` · `this.setExtraAttribute` · `parent.getTrackId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/data/Item.java#L1157)
- `iped.engine.datasource.SleuthkitReader::addToProcessingQueue` · `item.setExtraAttribute` · `parenttrackID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L1111)
- `iped.engine.task.ParsingTask::parseEmbedded` · `subItem.setExtraAttribute` · `parentInfo.getTrackId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L553)
- `iped.engine.task.carver.BaseCarveTask::configureOffsetItem` · `carvedItem.setExtraAttribute` · `Util.getTrackID(parentItem)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/carver/BaseCarveTask.java#L177)

## `expression:IndexItem.TRACK_ID`

- `iped.engine.util.Util::generateTrackID` · `item.setExtraAttribute` · `trackId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/util/Util.java#L233)

## `expression:IndexItem.TREENODE`

- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L622)
- `iped.engine.task.index.IndexTask::configureTreeNodeAttributes` · `item.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexTask.java#L96)

## `expression:LANGUAGE_NAME + i`

- `iped.engine.task.LanguageDetectTask::process` · `evidence.setExtraAttribute` · `lang.getLocale().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/LanguageDetectTask.java#L112)

## `expression:LANGUAGE_SCORE + i`

- `iped.engine.task.LanguageDetectTask::process` · `evidence.setExtraAttribute` · `(float)lang.getProbability()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/LanguageDetectTask.java#L113)

## `expression:MEDIA_CLASSES_SCORE_PREFIX + e.getKey()`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::setMediaResult` · `item.setExtraAttribute` · `shorten(e.getValue())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1369)

## `expression:MESSAGE_ATTACHMENT_COUNT`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.set` · `Integer.toString(model.getAttachments().size())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L52)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `Integer.toString(allAttachments.size())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L70)

## `expression:Message.MESSAGE_BCC`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L989)
- `iped.parsers.mail.LibpffPSTParser::writeRecipients` · `metadata.add` · `r` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L496)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L91)

## `expression:Message.MESSAGE_BCC_EMAIL`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getIdentifier()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L93)

## `expression:Message.MESSAGE_BCC_NAME`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L92)

## `expression:Message.MESSAGE_CC`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L987)
- `iped.parsers.mail.LibpffPSTParser::writeRecipients` · `metadata.add` · `r` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L491)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L84)

## `expression:Message.MESSAGE_CC_EMAIL`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getIdentifier()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L86)

## `expression:Message.MESSAGE_CC_NAME`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L85)

## `expression:Message.MESSAGE_FROM`

- `iped.parsers.mail.LibpffPSTParser::writeHeader` · `metadata.set` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L546)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L486)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L294)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L306)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L660)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `new EmailPartyStringBuilder().withName(from.getName()).withUserId(from.getIdentifier()).build()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L70)
- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.set` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L580)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L570)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L582)

## `expression:Message.MESSAGE_FROM_EMAIL`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `from.getIdentifier()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L72)

## `expression:Message.MESSAGE_FROM_EMAIL.getName()`

- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L590)

## `expression:Message.MESSAGE_FROM_NAME`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `from.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L71)

## `expression:Message.MESSAGE_FROM_NAME.getName()`

- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L589)

## `expression:Message.MESSAGE_PREFIX + "AttachmentCid"`

- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `attachment.getAttachCID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L786)

## `expression:Message.MESSAGE_PREFIX + "AttachmentMime"`

- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `attachment.getMimeTag()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L785)

## `expression:Message.MESSAGE_PREFIX + "AttachmentSize"`

- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `Long.toString(attachment.getAttachSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L787)

## `expression:Message.MESSAGE_PREFIX + "ConversationId"`

- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.add` · `Long.toString(email.getConversationId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L637)

## `expression:Message.MESSAGE_PREFIX + "OriginalBodyPath"`

- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.add` · `email.getBodyOriginalPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L639)

## `expression:Message.MESSAGE_PREFIX + "StoreId"`

- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.add` · `Long.toString(email.getStoreId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L636)

## `expression:Message.MESSAGE_RAW_HEADER_PREFIX + l[0]`

- `iped.parsers.mail.LibpffPSTParser::writeHeader` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L537)
- `iped.parsers.mail.LibpffPSTParser::writeInternetHeaders` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L568)

## `expression:Message.MESSAGE_RAW_HEADER_PREFIX + meta`

- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L585)

## `expression:Message.MESSAGE_RAW_HEADER_PREFIX + name`

- `iped.parsers.mail.OutlookPSTParser::populateMetadataWithEmailHeaders` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L639)

## `expression:Message.MESSAGE_RECIPIENT_ADDRESS`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `addr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L101)
- `iped.parsers.util.MetadataUtil::fillRecipientAddress` · `metadata.add` · `matcher.group()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L122)

## `expression:Message.MESSAGE_TO`

- `iped.parsers.mail.LibpffPSTParser::writeRecipients` · `metadata.add` · `r` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L486)
- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `new EmailPartyStringBuilder().withName(to.getName()).withUserId(to.getIdentifier()).build()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L77)

## `expression:Message.MESSAGE_TO_EMAIL`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getIdentifier()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L79)

## `expression:Message.MESSAGE_TO_NAME`

- `iped.parsers.ufed.handler.EmailHandler::fillMetadata` · `metadata.add` · `to.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/EmailHandler.java#L78)

## `expression:Metadata.ALTITUDE`

- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `alt` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L228)
- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.set` · `obj.get(CL_LOCATION_ALTITUDE).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L326)

## `expression:Metadata.ALTITUDE.getName()`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L481)

## `expression:Metadata.COMMENT`

- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `folder.getComment()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L295)

## `expression:Metadata.CONTENT_ENCODING`

- `iped.parsers.util.Util::getContentPreview` · `m.set` · `"UTF-8"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L84)

## `expression:Metadata.CONTENT_LENGTH`

- `iped.engine.task.ParsingTask::fillMetadata` · `metadata.set` · `len.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L274)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L151)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `Long.toString(entry.getSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L391)
- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `Integer.toString(readSize)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L202)
- `iped.parsers.misc.MultipleParser::getNewMetadata` · `newMetadata.set` · `metadata.get(Metadata.CONTENT_LENGTH)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L158)

## `expression:Metadata.CONTENT_TYPE`

- `iped.engine.task.NamedEntityTask::init` · `metadata.set` · `MediaType.TEXT_PLAIN.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L98)
- `iped.engine.task.NamedEntityTask::process` · `metadata.set` · `MediaType.TEXT_PLAIN.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L168)
- `iped.engine.task.ParsingTask::fillMetadata` · `metadata.set` · `evidence.getMediaType().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L277)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L150)
- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `"text/plain; charset=UTF-8"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L201)
- `iped.parsers.mail.IncrediMailParser::getMailMetadata` · `mailMetadata.set` · `"message/rfc822"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/IncrediMailParser.java#L219)
- `iped.parsers.mail.MboxParser::getMailMetadata` · `mailMetadata.set` · `"message/rfc822"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L134)
- `iped.parsers.mail.MboxParser::getMailMetadata` · `finalMetadata.set` · `"message/rfc822"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L151)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `attach.getMimeTag()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L694)
- `iped.parsers.misc.MultipleParser::getNewMetadata` · `newMetadata.set` · `metadata.get(Metadata.CONTENT_TYPE)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L159)
- `iped.parsers.plist.AbstractPListParser::parse` · `metadata.set` · `subtype.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L109)
- `iped.parsers.standard.StandardParser::parse` · `metadata.set` · `contentType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L233)
- `iped.parsers.util.Util::getContentPreview` · `m.set` · `mimeType` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/Util.java#L57)

## `expression:Metadata.IMAGE_LENGTH.getName()`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Integer.toString(d.height)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L529)

## `expression:Metadata.IMAGE_WIDTH.getName()`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Integer.toString(d.width)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L528)

## `expression:Metadata.LATITUDE`

- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.set` · `obj.get(CL_LOCATION_LATITUDE).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L323)
- `iped.parsers.util.ISO6709Extractor::extract` · `m.set` · `lat` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L46)

## `expression:Metadata.LATITUDE.getName()`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L474)

## `expression:Metadata.LONGITUDE`

- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.set` · `obj.get(CL_LOCATION_LONGITUDE).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L324)
- `iped.parsers.util.ISO6709Extractor::extract` · `m.set` · `lng` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/ISO6709Extractor.java#L47)

## `expression:Metadata.LONGITUDE.getName()`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L475)

## `expression:Metadata.MESSAGE_FROM`

- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `formatSkypeName(contactMap, sm.getAutor())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L208)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `formatSkypeName(contactMap, t.getFrom())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L254)

## `expression:Metadata.MESSAGE_RAW_HEADER_PREFIX + parsedField.getName()`

- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L360)

## `expression:Metadata.MESSAGE_TO`

- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `formatSkypeName(contactMap, sm.getDestino())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L209)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `t.getConversation().getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L256)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `formatSkypeName(contactMap, t.getTo())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L258)

## `expression:Office.CHARACTER_COUNT`

- `iped.parsers.misc.PDFTextParser::parse` · `metadata.set` · `charCount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L204)

## `expression:Office.KEYWORDS`

- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L299)

## `expression:PHOTO_DNA_HIT_PREFIX + name`

- `iped.engine.task.PhotoDNALookup::process` · `evidence.setExtraAttribute` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNALookup.java#L203)

## `expression:PLIST_LOC_META_PREFIX + metadataKey`

- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.set` · `valueStr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L366)

## `expression:ReportGenerator.cols[0]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `String.format("0x%016X", entry.getOffset())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L187)

## `expression:TORTC_PREFIX + varName`

- `iped.parsers.tor.TorTcParser::parseMetadata` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/tor/TorTcParser.java#L79)

## `expression:TikaCoreProperties.CONTENT_TYPE_HINT.getName()`

- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L155)

## `expression:TikaCoreProperties.CREATED`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `metadata.get(TikaCoreProperties.CREATED)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L136)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `metadata.get(TikaCoreProperties.CREATED)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L187)
- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `ce.getCreationTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L128)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.set` · `d.getDownloadedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L144)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.set` · `ev.getCreationDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L179)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.set` · `b.getDateAdded()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L134)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.set` · `d.getDownloadedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L215)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `((X000A_NTFS)zef).getCreateJavaTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L414)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `((X5455_ExtendedTimestamp)zef).getCreateJavaTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L418)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `header.getCTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L152)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `item.getCreationTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L368)
- `iped.parsers.mail.MboxParser::getMailMetadata` · `finalMetadata.set` · `mailMetadata.getDate(TikaCoreProperties.CREATED)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/MboxParser.java#L154)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `folder.getCreationTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L293)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `attach.getCreationTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L690)
- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.set` · `folder.getCreateTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L402)
- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `date.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L302)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `conv.getCreationDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L181)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `sm.getData()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L202)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `t.getStart()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L250)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L269)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L353)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `first.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L364)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1051)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.set` · `convertStringToDate(entry.getStartTime())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L166)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.set` · `dateField.getDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L601)

## `expression:TikaCoreProperties.CREATOR`

- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L295)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L307)
- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L290)
- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L293)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L571)
- `iped.viewers.EmailViewer$MailContentHandler::field` · `metadata.add` · `from` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L583)

## `expression:TikaCoreProperties.CREATOR_TOOL`

- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L296)

## `expression:TikaCoreProperties.EMBEDDED_RELATIONSHIP_ID`

- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L395)

## `expression:TikaCoreProperties.MODIFIED`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `metadata.get(TikaCoreProperties.MODIFIED)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L137)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `toDate(timestamp)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L190)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.set` · `ev.getModifiedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L180)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.set` · `b.getLastModified()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L135)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `entry.getLastModifiedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L389)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `header.getMTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L153)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `item.getLastWriteTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L369)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.set` · `convertStringToDate(entry.getModified())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L147)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.set` · `GDriveCloudGraphParser.convertStringToDate(entry.getModified())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L136)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `folder.getLastModificationTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L294)
- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `date.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L305)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `kn.getLastWrittenAsDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L87)
- `iped.parsers.registry.keys.CertificateKeyParser::parseCertificateKey` · `kmeta.set` · `kn.getLastWrittenAsDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L76)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `kn.getLastWrittenAsDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L50)
- `iped.parsers.registry.keys.MRUKeyParser::generateMRUHtml` · `kmeta.set` · `dataUltimaModificacao` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L132)
- `iped.parsers.registry.keys.UserAssistKeyParser::generateUserAssistHtml` · `kmeta.set` · `dataUltimaModificacao` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L133)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `conv.getLastActivity()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L182)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `sm.getDataEdicao()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L216)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `t.getFinish()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L251)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `last.getTimeStamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L366)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.set` · `convertStringToDate(entry.getLastModified())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L167)

## `expression:TikaCoreProperties.ORIGINAL_RESOURCE_NAME`

- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `attachment.getOriginalFileName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L778)

## `expression:TikaCoreProperties.RESOURCE_NAME_KEY`

- `iped.engine.task.ParsingTask::fillMetadata` · `metadata.set` · `evidence.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L275)
- `iped.engine.task.SignatureTask::process` · `metadata.set` · `evidence.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SignatureTask.java#L66)
- `iped.engine.task.SignatureTask::process` · `metadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SignatureTask.java#L113)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L152)
- `iped.parsers.apk.APKParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/apk/APKParser.java#L79)
- `iped.parsers.apk.APKParser::parseEmbeddedCertificate` · `certMetadata.add` · `cert.getSubjectX500Principal().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/apk/APKParser.java#L205)
- `iped.parsers.ares.AresParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L112)
- `iped.parsers.bittorrent.BitTorrentGenericDatParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentGenericDatParser.java#L62)
- `iped.parsers.bittorrent.BitTorrentResumeDatEntryParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L69)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L75)
- `iped.parsers.bittorrent.TransmissionResumeParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L65)
- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `requestUrl.substring(requestUrl.lastIndexOf('/') + 1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L122)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `downloadsMetadata.add` · `"Chrome Downloads"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L118)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `"Chrome Download Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L141)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `historyMetadata.add` · `"Chrome History"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L162)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.add` · `"Chrome History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L185)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `searchesMetadata.add` · `"Chrome Searches"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L202)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `historyMetadata.add` · `"Edge History " + ec.getTableName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L157)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.add` · `"Edge History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L178)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `bookmarksMetadata.add` · `"Firefox Bookmarks"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L110)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `"Firefox Bookmark Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L132)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `historyMetadata.add` · `"Firefox History"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L150)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `"Firefox History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L172)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `downloadsMetadata.add` · `"Firefox Downloads"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L190)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `"Firefox Download Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L212)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `historyMetadata.add` · `"Safari Plist History"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L113)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `"Safari Plist History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L136)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `downloadMetadata.add` · `"Safari Plist Downloads"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L159)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `"Safari Plist Download Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L183)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `bookmarkMetadata.add` · `"Safari Plist Bookmarks"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L211)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `"Safari Plist Bookmark Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L235)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `historyMetadata.add` · `"Safari History"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L97)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `"Safari History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L120)
- `iped.parsers.compress.LZFSEParser::parse` · `subMeta.set` · `metadata.get(TikaCoreProperties.RESOURCE_NAME_KEY)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/LZFSEParser.java#L75)
- `iped.parsers.compress.PackageParser::createParent` · `entrydata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L373)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L394)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `header.getFileNameString().replace("\\", "/")` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L151)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `subitemPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L365)
- `iped.parsers.compress.SevenZipParser::parseMissingSubFolder` · `entrydata.set` · `subitemPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L390)
- `iped.parsers.database.EDBParser::parse` · `tableMetadata.set` · `TABLE_PREFIX + "-" + table.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L126)
- `iped.parsers.database.EDBParser::processTable` · `meta.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L203)
- `iped.parsers.database.MSAccessParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L94)
- `iped.parsers.database.MSAccessParser::parse` · `metadata.set` · `((PackageContent)content).getPrettyName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L163)
- `iped.parsers.emule.EmuleCollectionParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/EmuleCollectionParser.java#L113)
- `iped.parsers.emule.KnownMetParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L108)
- `iped.parsers.emule.PartMetParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L74)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `metadataHistory.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L153)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `inventoryAppsMeta.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L192)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `appInteractMeta.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L230)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `devicesMeta.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L268)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `censusMeta.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L306)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `networkingMeta.add` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L343)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `"Event Transcript History Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L440)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.add` · `"Event Transcript Inventory App Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L464)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `"Event Transcript App Interaction " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L485)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `"Event Transcript Devices Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L509)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `"Event Transcript Census Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L533)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `"Event Transcript Networking Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L550)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `"GDrive CloudGraph Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L142)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `"GDrive Snapshot Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L131)
- `iped.parsers.jdbc.JDBCTableReader::handleClob` · `m.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L205)
- `iped.parsers.jdbc.JDBCTableReader::handleBlob` · `m.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/JDBCTableReader.java#L248)
- `iped.parsers.lnk.LNKShortcutParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L102)
- `iped.parsers.mail.LibpffPSTParser::handleAttachment` · `metadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L589)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `filename` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L689)
- `iped.parsers.mail.win10.Win10MailParser::parse` · `metadataStore.add` · `"Win10 Mail App Store Table"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L241)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `appointment.getEventName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L424)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.set` · `contact.getDisplayName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L478)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `attachment.getFileName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L777)
- `iped.parsers.misc.MultipleParser::getNewMetadata` · `newMetadata.set` · `metadata.get(TikaCoreProperties.RESOURCE_NAME_KEY)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L157)
- `iped.parsers.misc.OFCParser::parse` · `meta.set` · `getBaseName(file.getName()) + ".xls"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L380)
- `iped.parsers.misc.OFXParser::parse` · `meta.set` · `name + ".xls"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1175)
- `iped.parsers.plist.AbstractPListParser::extractDataAsSubItem` · `entryMetadata.add` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L166)
- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.add` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L318)
- `iped.parsers.registry.RegRipperParser::runCmdAndCreateReport` · `reportMetadata.set` · `reportName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L242)
- `iped.parsers.shareaza.ShareazaDownloadParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L88)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L77)
- `iped.parsers.shareaza.ShareazaSearchesDatParser::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaSearchesDatParser.java#L59)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `attach.getFilename()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L157)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `attach.getFilename()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L236)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L195)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `metadataName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L236)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `"WinXTimeline Entry " + i` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L161)

## `expression:TikaCoreProperties.SOURCE_PATH`

- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `entry.getRootDirPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L470)

## `expression:TikaCoreProperties.SUBJECT`

- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L284)

## `expression:TikaCoreProperties.TIKA_CONTENT`

- `iped.parsers.fork.RecursiveMetadataContentHandlerProxy::proxyBackToClient` · `metadata.set` · `contentHandler.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/fork/RecursiveMetadataContentHandlerProxy.java#L110)

## `expression:TikaCoreProperties.TIKA_META_EXCEPTION_WARNING`

- `iped.parsers.compress.PackageParser::parse` · `metadata.add` · `e.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L214)
- `iped.parsers.video.FLVParserWrapper::parse` · `metadata.add` · `e.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/FLVParserWrapper.java#L60)

## `expression:TikaCoreProperties.TITLE`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `folder.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L139)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L198)
- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `requestUrl.substring(requestUrl.lastIndexOf('/') + 1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L121)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.add` · `h.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L186)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `b.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L133)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `h.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L173)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `v.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L137)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `b.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L236)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `h.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L121)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L237)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `me.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L308)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `chatName + "_message_" + msgCount++` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L351)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `String.join("; ", historyEntry.getPageTitles())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L445)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.add` · `entry.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L469)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getApp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L490)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `entry.getModel()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L514)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `currentProvider.substring(currentProvider.lastIndexOf(":") + 1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L138)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.set` · `groupTitle` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L159)
- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L84)
- `iped.parsers.mail.IncrediMailParser::getMailMetadata` · `mailMetadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/IncrediMailParser.java#L233)
- `iped.parsers.mail.LibpffPSTParser::processFolder` · `metadata.set` · `folderName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L258)
- `iped.parsers.mail.LibpffPSTParser::writeOtherProps` · `metadata.set` · `types[i]` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L380)
- `iped.parsers.mail.OutlookPSTParser::safeParse` · `metadata.set` · `pstFile.getMessageStore().getDisplayName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L170)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `folder.getDisplayName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L292)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `objName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L358)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::field` · `metadata.set` · `subject` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L311)
- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.set` · `folder.getDisplayName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L401)
- `iped.parsers.misc.GenericOLEParser::recurseDir` · `metadata.add` · `de.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/GenericOLEParser.java#L99)
- `iped.parsers.misc.OFCParser::parse` · `meta.set` · `getBaseName(file.getName()) + " XLS Parserd"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L381)
- `iped.parsers.misc.OFXParser::parse` · `meta.set` · `name + " XLS Parsed"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1176)
- `iped.parsers.misc.PDFTextParser::icePDFParse` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L287)
- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.add` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L319)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `"ROOT"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L95)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L97)
- `iped.parsers.registry.keys.CertificateKeyParser::parseCertificateKey` · `kmeta.add` · `cert.getSubjectX500Principal().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L80)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `"ROOT"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L57)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `title` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L59)
- `iped.parsers.registry.keys.MRUKeyParser::generateMRUHtml` · `kmeta.add` · `keyValue.getValueName() + "--" + fullPath.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L131)
- `iped.parsers.registry.keys.UserAssistKeyParser::generateUserAssistHtml` · `kmeta.add` · `rot13Name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L132)
- `iped.parsers.security.CertificateParser::parse` · `metadata.set` · `"Certificado:" + cert.getSubjectX500Principal().getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/CertificateParser.java#L127)
- `iped.parsers.security.KeystoreParser::parseCertificate` · `kmeta.add` · `alias` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L163)
- `iped.parsers.security.KeystoreParser::parsePKCS7` · `kmeta.add` · `alias` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L181)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `torrentMeta.set` · `evidenceName + ".torrent"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L556)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L128)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `conv.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L180)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `conv.getTitle() + "_msg_" + msgNum++` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L201)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L243)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L295)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `c.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L149)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L205)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `chatName + "_message_" + msgCount++` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L263)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `c.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L358)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `"Telegram - " + user.getFullname()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L465)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L212)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L272)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `chatName + "_message_" + msgCount++` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L347)
- `iped.parsers.ufed.UfedChatParser::parse` · `chatPreviewMeta.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L182)
- `iped.parsers.ufed.UfedChatParser::extractMessages` · `messageMeta.set` · `messageHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L216)
- `iped.parsers.ufed.UfedChatParser::extractActivityLog` · `activityMeta.set` · `activityHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L237)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `attachHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L162)
- `iped.parsers.ufed.UfedMessageParser::extractActivityLog` · `activityMeta.set` · `activityHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L213)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `attachHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L241)
- `iped.parsers.ufed.UfedMessageParser::extractSharedContacts` · `shareContactMeta.set` · `contactHandler.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L263)
- `iped.parsers.ufed.handler.BaseModelHandler::fillCommonMetadata` · `metadata.set` · `getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L196)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `cMetadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L166)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `"USN journal Entry " + entry.getUSN()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L181)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L194)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `metadataName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L235)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L331)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `account.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L840)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `chatName + "_message_" + msgCount++` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1045)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `c.getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1313)
- `iped.parsers.whatsapp.WhatsAppParser$<anonymous@1780>::run` · `downloadMetadata.set` · `"Dowloaded_item_" + downloadedFiles.incrementAndGet()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1796)

## `expression:UFED_META_PREFIX + "Info:" + info.getKey()`

- `iped.parsers.ufed.handler.BaseModelHandler::fillCommonMetadata` · `metadata.set` · `info.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L219)

## `expression:UFED_META_PREFIX + e.getKey()`

- `iped.parsers.ufed.handler.BaseModelHandler::fillCommonMetadata` · `metadata.set` · `e.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L209)

## `expression:UFED_META_PREFIX + key`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `value.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L51)
- `iped.parsers.ufed.handler.BaseModelHandler::fillFieldMetadata` · `metadata.add` · `DateUtils.formatDate((Date)value)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L258)
- `iped.parsers.ufed.handler.BaseModelHandler::fillFieldMetadata` · `metadata.add` · `value.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L260)

## `expression:UFED_META_PREFIX + key + ":category"`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `value.getCategory()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L52)

## `expression:UFED_META_PREFIX + key + ":domain"`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `value.getDomain()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L53)

## `expression:USN_REASON_PREFIX + value`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `formatedDate` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L195)

## `expression:XMPDM.DURATION.getName()`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Double.toString(duration / 1000)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L525)

## `expression:algo`

- `iped.engine.task.HashTask::process` · `evidence.setExtraAttribute` · `hashString` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashTask.java#L191)

## `expression:aname`

- `iped.parsers.fork.UniqueMetadataContentHandler::startElement` · `metadata.add` · `content` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/fork/UniqueMetadataContentHandler.java#L43)

## `expression:className`

- `iped.engine.task.RemoteImageClassifierTask::processResult` · `evidence.setExtraAttribute` · `classProb` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L548)

## `expression:destMeta`

- `iped.parsers.util.MetadataUtil::normalizeRecipients` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L606)
- `iped.parsers.util.MetadataUtil::normalizeRecipients` · `metadata.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L622)

## `expression:eventKey`

- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.add` · `date` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L170)

## `expression:f.name()`

- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `fieldList` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L703)
- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `IndexItem.getCastedValue(c, f)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L705)
- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.getMetadata().add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L709)
- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.getMetadata().add` · `casted.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L713)
- `iped.engine.task.index.IndexItem::getItem` · `evidence.setExtraAttribute` · `fieldList` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L995)
- `iped.engine.task.index.IndexItem::getItem` · `evidence.setExtraAttribute` · `getCastedValue(c, f)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L997)
- `iped.engine.task.index.IndexItem::getItem` · `evidence.getMetadata().add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L1001)
- `iped.engine.task.index.IndexItem::getItem` · `evidence.getMetadata().add` · `casted.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L1005)

## `expression:first`

- `iped.parsers.util.MetadataUtil::normalizeCase` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L520)

## `expression:getEventName(entry.getEventName())`

- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `format(entry.getTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L471)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.set` · `format(entry.getTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L491)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `format(entry.getTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L515)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `format(entry.getTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L538)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.set` · `format(entry.getUTCTimestamp())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L555)

## `expression:hash.toString()`

- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L654)

## `expression:importanceMeta`

- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.add` · `Messages.getString("OutlookPSTParser.ImportanceNormal")` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L585)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.add` · `Messages.getString("OutlookPSTParser.ImportanceHigh")` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L588)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.add` · `Messages.getString("OutlookPSTParser.ImportanceLow")` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L591)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.add` · `Messages.getString("OutlookPSTParser.ImportanceNormal")` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L594)

## `expression:key`

- `iped.engine.task.NamedEntityTask::process` · `evidence.getMetadata().add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L180)
- `iped.engine.task.NamedEntityTask::cleanHugeResults` · `meta.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L205)
- `iped.engine.task.NamedEntityTask::cleanHugeResults` · `meta.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/NamedEntityTask.java#L207)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `classParts[1]` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L868)
- `iped.engine.task.RemoteImageClassifierTask::process` · `evidence.setExtraAttribute` · `Double.parseDouble(classParts[1])` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/RemoteImageClassifierTask.java#L870)
- `iped.engine.task.regex.RegexTask::processRegex` · `evidence.setExtraAttribute` · `hitsMap.values()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexTask.java#L361)
- `iped.engine.task.regex.RegexTask::processRegex` · `evidence.setExtraAttribute` · `hitsMap.values()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/regex/RegexTask.java#L374)
- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.add` · `meta.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L541)
- `iped.engine.task.video.VideoThumbTask::generateSubitems` · `newItem.setExtraAttribute` · `hashDbAttrs.get(key)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L603)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.add` · `r` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L509)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.add` · `r` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L687)
- `iped.parsers.util.MetadataUtil::removeIgnorable` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L364)
- `iped.parsers.util.MetadataUtil::removeIgnorable` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L370)
- `iped.parsers.util.MetadataUtil::removeIgnorable` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L381)
- `iped.parsers.util.MetadataUtil::removeIgnorable` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L383)
- `iped.parsers.util.MetadataUtil::removeDuplicateValues` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L497)
- `iped.parsers.util.MetadataUtil::removeDuplicateValues` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L499)
- `iped.parsers.util.MetadataUtil::normalizeCase` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L518)
- `iped.parsers.util.MetadataUtil::normalizeKeys2` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L538)
- `iped.parsers.util.MetadataUtil::normalizeKeys2` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L554)
- `iped.parsers.util.MetadataUtil::prefixBasicMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L631)
- `iped.parsers.util.MetadataUtil::includePrefix` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L656)
- `iped.parsers.util.MetadataUtil::prefixCommonMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L666)
- `iped.parsers.util.MetadataUtil::cleanHtmlMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L778)
- `iped.parsers.util.MetadataUtil::clone` · `clone.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L809)
- `iped.parsers.util.MetadataUtil::removeExtraValsFromSingleValueKeys` · `metadata.set` · `values[values.length - 1]` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L847)
- `iped.parsers.util.MetadataUtil::fixImageDimension` · `metadata.set` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L895)
- `iped.parsers.video.FLVParserWrapper::parse` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/video/FLVParserWrapper.java#L55)

## `expression:lat`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().set` · `item.getMetadata().get(lat)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1015)

## `expression:linkedItemsProperty`

- `iped.parsers.ufed.handler.BaseModelHandler::updateLinkedItemsAndSharedHashes` · `metadata.set` · `linkedItems.toArray(new String[]{})` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L148)

## `expression:lon`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().set` · `item.getMetadata().get(lon)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1016)

## `expression:m.group(1)`

- `iped.parsers.external.ExternalParser::extractMetadata` · `metadata.add` · `m.group(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L518)

## `expression:meta`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `out.format(parseDate(value))` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L851)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L871)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1045)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1053)

## `expression:meta + ":format"`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `"base64"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L868)

## `expression:metaKey`

- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.add` · `data.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L181)

## `expression:metaPrefix`

- `iped.parsers.util.MetadataUtil::addCustomMetadataPrefix` · `customMetadataPrefixes.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L89)

## `expression:metadataField`

- `iped.parsers.mail.RFC822Parser$MailContentHandler::processAddressList` · `metadata.add` · `recipient` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L452)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::processAddressList` · `metadata.add` · `recipient` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L459)
- `iped.viewers.EmailViewer$MailContentHandler::processAddressList` · `metadata.add` · `decodeIfUtf8(getDisplayString(addressList.get(i)))` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L715)
- `iped.viewers.EmailViewer$MailContentHandler::processAddressList` · `metadata.add` · `decodeIfUtf8(eachTo.trim())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-viewers/iped-viewers-impl/src/main/java/iped/viewers/EmailViewer.java#L720)

## `expression:metadataName`

- `iped.parsers.util.BeanMetadataExtraction::fillMetadataForNonBeanValue` · `entryMetadata.add` · `DateUtil.dateToString((Date)value)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L291)
- `iped.parsers.util.BeanMetadataExtraction::fillMetadataForNonBeanValue` · `entryMetadata.add` · `value.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L293)

## `expression:metadataPatterns.get(p)`

- `iped.parsers.external.ExternalParser::extractMetadata` · `metadata.add` · `m.group(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/external/ExternalParser.java#L516)

## `expression:name`

- `iped.parsers.misc.MultipleParser::mergeMetadata` · `metadata.add` · `newVal` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/MultipleParser.java#L170)
- `iped.parsers.ufed.UfedChatParser::parse` · `chatPreviewMeta.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L170)

## `expression:newKey`

- `iped.parsers.util.MetadataUtil::normalizeKeys2` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L540)
- `iped.parsers.util.MetadataUtil::cleanHtmlMeta` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L780)

## `expression:newName`

- `iped.parsers.util.MetadataUtil::renameKeys` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L822)
- `iped.parsers.util.MetadataUtil::renameKeys` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L835)

## `expression:null`

- `iped.parsers.util.MetadataUtil::normalizeMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L391)

## `expression:oldName`

- `iped.parsers.util.MetadataUtil::renameKeys` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L819)
- `iped.parsers.util.MetadataUtil::renameKeys` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L829)

## `expression:org.apache.tika.metadata.Message.MESSAGE_FROM`

- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `d.getAuthor().getFullUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L359)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `m.getFrom().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L278)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L360)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `remote` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L367)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1065)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `remote` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1072)

## `expression:org.apache.tika.metadata.Message.MESSAGE_TO`

- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.add` · `participant` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L368)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `chatName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L372)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `to` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L283)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `e.getContact(m.getToId()).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L288)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `m.getChat().getC().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L290)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `account.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L292)
- `iped.parsers.threema.ThreemaParser::fillGroupRecipients` · `meta.add` · `to` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L338)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.add` · `remote` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L364)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.add` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L371)
- `iped.parsers.whatsapp.WhatsAppParser::fillGroupRecipients` · `meta.add` · `to` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1034)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.add` · `remote` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1069)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.add` · `local` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1076)

## `expression:p.getName()`

- `iped.engine.task.ParsingTask::removeMetadataAndDuplicates` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L762)
- `iped.parsers.util.MetadataUtil::removeDuplicateKeys` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L435)

## `expression:prefix`

- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `getTitle()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L46)

## `expression:prefix + CONVERSATION_SUFFIX_ID`

- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `StringUtils.firstNonBlank(model.getIdentifier(), ref.getUserID())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L49)
- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `model.getIdentifier()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L54)

## `expression:prefix + CONVERSATION_SUFFIX_NAME`

- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `StringUtils.firstNonBlank(model.getName(), ref.getName())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L50)
- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `model.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L55)

## `expression:prefix + CONVERSATION_SUFFIX_PHONE`

- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `ref.getPhoneNumber()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L51)

## `expression:prefix + CONVERSATION_SUFFIX_USERNAME`

- `iped.parsers.ufed.handler.PartyHandler::fillMetadata` · `metadata.add` · `ref.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/PartyHandler.java#L52)

## `expression:prefix + key`

- `iped.parsers.util.MetadataUtil::includePrefix` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L658)

## `expression:prop`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `label` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1068)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `amount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1106)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `currency` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1112)
- `iped.parsers.mail.OutlookPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L319)

## `expression:prop.getName()`

- `iped.engine.task.ParsingTask::removeMetadataAndDuplicates` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L758)
- `iped.parsers.database.MSAccessParser::parse` · `metadata.set` · `prop.getValue().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/MSAccessParser.java#L96)

## `expression:props[10]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `Long.toString(entry.getSecurityId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L204)

## `expression:props[1]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `entry.getFileName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L188)

## `expression:props[2]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `entry.getFullPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L189)

## `expression:props[3]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `Long.toString(entry.getUSN())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L190)

## `expression:props[5]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L196)

## `expression:props[6]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `"0x" + Util.byteArrayToHex(entry.getMftRef())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L198)

## `expression:props[7]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `"0x" + Util.byteArrayToHex(entry.getParentMftRef())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L199)

## `expression:props[8]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L201)

## `expression:props[9]`

- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `Long.toString(entry.getSourceInformation())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L203)

## `expression:recipMetaDisplayName.getName()`

- `iped.parsers.util.MetadataUtil::normalizeRecipients` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L609)

## `expression:recipMetaEmail.getName()`

- `iped.parsers.util.MetadataUtil::normalizeRecipients` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L610)

## `expression:recipMetaName.getName()`

- `iped.parsers.util.MetadataUtil::normalizeRecipients` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L608)

## `expression:sharedHashesProperty`

- `iped.parsers.ufed.handler.BaseModelHandler::updateLinkedItemsAndSharedHashes` · `metadata.set` · `sharedHashes.toArray(new String[]{})` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L156)

## `expression:strings[0]`

- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `parseQuery(strings[1], bean)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L164)

## `ext`

- Declaração `iped.properties.BasicProps.EXT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L13)

## `extMismatch`

- `iped.engine.task.SetTypeTask::process` · `evidence.setExtraAttribute` · `!ext.equals(evidence.getExt())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/SetTypeTask.java#L40)

## `externalThumb`

- `iped.engine.task.ImageThumbTask::createImageThumb` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ImageThumbTask.java#L371)

## `extractedFile`

- Declaração `iped.properties.ExtraProperties.EXTRACTED_FILE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L181)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L208)

## `faceAge:labels`

- Declaração `iped.properties.ExtraProperties.FACE_AGE_LABELS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L191)

## `face_count`

- Declaração `iped.properties.ExtraProperties.FACE_COUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L185)

## `face_encodings`

- Declaração `iped.properties.ExtraProperties.FACE_ENCODINGS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L189)
- `iped.app.ui.SimilarFacesFilterActions$FaceFeatureExtractor::call` · `item.setExtraAttribute` · `faceEncodings` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarFacesFilterActions.java#L280)
- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `featuresList` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L728)

## `face_locations`

- Declaração `iped.properties.ExtraProperties.FACE_LOCATIONS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L187)

## `fileOpened`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getFileOpened()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L176)

## `fileSystemId`

- Declaração `iped.properties.BasicProps.FILESYSTEM_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L38)
- `iped.engine.datasource.SleuthkitReader::addItem` · `evidence.setExtraAttribute` · `Long.toString(fileSystemId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L981)

## `fileSystemOwner`

- `iped.engine.datasource.FolderTreeReader::getEvidence` · `item.setExtraAttribute` · `owner.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/FolderTreeReader.java#L133)

## `filename`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getFilename()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L153)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getFilename()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L145)

## `firstInstallDate`

- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `format(entry.getFirstInstallDate())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L518)

## `format`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `format` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L522)

## `framerate`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Float.toString(fps)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L516)

## `fullPath`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getFullPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L177)

## `geo:featureString`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `jsonArray.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L161)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `str` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L216)

## `geo:isTrack`

- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `"1"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L144)

## `globalId`

- Declaração `iped.properties.ExtraProperties.GLOBAL_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L18)
- `iped.engine.util.Util::generateTrackID` · `item.setExtraAttribute` · `globalId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/util/Util.java#L239)

## `group`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getGroup()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L183)

## `groupAppActivityId`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getGroupAppActivityId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L208)

## `hasChildren`

- Declaração `iped.properties.BasicProps.HASCHILD` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L27)
- `iped.engine.task.ParsingTask::handleMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L476)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L613)
- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L135)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `downloadsMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L120)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `historyMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L164)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `searchesMetadata.set` · `"false"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L204)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `historyMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L159)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `bookmarksMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L112)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `historyMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L152)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `downloadsMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L192)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `historyMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L115)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `downloadMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L161)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `bookmarkMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L213)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `historyMetadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L99)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L193)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `metadataHistory.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L155)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `inventoryAppsMeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L194)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `appInteractMeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L232)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `devicesMeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L270)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `censusMeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L308)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `networkingMeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L345)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L92)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L54)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L126)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L184)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L229)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L278)
- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L357)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L340)

## `hasSubitem`

- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L674)
- `iped.engine.task.EmbeddedDiskProcessTask::process` · `item.setExtraAttribute` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/EmbeddedDiskProcessTask.java#L218)
- `iped.engine.task.ParsingTask::parseEmbedded` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L623)

## `hasThumb`

- `iped.engine.task.ThumbTask::hasThumb` · `evidence.setExtraAttribute` · `thumb.length > 0` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ThumbTask.java#L47)
- `iped.engine.task.ThumbTask::hasThumb` · `evidence.setExtraAttribute` · `thumbFile.length() != 0` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ThumbTask.java#L60)
- `iped.engine.task.ThumbTask::updateHasThumb` · `evidence.setExtraAttribute` · `hasThumb` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ThumbTask.java#L105)

## `hash`

- Declaração `iped.properties.BasicProps.HASH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L24)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L616)

## `hashDB:infoFromParent`

- `iped.engine.task.video.VideoThumbTask::generateSubitems` · `newItem.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L605)

## `hashDb:`

- Declaração `iped.properties.ExtraProperties.HASHDB_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L193)

## `hashDb:set`

- Declaração `iped.properties.ExtraProperties.HASHDB_SET` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L197)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L227)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L277)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L314)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L393)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1098)

## `hashDb:status`

- Declaração `iped.properties.ExtraProperties.HASHDB_STATUS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L196)
- `iped.engine.task.HashDBLookupTask::process` · `evidence.setExtraAttribute` · `status` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashDBLookupTask.java#L269)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L225)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L275)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L312)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L391)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1096)

## `html:`

- Declaração `iped.properties.ExtraProperties.HTML_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L111)

## `id`

- Declaração `iped.properties.BasicProps.ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L8)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L206)

## `ignoredHardLink`

- `iped.engine.task.IgnoreHardLinkTask::process` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/IgnoreHardLinkTask.java#L108)

## `image:`

- Declaração `iped.properties.ExtraProperties.IMAGE_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L105)

## `image:AnimationFrames`

- Declaração `iped.properties.ExtraProperties.ANIMATION_FRAMES_PROP` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L203)
- `iped.engine.task.video.VideoThumbTask::checkAnimatedImage` · `evidence.getMetadata().set` · `String.valueOf(numImages)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L700)

## `imageFeatures`

- `iped.app.ui.SimilarImagesFilterActions::searchSimilarImages` · `item.setExtraAttribute` · `new ImageSimilarity().extractFeatures(img)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-app/src/main/java/iped/app/ui/SimilarImagesFilterActions.java#L109)
- `iped.engine.task.index.IndexItem::getItem` · `evidence.setExtraAttribute` · `bytesRef.bytes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L937)
- `iped.engine.task.similarity.ImageSimilarityTask::process` · `evidence.setExtraAttribute` · `features` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/similarity/ImageSimilarityTask.java#L117)

## `inFatFs`

- `iped.engine.datasource.IPEDReader::insertIntoProcessQueue` · `evidence.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/IPEDReader.java#L551)
- `iped.engine.datasource.SleuthkitReader::addItem` · `evidence.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L957)
- `iped.engine.task.FragmentLargeBinaryTask::addFragmentFile` · `fragFile.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/FragmentLargeBinaryTask.java#L107)

## `inFocusDurationMS`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getInFocusDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L496)

## `incompleteTorrent`

- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L95)
- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L138)

## `info`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getInfo()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L179)

## `installDate`

- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `format(entry.getInstallDate())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L472)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `format(entry.getInstallDate())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L517)

## `instanceId`

- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `entry.getInstanceId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L516)

## `ioError`

- `iped.engine.task.HashTask::process` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/HashTask.java#L201)

## `iped.properties.BasicProps.SET`

- Declaração `iped.properties.BasicProps.SET` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L46)

## `iped.properties.ExtraProperties.COMMUNICATION_BASIC_PROPS`

- Declaração `iped.properties.ExtraProperties.COMMUNICATION_BASIC_PROPS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L205)

## `iped.properties.ExtraProperties.MESSAGE_ATTACHMENT_COUNT`

- Declaração `iped.properties.ExtraProperties.MESSAGE_ATTACHMENT_COUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L87)

## `iped.properties.ExtraProperties.MESSAGE_IS_ATTACHMENT`

- Declaração `iped.properties.ExtraProperties.MESSAGE_IS_ATTACHMENT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L85)

## `iped.properties.ExtraProperties.TIKA_PARSER_USED`

- Declaração `iped.properties.ExtraProperties.TIKA_PARSER_USED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L20)

## `iped.properties.MediaTypes.mediaTypeRegistry`

- Declaração `iped.properties.MediaTypes.mediaTypeRegistry` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L41)

## `isBackupFrom`

- `iped.parsers.whatsapp.WhatsAppParser::addBackupMessage` · `i.getMetadata().set` · `main.getExtraAttribute(ExtraProperties.GLOBAL_ID).toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L625)

## `isDecodedData`

- Declaração `iped.properties.ExtraProperties.DECODED_DATA` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L177)
- `iped.engine.task.ParsingTask::parseEmbedded` · `subItem.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L645)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L647)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L186)
- `iped.parsers.browsers.chrome.CacheIndexParser::parse` · `entryMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/CacheIndexParser.java#L123)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `downloadsMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L121)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L152)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `historyMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L165)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L192)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `searchesMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L205)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `historyMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L160)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L186)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `bookmarksMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L113)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L139)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `historyMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L153)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L179)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `downloadsMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L193)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L223)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `historyMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L116)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L143)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `downloadMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L162)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L195)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `bookmarkMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L214)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L240)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `historyMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L100)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L127)
- `iped.parsers.database.EDBParser::parse` · `tableMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/database/EDBParser.java#L127)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L315)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L360)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `metadataHistory.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L156)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `inventoryAppsMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L195)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `appInteractMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L233)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `devicesMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L271)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `censusMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L309)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `networkingMeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L346)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L441)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L465)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L486)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L510)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L534)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L551)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L143)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L132)
- `iped.parsers.jdbc.AbstractDBParser::parseTables` · `tableM.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/jdbc/AbstractDBParser.java#L89)
- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L291)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L363)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L466)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L422)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L476)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L633)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L780)
- `iped.parsers.misc.OFCParser::parse` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L383)
- `iped.parsers.misc.OFXParser::parse` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1179)
- `iped.parsers.registry.RegRipperParser::runCmdAndCreateReport` · `reportMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/RegRipperParser.java#L244)
- `iped.parsers.registry.keys.AresKeyParser::parse` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/AresKeyParser.java#L89)
- `iped.parsers.registry.keys.CertificateKeyParser::parseCertificateKey` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/CertificateKeyParser.java#L81)
- `iped.parsers.registry.keys.HtmlKeyParser::parse` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/HtmlKeyParser.java#L52)
- `iped.parsers.registry.keys.MRUKeyParser::generateMRUHtml` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/MRUKeyParser.java#L133)
- `iped.parsers.registry.keys.UserAssistKeyParser::generateUserAssistHtml` · `kmeta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/registry/keys/UserAssistKeyParser.java#L134)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L138)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L185)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L203)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L245)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L291)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L155)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L209)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L270)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L364)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L470)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L211)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L275)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L354)
- `iped.parsers.ufed.UfedChatParser::parse` · `chatPreviewMeta.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L185)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `cMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L165)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L183)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L126)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L334)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L846)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1052)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1320)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L162)

## `isDir`

- Declaração `iped.properties.BasicProps.ISDIR` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L25)

## `isGroupMessage`

- Declaração `iped.properties.ExtraProperties.IS_GROUP_MESSAGE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L81)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillMissingInfo` · `item.getMetadata().set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1197)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L373)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L284)
- `iped.parsers.threema.ThreemaParser::fillGroupRecipients` · `meta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L339)
- `iped.parsers.whatsapp.WhatsAppParser::fillGroupRecipients` · `meta.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1035)

## `isLocalOnly`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getIsLocalOnly()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L189)

## `isRoot`

- Declaração `iped.properties.BasicProps.ISROOT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L26)

## `is_folder`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getIsFolder()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L151)

## `is_shared`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getShared()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L157)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getShared()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L150)

## `itemVirtualIdentifier`

- Declaração `iped.properties.ExtraProperties.ITEM_VIRTUAL_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L129)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L680)
- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `Integer.toString(id)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L141)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `downloadsMetadata.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L119)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `historyMetadata.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L163)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `searchesMetadata.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L203)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `historyMetadata.add` · `String.valueOf(virtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L158)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `bookmarksMetadata.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L111)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `historyMetadata.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L151)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `downloadsMetadata.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L191)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `historyMetadata.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L114)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `downloadMetadata.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L160)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `bookmarkMetadata.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L212)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `historyMetadata.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L98)
- `iped.parsers.compress.PackageParser::createParent` · `entrydata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L375)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L396)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `header.getFileNameString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L155)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `item.getPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L366)
- `iped.parsers.compress.SevenZipParser::parseMissingSubFolder` · `entrydata.set` · `path` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L391)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.set` · `Integer.toString(chatVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L239)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `metadataHistory.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L154)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `inventoryAppsMeta.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L193)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `appInteractMeta.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L231)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `devicesMeta.add` · `String.valueOf(3)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L269)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `censusMeta.add` · `String.valueOf(4)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L307)
- `iped.parsers.eventtranscript.EventTranscriptParser::parse` · `networkingMeta.add` · `String.valueOf(5)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L344)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `providerVid` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L139)
- `iped.parsers.mail.LibpffPSTParser::processFolder` · `metadata.set` · `String.valueOf(++virtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L259)
- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `String.valueOf(++virtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L289)
- `iped.parsers.mail.LibpffPSTParser::handleAttachment` · `metadata.set` · `String.valueOf(++virtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L587)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `String.valueOf(folder.getDescriptorNodeId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L297)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `String.valueOf(obj.getDescriptorNodeId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L361)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `virtualId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L467)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `parent + "_attach" + x` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L697)
- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.set` · `FOLDER_VIRTUAL_ID_PREFIX + folder.getRowId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L404)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `APPT_VIRTUAL_ID_PREFIX + appointment.getRowId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L423)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.set` · `APPT_VIRTUAL_ID_PREFIX + contact.getRowId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L477)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `virtualId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L634)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `ATTACH_VIRTUAL_ID_PREFIX + rowId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L781)
- `iped.parsers.skype.SkypeParser::parse` · `chatMetadata.set` · `conv.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L183)
- `iped.parsers.telegram.TelegramParser::generateChat` · `chatMetadata.set` · `Long.toString(c.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L207)
- `iped.parsers.threema.ThreemaParser::createReport` · `chatMetadata.set` · `Integer.toString(chatVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L274)
- `iped.parsers.ufed.UfedChatParser::parse` · `chatPreviewMeta.set` · `virtualId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L183)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `Integer.toString(seq)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L258)
- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L355)
- `iped.parsers.whatsapp.WhatsAppParser::createReport` · `chatMetadata.set` · `Integer.toString(chatVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L333)

## `jsonData`

- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `entry.getDataJSON()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L540)

## `jumpList:appID`

- `iped.engine.task.jumplist.JumpListTask::processAutomaticDestinationsEntry` · `evidence.getMetadata().set` · `appID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/jumplist/JumpListTask.java#L104)

## `jumpList:appName`

- `iped.engine.task.jumplist.JumpListTask::processAutomaticDestinationsEntry` · `evidence.getMetadata().set` · `appName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/jumplist/JumpListTask.java#L108)

## `jumpList:ids`

- `iped.engine.task.jumplist.JumpListTask::processExecutables` · `evidence.getMetadata().add` · `appID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/jumplist/JumpListTask.java#L130)

## `keystore:password`

- `iped.parsers.security.KeystoreParser::parse` · `metadata.set` · `password` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/security/KeystoreParser.java#L97)

## `language:all_detected`

- `iped.engine.task.LanguageDetectTask::process` · `evidence.setExtraAttribute` · `langList` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/LanguageDetectTask.java#L117)

## `lastModified`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getLastModified()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L195)

## `lastModifiedOnClient`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getLastModifiedOnClient()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L196)

## `ledCarvedMD5`

- `iped.engine.task.carver.LedCarveTask::process` · `carvedItem.setExtraAttribute` · `ledItem.getMD5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/carver/LedCarveTask.java#L222)

## `linkedItems`

- Declaração `iped.properties.ExtraProperties.LINKED_ITEMS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L97)
- `iped.engine.task.jumplist.JumpListTask::processAutomaticDestinationsEntry` · `evidence.getMetadata().add` · `linkQuery` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/jumplist/JumpListTask.java#L112)
- `iped.parsers.bittorrent.BitTorrentResumeDatEntryParser::parse` · `metadata.add` · `BasicProps.HASH + ":" + item.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L115)
- `iped.parsers.bittorrent.BitTorrentResumeDatEntryParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L121)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.add` · `BasicProps.HASH + ":" + item.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L125)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L131)
- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.add` · `BasicProps.HASH + ":" + file.item.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L156)
- `iped.parsers.bittorrent.TorrentFileParser::linkTorrentToItem` · `metadata.add` · `key + ":" + val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L413)
- `iped.parsers.bittorrent.TransmissionResumeParser::parse` · `metadata.add` · `BasicProps.HASH + ":" + torrentItem.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L122)
- `iped.parsers.bittorrent.TransmissionResumeParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L128)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.add` · `BasicProps.HASH + ":" + sticker.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L254)
- `iped.parsers.discord.DiscordParser::parseDiscord` · `chatmetadata.add` · `BasicProps.HASH + ":" + da.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L278)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.add` · `BasicProps.HASH + ":" + da.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L378)
- `iped.parsers.emule.EmuleCollectionParser::parse` · `metadata.add` · `linkedItens` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/EmuleCollectionParser.java#L229)
- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.set` · `BasicProps.TRACK_ID + ":" + trackId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L377)
- `iped.parsers.mail.RFC822Parser$MailContentHandler::body` · `metadata.add` · `BasicProps.HASH + ":" + attach.getHash() + " && " + BasicProps.PATH + ":\"Attachments\\/" + mailNumber + "\""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/RFC822Parser.java#L245)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.add` · `attach.getCaseQuery()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L712)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `attachment.getCaseQuery()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L784)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.add` · `BasicProps.HASH + ":" + item.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L273)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `referenceQuery` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L221)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.add` · `BasicProps.HASH + ":" + t.getItem().getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L269)
- `iped.parsers.skype.SkypeParser::storeSharedHashes` · `metadata.add` · `BasicProps.HASH + ":" + sm.getAnexoUri().getCacheFile().getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L355)
- `iped.parsers.telegram.TelegramParser::storeLinkedHashes` · `metadata.add` · `BasicProps.HASH + ":" + m.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L123)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `BasicProps.HASH + ":" + media.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L310)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `revertEscapeQuery(m.getMediaQuery())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L385)
- `iped.parsers.threema.ThreemaParser::storeLinkedHashes` · `metadata.add` · `query` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L422)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.add` · `parseQuery(resolvedReferencedQuery, bean)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L156)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `revertEscapeQuery(m.getMediaQuery())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1093)
- `iped.parsers.whatsapp.WhatsAppParser::storeLinkedHashes` · `metadata.add` · `query` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1144)

## `lnk:accessed`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getAccessDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L157)

## `lnk:cmdLineArgs`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getCommandLineArgs()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L161)

## `lnk:commonPath`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `getUnicodeValue(lnkObj, lnkLoc.getCommonPathUnicode(), lnkLoc.getCommonPath())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L175)

## `lnk:created`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getCreateDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L155)

## `lnk:description`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getDescription()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L159)

## `lnk:driveSerial`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkLoc.getDriveSerial()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L180)

## `lnk:driveType`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkLoc.getDriveTypeStr()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L179)

## `lnk:fullLocalPath`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `fullLocalPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L183)

## `lnk:linkAttributes`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `flagStr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L167)

## `lnk:localPath`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `getUnicodeValue(lnkObj, lnkLoc.getLocalPathUnicode(), lnkLoc.getLocalPath())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L174)

## `lnk:modified`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getModifiedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L156)

## `lnk:networkDeviceName`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `getUnicodeValue(lnkObj, lnkLoc.getNetDevNameUnicode(), lnkLoc.getNetDevName())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L178)

## `lnk:networkShare`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `getUnicodeValue(lnkObj, lnkLoc.getNetShareUnicode(), lnkLoc.getNetShare())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L177)

## `lnk:targetAttributes`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `flagStr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L164)

## `lnk:targetDifferentMetadata`

- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.add` · `BasicProps.CREATED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L385)
- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.add` · `BasicProps.MODIFIED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L391)
- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.add` · `BasicProps.LENGTH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L395)
- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.add` · `BasicProps.NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L399)

## `lnk:targetReferenceStrategy`

- `iped.parsers.lnk.LNKShortcutParser::makeReference` · `metadata.set` · `LNK_TARGET_REF_STRATEGY_MFT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L241)
- `iped.parsers.lnk.LNKShortcutParser::makeReference` · `metadata.set` · `LNK_TARGET_REF_STRATEGY_RELATIVEPATH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L251)
- `iped.parsers.lnk.LNKShortcutParser::makeReference` · `metadata.set` · `LNK_TARGET_REF_STRATEGY_FULLLOCALPATH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L261)

## `lnk:targetReferenced`

- `iped.parsers.lnk.LNKShortcutParser::setReferenceMetadata` · `metadata.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L374)

## `lnk:targetSize`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `Long.toString(lnkObj.getFileSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L162)

## `lnk:volumeLabel`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.add` · `getUnicodeValue(lnkObj, lnkLoc.getVolumeLabelUnicode(), lnkLoc.getVolumeLabel())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L176)

## `lnk:workingDir`

- `iped.parsers.lnk.LNKShortcutParser::setMetadata` · `metadata.set` · `lnkObj.getWorkingDir()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/lnk/LNKShortcutParser.java#L160)

## `localPath`

- Declaração `iped.properties.ExtraProperties.LOCAL_PATH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L137)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `d.getDownloadedLocalPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L143)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `d.getDownloadedLocalPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L214)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `d.getDownloadedLocalPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L185)

## `local_filename`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getLocalFilename()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L153)

## `local_md5`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getLocalMd5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L155)

## `local_modified`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getLocalModified()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L156)

## `local_parent`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getLocalParent()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L152)

## `local_size`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getLocalSize()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L154)

## `manufacturer`

- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `entry.getManufacturer()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L519)

## `matchID`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getMatchID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L203)

## `md5_check`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getMd5Check()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L157)

## `md5_hash`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.set` · `entry.getMd5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L155)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.set` · `entry.getMd5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L146)

## `mediaMime`

- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getMediaMime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L379)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getMediaMime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1087)

## `mediaName`

- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.add` · `media.getMediaName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L300)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getMediaName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L378)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getMediaName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1086)

## `mediaSize`

- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `Long.toString(media.getMediaSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L306)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `Long.toString(m.getMediaSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L381)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `Long.toString(m.getMediaSize())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1089)

## `message/x-chat-message`

- Declaração `iped.properties.MediaTypes.CHAT_MESSAGE_MIME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L12)

## `messageStatus`

- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `String.valueOf(sm.getChatMessageStatus())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L211)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getMessageStatus().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L402)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getMessageStatus().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1110)

## `meta:`

- Declaração `iped.properties.ExtraProperties.GENERIC_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L99)

## `metaAddress`

- Declaração `iped.properties.BasicProps.META_ADDRESS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L36)
- `iped.engine.datasource.SleuthkitReader::addItem` · `evidence.setExtraAttribute` · `Long.toString(absFile.getMetaAddr())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/SleuthkitReader.java#L972)

## `modToInternalTimeDiff`

- Declaração `iped.properties.ExtraProperties.MOD_TO_INTERNAL_TIME_DIFF` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L183)

## `modified`

- Declaração `iped.properties.BasicProps.MODIFIED` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L18)

## `name`

- Declaração `iped.properties.BasicProps.NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L12)
- `iped.parsers.threema.ThreemaParser::extractMediaFilesFromDatabase` · `embedFileData.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L199)

## `nudityClass`

- `iped.engine.task.die.DIETask::update` · `evidence.setExtraAttribute` · `classe` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/die/DIETask.java#L338)

## `nudityScore`

- `iped.engine.task.die.DIETask::update` · `evidence.setExtraAttribute` · `score` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/die/DIETask.java#L336)

## `numCarved`

- `iped.engine.task.carver.BaseCarveTask::addOffsetFile` · `parentEvidence.setExtraAttribute` · `numCarved + 1` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/carver/BaseCarveTask.java#L127)

## `numCarvedAndFrags`

- `iped.engine.task.carver.BaseCarveTask::addOffsetFile` · `parentEvidence.setExtraAttribute` · `numSubitems.intValue() + 1` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/carver/BaseCarveTask.java#L134)

## `numSubItems`

- `iped.engine.task.EmbeddedDiskProcessTask::process` · `item.setExtraAttribute` · `numSubitems` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/EmbeddedDiskProcessTask.java#L219)
- `iped.engine.task.ParsingTask::safeProcess` · `evidence.setExtraAttribute` · `numSubitems` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L423)

## `ocrCharCount`

- `iped.engine.task.ParsingTask::handleMetadata` · `evidence.setExtraAttribute` · `charCount` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L441)
- `iped.engine.task.ParsingTask::handleMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L442)
- `iped.engine.task.index.IndexItem::` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexItem.java#L159)
- `iped.parsers.ocr.OCRParser::parse` · `metadata.set` · `Integer.toString(charCount)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ocr/OCRParser.java#L431)

## `office:`

- Declaração `iped.properties.ExtraProperties.OFFICE_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L113)

## `offset`

- Declaração `iped.properties.BasicProps.OFFSET` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L31)

## `order`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getOrder()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L173)

## `originalBodyPath`

- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.add` · `appointment.getBodyOriginalPath()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L429)

## `originalPayload`

- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `historyEntry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L455)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.add` · `entry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L476)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L500)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `entry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L524)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `entry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L541)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `entry.getJSONPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L560)
- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getOriginalPayload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L211)

## `original_size`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getOriginalSize()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L148)

## `p2p:`

- Declaração `iped.properties.ExtraProperties.P2P_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L127)

## `p2p:fileSize`

- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.set` · `Long.toString(fileLen)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L202)

## `p2p:shared`

- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L702)

## `p2p:sharedFlag`

- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.set` · `sharedStr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L698)

## `p2p:torrentCreationDate`

- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.set` · `DateUtil.dateToString(df.parse(info.creationDate))` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L195)

## `p2p:torrentFilesFoundInCase`

- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.set` · `String.valueOf(foundInCase)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L208)

## `p2p:torrentInfoHash`

- `iped.parsers.bittorrent.TorrentFileParser::parse` · `metadata.set` · `info.infoHash` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TorrentFileParser.java#L203)

## `p2p:totalDownloaded`

- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.set` · `Long.toString(totalDownloaded)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L430)

## `p2pHistoryEntries`

- Declaração `iped.properties.ExtraProperties.P2P_REGISTRY_COUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L91)
- `iped.parsers.ares.AresParser::parse` · `metadata.set` · `String.valueOf(l.size())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L117)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.set` · `String.valueOf(numEntries)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L183)
- `iped.parsers.emule.KnownMetParser::parse` · `metadata.set` · `String.valueOf(l.size())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L124)
- `iped.parsers.emule.PartMetParser::parse` · `metadata.set` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L93)
- `iped.parsers.shareaza.ShareazaDownloadParser::parse` · `metadata.set` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L96)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::parse` · `metadata.set` · `Integer.toString(numRegistros)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L174)

## `packageIdHash`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getPackageIdHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L205)

## `parent`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getParent()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L152)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getParent()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L144)

## `parentActivityId`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getParentActivityId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L210)

## `parentId`

- Declaração `iped.properties.BasicProps.PARENTID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L9)

## `parentIds`

- Declaração `iped.properties.BasicProps.PARENTIDs` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L10)

## `parentTrackId`

- Declaração `iped.properties.BasicProps.PARENT_TRACK_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L43)

## `parentViewPosition`

- Declaração `iped.properties.ExtraProperties.PARENT_VIEW_POSITION` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L163)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `String.valueOf(d.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L358)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `String.valueOf(sm.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L205)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `String.valueOf(m.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L266)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `String.valueOf(m.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L350)
- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `model.getAnchorId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L64)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `String.valueOf(m.getUniqueId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1048)

## `parentVirtualIdentifier`

- Declaração `iped.properties.ExtraProperties.PARENT_VIRTUAL_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L131)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L532)
- `iped.geo.parsers.GeofileParser::folderParser` · `kmeta.set` · `Integer.toString(parentId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L142)
- `iped.geo.parsers.GeofileParser::featureParser` · `kmeta.set` · `Integer.toString(parentId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-geo/src/main/java/iped/geo/parsers/GeofileParser.java#L193)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L150)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L190)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.add` · `String.valueOf(virtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L184)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L137)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L177)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L221)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L141)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L193)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L238)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L125)
- `iped.parsers.compress.PackageParser::createParent` · `entrydata.set` · `parent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L376)
- `iped.parsers.compress.PackageParser::parseEntry` · `entrydata.set` · `parent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/PackageParser.java#L422)
- `iped.parsers.compress.RARParser::parseSubitem` · `entrydata.set` · `parent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/RARParser.java#L156)
- `iped.parsers.compress.SevenZipParser::parseSubitem` · `entrydata.set` · `parentPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L367)
- `iped.parsers.compress.SevenZipParser::parseMissingSubFolder` · `entrydata.set` · `parentPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/compress/SevenZipParser.java#L392)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `Integer.toString(chatVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L357)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `String.valueOf(0)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L442)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.add` · `String.valueOf(1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L466)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `String.valueOf(2)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L487)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `String.valueOf(3)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L511)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.add` · `String.valueOf(4)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L535)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.add` · `String.valueOf(5)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L552)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `providerMetadata.set` · `Integer.toString(-1)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L137)
- `iped.parsers.evtx.EvtxParser$EvtxRecordGroupExtractor::run` · `recordMetadata.set` · `providerVid` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/evtx/EvtxParser.java#L158)
- `iped.parsers.mail.LibpffPSTParser::processFolder` · `metadata.set` · `String.valueOf(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L260)
- `iped.parsers.mail.LibpffPSTParser::handleMessage` · `metadata.set` · `String.valueOf(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L290)
- `iped.parsers.mail.LibpffPSTParser::handleAttachment` · `metadata.set` · `String.valueOf(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L588)
- `iped.parsers.mail.OutlookPSTParser::processFolder` · `entrydata.set` · `String.valueOf(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L298)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `String.valueOf(parent)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L362)
- `iped.parsers.mail.OutlookPSTParser::processEmail` · `metadata.set` · `parent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L468)
- `iped.parsers.mail.OutlookPSTParser::processAttachs` · `metadata.set` · `parent` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L698)
- `iped.parsers.mail.win10.Win10MailParser::processFolder` · `folderMetadata.set` · `FOLDER_VIRTUAL_ID_PREFIX + parentId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L407)
- `iped.parsers.mail.win10.Win10MailParser::processAppointment` · `appointMetadata.set` · `FOLDER_VIRTUAL_ID_PREFIX + parentId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L426)
- `iped.parsers.mail.win10.Win10MailParser::processContact` · `contactMetadata.set` · `FOLDER_VIRTUAL_ID_PREFIX + parentId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L480)
- `iped.parsers.mail.win10.Win10MailParser::processEmail` · `emailMetadata.set` · `FOLDER_VIRTUAL_ID_PREFIX + parentId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L635)
- `iped.parsers.mail.win10.Win10MailParser::processAttachment` · `attachMetadata.set` · `parentId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/win10/Win10MailParser.java#L782)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `conv.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L204)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.set` · `t.getConversation().getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L244)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `Long.toString(parentId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L265)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `Integer.toString(parentVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L349)
- `iped.parsers.ufed.UfedChatParser::extractMessages` · `messageMeta.set` · `chatVirtualId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L218)
- `iped.parsers.ufed.UfedChatParser::extractActivityLog` · `activityMeta.set` · `chatVirtualId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L239)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `Integer.toString(parentSeq)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L257)
- `iped.parsers.util.MetadataUtil::getIgnoreKeys` · `ignoredMetadata.add` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L356)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `Integer.toString(parentVirtualId)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1047)

## `parent_doc_id`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getParent_doc_id()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L164)

## `parent_volume`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getParentVolume()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L161)

## `parserException`

- `iped.engine.task.EmbeddedDiskProcessTask::process` · `item.getMetadata().set` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/EmbeddedDiskProcessTask.java#L222)
- `iped.parsers.standard.StandardParser::parse` · `metadata.set` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/standard/StandardParser.java#L306)

## `path`

- Declaração `iped.properties.BasicProps.PATH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L20)

## `payload_OriginalTimezone`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getPayload_Timezone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L181)

## `pdf:`

- Declaração `iped.properties.ExtraProperties.PDF_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L109)

## `phoneNumber`

- Declaração `iped.properties.ExtraProperties.USER_PHONE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L139)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `me.getPhone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L310)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L412)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getAssignedPhone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L134)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getPhoneHome()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L303)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getPhoneOffice()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L305)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getPhoneMobile()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L307)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `c.getPhone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L151)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `c.getPhone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L360)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `user.getPhone()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L467)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `t.getText()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L135)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `getInternationalPhone(account.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L842)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `getInternationalPhone(c.getId())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1315)

## `photoDNA`

- `iped.engine.task.PhotoDNATask::processImage` · `evidence.setExtraAttribute` · `hashStr` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNATask.java#L122)

## `photoDNAFrames`

- `iped.engine.task.PhotoDNATask::processVideo` · `evidence.setExtraAttribute` · `hashes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNATask.java#L160)

## `photoDnaDb:distance`

- `iped.engine.task.PhotoDNALookup::process` · `evidence.setExtraAttribute` · `hit.sqDist` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNALookup.java#L192)

## `photoDnaDb:hit`

- `iped.engine.task.PhotoDNALookup::process` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNALookup.java#L191)

## `photoDnaDb:md5`

- `iped.engine.task.PhotoDNALookup::process` · `evidence.setExtraAttribute` · `md5` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNALookup.java#L197)

## `photoDnaDb:nearestHash`

- `iped.engine.task.PhotoDNALookup::process` · `evidence.setExtraAttribute` · `hit.nearest.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNALookup.java#L193)

## `photodna_exception`

- `iped.engine.task.PhotoDNATask::processImage` · `evidence.setExtraAttribute` · `e.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNATask.java#L126)
- `iped.engine.task.PhotoDNATask::processVideo` · `evidence.setExtraAttribute` · `e.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/PhotoDNATask.java#L182)

## `photos_storage_policy`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getPhotos_storage_policy()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L161)

## `platform`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getPlatform()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L185)

## `plist:dates`

- `iped.parsers.plist.AbstractPListParser::processDate` · `state.metadata.add` · `DateUtil.dateToString(date)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L306)

## `plist:possibleDates`

- `iped.parsers.plist.AbstractPListParser::processPossibleDate` · `state.metadata.add` · `DateUtil.dateToString(possibleDate)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/AbstractPListParser.java#L328)

## `previewInDataSource`

- `iped.engine.task.MinIOTask::process` · `item.getMetadata().add` · `"idInDataSource" + ElasticSearchIndexTask.KEY_VAL_SEPARATOR + fullPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/MinIOTask.java#L475)
- `iped.engine.task.MinIOTask::process` · `item.getMetadata().add` · `"type" + ElasticSearchIndexTask.KEY_VAL_SEPARATOR + mime` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/MinIOTask.java#L477)

## `priority`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getPriority()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L191)

## `programID`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getProgramID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L497)

## `provider`

- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `entry.getProvider()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L520)

## `publisher`

- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `entry.getPublisher()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L474)

## `receivedBytes`

- Declaração `iped.properties.ExtraProperties.DOWNLOAD_RECEIVED_BYTES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L34)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `d.getReceivedBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L149)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `d.getReceivedBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L220)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.set` · `d.getReceivedBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L191)

## `referUrl`

- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `historyEntry.getReferUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L449)

## `removed`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getRemoved()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L149)

## `rotation`

- `iped.engine.task.video.VideoThumbTask::saveMetadata` · `metadata.set` · `Integer.toString(rot)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L533)

## `sendingStatus`

- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `String.valueOf(sm.getSendingStatus())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L212)

## `seq`

- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.set` · `entry.getSeq()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L556)

## `set`

- Declaração `iped.properties.ExtraProperties.SET_PROPERTY` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L195)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L168)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `set` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L165)

## `sharedHashes`

- Declaração `iped.properties.ExtraProperties.SHARED_HASHES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L93)
- `iped.parsers.ares.AresParser::parse` · `metadata.add` · `hash` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ares/AresParser.java#L208)
- `iped.parsers.bittorrent.BitTorrentResumeDatEntryParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatEntryParser.java#L127)
- `iped.parsers.bittorrent.BitTorrentResumeDatParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/BitTorrentResumeDatParser.java#L137)
- `iped.parsers.bittorrent.TransmissionResumeParser::parse` · `metadata.add` · `v` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/bittorrent/TransmissionResumeParser.java#L134)
- `iped.parsers.emule.KnownMetParser::parse` · `metadata.add` · `hash` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/KnownMetParser.java#L200)
- `iped.parsers.emule.PartMetParser::parse` · `metadata.add` · `e.getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/emule/PartMetParser.java#L92)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.set` · `entry.getMd5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L172)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.set` · `md5` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L172)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.add` · `md5` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L704)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.add` · `sha1` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L707)
- `iped.parsers.shareaza.ShareazaDownloadParser::processSDFile` · `metadata.add` · `edonkey` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaDownloadParser.java#L710)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::storeSharedHashes` · `metadata.add` · `file.getMd5()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L195)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::storeSharedHashes` · `metadata.add` · `file.getSha1()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L198)
- `iped.parsers.shareaza.ShareazaLibraryDatParser::storeSharedHashes` · `metadata.add` · `file.getEd2k()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/shareaza/ShareazaLibraryDatParser.java#L201)
- `iped.parsers.skype.SkypeParser::parse` · `tMetadata.add` · `t.getItem().getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L271)
- `iped.parsers.skype.SkypeParser::storeSharedHashes` · `metadata.add` · `sm.getAnexoUri().getCacheFile().getHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L358)
- `iped.parsers.telegram.TelegramParser::storeLinkedHashes` · `metadata.add` · `m.getMediaHash()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L125)
- `iped.parsers.threema.ThreemaParser::storeLinkedHashes` · `metadata.add` · `"(" + query + ")"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L424)
- `iped.parsers.whatsapp.WhatsAppParser::storeLinkedHashes` · `metadata.add` · `query` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1146)

## `sharedItems`

- Declaração `iped.properties.ExtraProperties.SHARED_ITEMS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L95)

## `size`

- Declaração `iped.properties.BasicProps.LENGTH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L15)
- `iped.engine.task.ParsingTask::parseEmbedded` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L590)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L151)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L191)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L393)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L443)
- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L467)
- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L488)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L512)
- `iped.parsers.eventtranscript.EventTranscriptParser::getCensusEntryMetadata` · `metadataCensusEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L536)
- `iped.parsers.eventtranscript.EventTranscriptParser::getNetworkingMetadata` · `metadataEntry.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L553)
- `iped.parsers.misc.OFCParser::parse` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFCParser.java#L382)
- `iped.parsers.misc.OFXParser::parse` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/OFXParser.java#L1178)
- `iped.parsers.plist.NSKeyedArchiverParser::processKALocation` · `metadata.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/plist/NSKeyedArchiverParser.java#L321)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L213)
- `iped.parsers.telegram.TelegramParser::extractMessages` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L330)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L413)
- `iped.parsers.ufed.UfedChatParser::extractMessages` · `messageMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L219)
- `iped.parsers.ufed.UfedChatParser::extractActivityLog` · `activityMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L240)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `Integer.toString(attach.getUnreferencedContent().length)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L159)
- `iped.parsers.ufed.UfedEmailParser::extractAttachments` · `attachMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L164)
- `iped.parsers.ufed.UfedMessageParser::extractActivityLog` · `activityMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L215)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `Integer.toString(attach.getUnreferencedContent().length)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L238)
- `iped.parsers.ufed.UfedMessageParser::extractAttachments` · `attachMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L243)
- `iped.parsers.ufed.UfedMessageParser::extractSharedContacts` · `shareContactMeta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedMessageParser.java#L265)
- `iped.parsers.usnjrnl.UsnJrnlParser::createReport` · `metadataItem.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/usnjrnl/UsnJrnlParser.java#L182)
- `iped.parsers.util.BeanMetadataExtraction::extractEmbedded` · `entryMetadata.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/BeanMetadataExtraction.java#L127)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1134)

## `size_bytes`

- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getSize()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L154)

## `startTime`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getStartTime()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L194)

## `status`

- Declaração `iped.properties.ExtraProperties.STATUS_PROPERTY` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L194)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L166)
- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.set` · `"pedo"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L163)

## `subitem`

- Declaração `iped.properties.BasicProps.SUBITEM` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L29)

## `subitemDepth`

- `iped.engine.task.ParsingTask::parseEmbedded` · `subItem.setExtraAttribute` · `depth` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L571)

## `subitemId`

- Declaração `iped.properties.BasicProps.SUBITEMID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L30)

## `subject`

- `iped.parsers.util.MetadataUtil::normalizeMSGMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L583)

## `synced`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getSynced()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L184)

## `tag`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getTag()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L202)

## `textSize`

- `iped.engine.task.index.IndexTask$DocumentsIterable$<anonymous@176>::next` · `item.setExtraAttribute` · `fragReader.getTotalTextSize()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexTask.java#L210)

## `textSplitted`

- `iped.engine.task.index.IndexTask$DocumentsIterable$<anonymous@176>::next` · `item.setExtraAttribute` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/index/IndexTask.java#L208)

## `thumbException`

- `iped.engine.task.ImageThumbTask::createImageThumb` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ImageThumbTask.java#L323)

## `thumbTimeout`

- `iped.engine.task.DocThumbTask::process` · `item.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/DocThumbTask.java#L202)
- `iped.engine.task.DocThumbTask::process` · `item.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/DocThumbTask.java#L225)
- `iped.engine.task.ImageThumbTask::process` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ImageThumbTask.java#L273)
- `iped.engine.task.ImageThumbTask::createImageThumb` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ImageThumbTask.java#L342)
- `iped.engine.task.ImageThumbTask::createImageThumb` · `evidence.setExtraAttribute` · `"true"` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ImageThumbTask.java#L365)
- `iped.engine.task.video.VideoThumbTask::process` · `evidence.setExtraAttribute` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L432)

## `thumbnail`

- Declaração `iped.properties.BasicProps.THUMB` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L35)

## `thumbnailBase64`

- Declaração `iped.properties.ExtraProperties.THUMBNAIL_BASE64` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L161)
- `iped.engine.task.ParsingTask::handleMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/ParsingTask.java#L450)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `Base64.getEncoder().encodeToString(meavatar)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L320)
- `iped.parsers.misc.PDFTextParser::parse` · `metadata.set` · `Base64.getEncoder().encodeToString(thumb)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/misc/PDFTextParser.java#L234)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `Base64.getEncoder().encodeToString(c.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L140)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `Base64.getEncoder().encodeToString(account.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L315)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `Base64.getEncoder().encodeToString(c.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L157)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `Base64.getEncoder().encodeToString(c.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L366)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `Base64.getEncoder().encodeToString(user.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L476)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `Base64.getEncoder().encodeToString(m.getMediaItem().getThumb())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L388)
- `iped.parsers.util.MetadataUtil::normalizeMetadata` · `metadata.set` · `""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L415)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.set` · `Base64.getEncoder().encodeToString(p.getData())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L159)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `Base64.getEncoder().encodeToString(account.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L849)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `Base64.getEncoder().encodeToString(c.getAvatar())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1327)

## `tiff:NumPages`

- `iped.parsers.image.TiffPageParser::parse` · `metadata.set` · `String.valueOf(numPages)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/image/TiffPageParser.java#L56)

## `tileStatus`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getTileStatus()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L186)

## `timeEvent`

- Declaração `iped.properties.BasicProps.TIME_EVENT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L40)

## `timeEventGroups`

- Declaração `iped.properties.ExtraProperties.TIME_EVENT_GROUPS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L175)

## `timeEventOrds`

- Declaração `iped.properties.ExtraProperties.TIME_EVENT_ORDS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L173)

## `timeStamp`

- Declaração `iped.properties.BasicProps.TIMESTAMP` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L39)

## `timeout`

- Declaração `iped.properties.BasicProps.TIMEOUT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L32)

## `totalBytes`

- Declaração `iped.properties.ExtraProperties.DOWNLOAD_TOTAL_BYTES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L32)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `d.getTotalBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L147)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `d.getTotalBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L218)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.set` · `d.getTotalBytes().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L189)

## `trackId`

- Declaração `iped.properties.BasicProps.TRACK_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L42)

## `treeNode`

- Declaração `iped.properties.BasicProps.TREENODE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L34)
- `iped.parsers.ufed.UfedChatParser::parse` · `((IItem)item).setExtraAttribute` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedChatParser.java#L126)

## `type`

- Declaração `iped.properties.BasicProps.TYPE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/BasicProps.java#L14)

## `ufed:`

- Declaração `iped.properties.ExtraProperties.UFED_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L115)

## `ufed:Associated Location Latitude`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L478)

## `ufed:Associated Location Longitude`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L479)

## `ufed:Body`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L958)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L276)

## `ufed:Label`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `label` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L132)

## `ufed:Latitude`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L476)

## `ufed:Longitude`

- `iped.parsers.util.MetadataUtil::normalizeGPSMeta` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/util/MetadataUtil.java#L477)

## `ufed:Native Scene Classification`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L914)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `sceneClass` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L918)

## `ufed:Party:isPhoneOwner`

- `iped.parsers.ufed.handler.ChatActivityHandler::fillMetadata` · `metadata.add` · `Boolean.toString(model.getParticipant().isPhoneOwner())` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/ChatActivityHandler.java#L32)

## `ufed:Photo:id`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `photo.getPhotoNodeId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L44)

## `ufed:Photo:name`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `photo.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L45)

## `ufed:Photo:url`

- `iped.parsers.ufed.handler.AccountableHandler::fillMetadata` · `metadata.add` · `photo.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/AccountableHandler.java#L46)

## `ufed:QuotedReferenceId`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `refId` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1117)

## `ufed:Reaction`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `reaction` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1089)

## `ufed:Reply:quotedMessageLabel`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `label` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L183)

## `ufed:Reply:referenceId`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.add` · `replied.getInstantMessage().getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L157)

## `ufed:Snippet`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L961)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L279)

## `ufed:Subject`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L954)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L272)

## `ufed:TimeStamp`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L950)
- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L268)

## `ufed:contactphoto_extracted_path`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().set` · `exportPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L906)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `avatarPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1037)

## `ufed:coordinate_id`

- Declaração `iped.properties.ExtraProperties.UFED_COORDINATE_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L121)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().set` · `item.getMetadata().get(ExtraProperties.UFED_ID)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1017)

## `ufed:extractionName`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::fillCommonMeta` · `item.getMetadata().add` · `extractionName` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L728)

## `ufed:file_id`

- Declaração `iped.properties.ExtraProperties.UFED_FILE_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L119)

## `ufed:fromOwner`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `Boolean.TRUE.toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1001)

## `ufed:id`

- Declaração `iped.properties.ExtraProperties.UFED_ID` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L117)

## `ufed:isBodyFromSnippet`

- `iped.parsers.ufed.handler.BaseModelHandler::postProcessMetadata` · `metadata.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L281)

## `ufed:isSystemMessage`

- `iped.parsers.ufed.handler.InstantMessageHandler::fillMetadata` · `metadata.set` · `Boolean.toString(true)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/InstantMessageHandler.java#L190)

## `ufed:jumpTargets`

- Declaração `iped.properties.ExtraProperties.UFED_JUMP_TARGETS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L123)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `chars.toString().trim()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L876)
- `iped.parsers.ufed.UfedEmailParser::parse` · `xhtmlMetadata.remove` · `—` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/UfedEmailParser.java#L123)
- `iped.parsers.ufed.handler.BaseModelHandler::fillCommonMetadata` · `metadata.add` · `jt.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/handler/BaseModelHandler.java#L224)

## `ufed:local_path`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `normalizedPath` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L812)

## `ufed:mediaClasses`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::setMediaResult` · `item.setExtraAttribute` · `classes` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L1378)

## `ufed:phoneOwner`

- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `parentItem.getMetadata().add` · `value` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L998)

## `ufed:sourceModels`

- Declaração `iped.properties.ExtraProperties.UFED_SOURCE_MODELS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L125)
- `iped.engine.datasource.UfedXmlReader$XMLContentHandler::endElement` · `item.getMetadata().add` · `chars.toString().trim()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/datasource/UfedXmlReader.java#L879)

## `uploadQueue`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getUploadQueue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L188)

## `url`

- Declaração `iped.properties.ExtraProperties.URL` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L135)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataDownload.add` · `d.getUrlFromDownload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L142)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.add` · `h.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L189)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.add` · `ev.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L183)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataBookmark.add` · `b.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L136)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.add` · `h.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L176)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataDownload.add` · `d.getUrlFromDownload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L213)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.add` · `v.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L140)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataDownload.add` · `d.getUrlFromDownload()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L184)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataBookmark.add` · `b.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L237)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.add` · `h.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L124)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.add` · `historyEntry.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L448)
- `iped.parsers.threema.ThreemaParser::extractMessages` · `meta.set` · `m.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/threema/ThreemaParser.java#L376)
- `iped.parsers.whatsapp.WhatsAppParser::extractMessages` · `meta.set` · `m.getUrl()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1084)

## `userAccount`

- Declaração `iped.properties.ExtraProperties.USER_ACCOUNT` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L143)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `me.getId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L311)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L402)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getSkypeName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L130)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `account.getSkypeName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L297)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `c.getId() + ""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L152)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `c.getId() + ""` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L361)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `user.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L468)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `account.getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L843)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `c.getFullId()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1316)

## `userActiveDuration`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getUserActiveDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L494)

## `userAddress`

- Declaração `iped.properties.ExtraProperties.USER_ADDRESS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L151)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L426)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getCity()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L136)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getCity()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L309)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getProvince()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L311)
- `iped.parsers.skype.SkypeParser::parse` · `meta.add` · `account.getCountry()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L313)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `getAddressString(a)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L143)

## `userBirthday`

- Declaração `iped.properties.ExtraProperties.USER_BIRTH` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L159)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.set` · `df.parse(val)` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L437)
- `iped.parsers.mail.OutlookPSTParser::processPSTObject` · `metadata.set` · `contact.getBirthday()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/OutlookPSTParser.java#L350)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getBirthday()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L135)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `account.getBirthday()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L300)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.set` · `vcard.getBirthday().getDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L129)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.set` · `vcard.getAnniversary().getDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L131)

## `userID`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getUserID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L498)

## `userName`

- Declaração `iped.properties.ExtraProperties.USER_NAME` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L141)
- `iped.parsers.discord.DiscordParser::extractAccount` · `memeta.set` · `me.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L309)
- `iped.parsers.discord.DiscordParser::extractMessages` · `meta.set` · `d.getAuthor().getFullUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/discord/DiscordParser.java#L355)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L431)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L129)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `name` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L296)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `c.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L150)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `c.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L359)
- `iped.parsers.telegram.TelegramParser::createAccountHTML` · `meta.set` · `user.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L466)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `name.trim()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L126)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `account.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L841)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `c.getName()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1314)

## `userNotes`

- Declaração `iped.properties.ExtraProperties.USER_NOTES` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L155)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L448)
- `iped.parsers.skype.SkypeParser::parse` · `cMetadata.set` · `c.getAbout()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L137)
- `iped.parsers.skype.SkypeParser::parse` · `meta.set` · `account.getAbout()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/skype/SkypeParser.java#L301)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBAndroid` · `cMetadata.set` · `c.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L154)
- `iped.parsers.telegram.TelegramParser::parseTelegramDBIOS` · `cMetadata.set` · `c.getUsername()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/telegram/TelegramParser.java#L363)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `n.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L151)
- `iped.parsers.whatsapp.WhatsAppParser::parseEmbeddedWhatsAppAccount` · `meta.set` · `account.getStatus()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L845)
- `iped.parsers.whatsapp.WhatsAppParser::parseWhatsAppContacts` · `cMetadata.set` · `c.getStatus()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/whatsapp/WhatsAppParser.java#L1319)

## `userOrDisplayActiveDuration`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getUserOrDisplayActiveDuration()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L495)

## `userOrganization`

- Declaração `iped.properties.ExtraProperties.USER_ORGANIZATION` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L153)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L420)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `o.getValues().toString()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L147)

## `userSID`

- `iped.parsers.eventtranscript.EventTranscriptParser::getAppInteractEntryMetadata` · `metadataEntry.add` · `entry.getUserSID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L499)
- `iped.parsers.eventtranscript.EventTranscriptParser::getDevicesMetadata` · `metadataEntry.add` · `entry.getUserSID()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L523)

## `userUrls`

- Declaração `iped.properties.ExtraProperties.USER_URLS` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L157)
- `iped.parsers.mail.LibpffPSTParser::fillMetadata` · `metadata.add` · `val` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/mail/LibpffPSTParser.java#L444)
- `iped.parsers.vcard.VCardParser::extractMetadata` · `metadata.add` · `n.getValue()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/vcard/VCardParser.java#L154)

## `version`

- `iped.parsers.eventtranscript.EventTranscriptParser::getInventoryEntryMetadata` · `metadataEntry.set` · `entry.getVersion()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L473)
- `iped.parsers.gdrive.GDriveCloudGraphParser::getEntryMetadata` · `metadataCloudGraphItem.add` · `entry.getVersion()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveCloudGraphParser.java#L158)

## `video:`

- Declaração `iped.properties.ExtraProperties.VIDEO_META_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L107)

## `videoThumbnail`

- `iped.engine.task.video.VideoThumbTask::generateSubitems` · `newItem.setExtraAttribute` · `true` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-engine/src/main/java/iped/engine/task/video/VideoThumbTask.java#L591)

## `visitDate`

- Declaração `iped.properties.ExtraProperties.VISIT_DATE` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/ExtraProperties.java#L28)
- `iped.parsers.browsers.chrome.ChromeSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/chrome/ChromeSqliteParser.java#L188)
- `iped.parsers.browsers.edge.EdgeWebCacheParser::parse` · `metadataHistory.set` · `ev.getAccessedDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/edge/EdgeWebCacheParser.java#L182)
- `iped.parsers.browsers.firefox.FirefoxSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/firefox/FirefoxSqliteParser.java#L175)
- `iped.parsers.browsers.safari.SafariPlistParser::parse` · `metadataHistory.set` · `v.getLastVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariPlistParser.java#L139)
- `iped.parsers.browsers.safari.SafariSqliteParser::parse` · `metadataHistory.set` · `h.getVisitDate()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/browsers/safari/SafariSqliteParser.java#L123)
- `iped.parsers.eventtranscript.EventTranscriptParser::getHistoryEntryMetadata` · `metadataHistoryEntry.set` · `historyEntry.getTimestamp()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/eventtranscript/EventTranscriptParser.java#L447)

## `volume`

- `iped.parsers.gdrive.GDriveSnapshotParser::getEntryMetadata` · `metadataSnapshotItem.add` · `entry.getVolume()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/gdrive/GDriveSnapshotParser.java#L159)

## `wasRemoved`

- `iped.parsers.winx.WinXTimelineParser::getEntryMetadata` · `metadataTimelineItem.add` · `entry.getWasRemoved()` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/winx/WinXTimelineParser.java#L187)

## `x-ufed-`

- Declaração `iped.properties.MediaTypes.UFED_MIME_PREFIX` [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-api/src/main/java/iped/properties/MediaTypes.java#L39)

