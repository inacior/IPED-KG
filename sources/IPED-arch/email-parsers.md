# E-mail, mailbox, calendário e contatos

A especificação detalhada está no [capítulo de comunicações](catalogo/comunicacoes.md), com fontes por modelo, campo e local de projeção. O [inventário mail](catalogo/gerado/parsers-mail.md) contém todos os tipos/campos declarados e pontos de escrita.

## Parsers e implementação

| Parser | Implementação do snapshot |
|---|---|
| OutlookPSTParser | AbstractParser; biblioteca Java com.pff, com caminho alternativo/fallback conforme configuração |
| LibpffPSTParser | AbstractParser; ferramenta externa pffexport e parsing dos resultados |
| OutlookDBXParser | AbstractParser; implementação opcional carregada dinamicamente |
| MboxParser | AbstractParser; contêiner de mensagens, com extração incorporada |
| RFC822Parser | AbstractParser; MIME/EML, cabeçalhos, corpo e anexos |
| MSGParser | OfficeParser, não AbstractParser direto |
| Win10MailParser | AbstractParser; ESE/ESENT via libesedb, não SQLite |
| IncrediMailParser | AbstractParser; extração de mensagens do formato |
| UfedEmailParser | AbstractParser; modelo UFED gerado a partir do reader/container |

Fontes: [declarações e campos](catalogo/gerado/parsers-mail.md), [UFED](catalogo/gerado/parsers-ufed.md) e [registros/parametrização](catalogo/gerado/registros.md).

## Estruturas que precisam ser catalogadas separadamente

Mailbox/store, pasta, mensagem, remetente, destinatário To/Cc/Bcc, endereço, cabeçalho MIME, corpo, parte incorporada, anexo, contato e compromisso de calendário têm funções distintas. Nem todo formato produz um POJO ou subitem para cada estrutura.

Win10 Mail possui AbstractEntry, MessageEntry, FolderEntry, ContactEntry, AttachmentEntry, RecipientEntry, AppointmentEntry e StoreEntry. Vários campos permanecem no modelo/HTML, sem metadado individual. PST também renderiza propriedades por reflexão de getters de objetos da biblioteca.

UFED Email é uma subclasse de BaseModel com campos dinâmicos e relações; o pseudocódigo Java inventado na nota anterior não descrevia a classe real e foi removido.

## Projeção e perdas semânticas

- Nome exibido e endereço eletrônico são valores diferentes.
- Destinatário não demonstra entrega nem leitura.
- Uma mensagem pode conter várias partes de corpo e anexos; escolher o texto para indexação não elimina as demais estruturas.
- Pasta/mailbox e item pai não equivalem a conversa/thread.
- IDs de mensagem, referências, cabeçalhos e IDs locais do item pertencem a namespaces diferentes.
- O significado de From/To/Cc/Bcc depende dos escritores reais, não só da existência de constantes.

Uma divergência concreta do snapshot: EmailHandler UFED escreve o metadado CC percorrendo BCC. O catálogo registra o comportamento e os campos corretos do modelo separadamente, sem alterar o IPED. Ver a [análise com linhas de origem](catalogo/comunicacoes.md).

## Relações para o esquema

EmailRecord representa o registro interpretado; EvidenceItem conserva sua proveniência. RecipientRole distingue To/Cc/Bcc. AttachmentReference liga mensagem e arquivo/parte, com estratégia de resolução quando aplicável. Appointment e ContactRecord preservam seus campos mesmo que a implementação só os renderize em HTML.

Esses são conceitos propostos para o projeto. O [contrato de modelagem](catalogo/contrato-modelagem.md) define como sustentá-los com mapeamentos rastreáveis.
