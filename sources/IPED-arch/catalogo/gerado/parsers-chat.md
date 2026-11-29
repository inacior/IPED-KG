# parsers-chat: tipos, campos e pontos de projeção

Gerado do commit `3bf1af4743ef6e8fda76894c6be5116219af3ae5`. Campos são declarações Java, inclusive estado auxiliar; **não são automaticamente propriedades da ontologia**. `array`, `map` e `collection` descrevem forma Java, sem mínimo/máximo OWL. As chamadas de metadados são candidatas sintáticas; confirmar receptor e caminho executado no código.

## iped.parsers.chat.EmailPartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/EmailPartyStringBuilder.java#L5) · herda `PartyStringBuilder` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.chat.GenericPartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/GenericPartyStringBuilder.java#L8) · herda `PartyStringBuilder` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `FIELDS_SEPARATOR` (static) | `String` | scalar-or-object | `" \| " ⇒ \|` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/GenericPartyStringBuilder.java#L10) |

## iped.parsers.chat.InstagramPartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/InstagramPartyStringBuilder.java#L5) · herda `PartyStringBuilder` · implementa `—`

Sem campos declarados neste tipo; verificar herança e métodos.

## iped.parsers.chat.PartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilder.java#L11) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `userId` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilder.java#L13) |
| `name` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilder.java#L14) |
| `phoneNumber` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilder.java#L15) |
| `username` | `String` | scalar-or-object | `—` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilder.java#L16) |

## iped.parsers.chat.PartyStringBuilderFactory

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L9) · herda `—` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `SOURCE_WHATSAPP` (static) | `String` | scalar-or-object | `"WhatsApp" ⇒ WhatsApp` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L11) |
| `SOURCE_TELEGRAM` (static) | `String` | scalar-or-object | `"Telegram" ⇒ Telegram` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L12) |
| `SOURCE_INSTAGRAM` (static) | `String` | scalar-or-object | `"Instagram" ⇒ Instagram` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L13) |
| `SOURCE_EMAIL` (static) | `String` | scalar-or-object | `"Email" ⇒ Email` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/PartyStringBuilderFactory.java#L14) |

## iped.parsers.chat.TelegramPartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/TelegramPartyStringBuilder.java#L8) · herda `PartyStringBuilder` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `FIELDS_SEPARATOR` (static) | `String` | scalar-or-object | `" \| " ⇒ \|` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/TelegramPartyStringBuilder.java#L10) |
| `PHONE_PREFIX` (static) | `String` | scalar-or-object | `"+" ⇒ +` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/TelegramPartyStringBuilder.java#L11) |

## iped.parsers.chat.WhatsAppPartyStringBuilder

`CLASS` · [declaração](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/WhatsAppPartyStringBuilder.java#L5) · herda `PartyStringBuilder` · implementa `—`

| Campo/constante | Tipo Java | Forma | Inicializador / valor resolvido | Código |
|---|---|---|---|---|
| `PHONE_PREFIX` (static) | `String` | scalar-or-object | `"+" ⇒ +` | [fonte](https://github.com/sepinf-inc/IPED/blob/3bf1af4743ef6e8fda76894c6be5116219af3ae5/iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/chat/WhatsAppPartyStringBuilder.java#L7) |

