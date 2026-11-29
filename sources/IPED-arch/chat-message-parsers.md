# Chats, mensagens e modelos por aplicativo

A análise detalhada e rastreável está em [comunicações](catalogo/comunicacoes.md). Este índice preserva a navegação das notas anteriores e aponta os inventários completos.

## Famílias nativas e UFED

| Família | Modelo/fluxo relevante | Inventário |
|---|---|---|
| WhatsApp | Bancos Android/iOS, extratores, Chat/Message, contas/contatos, mídia, produtos/templates, reações e enquetes | [Todos os tipos/campos](catalogo/gerado/parsers-whatsapp.md) |
| Telegram | Bancos Android/iOS, decoder externo, Postbox, chats/grupos, contato, Message/MessageMultiMedia e PoolData | [Todos os tipos/campos](catalogo/gerado/parsers-telegram.md) |
| Threema | Implementação nativa iOS presente no snapshot, conta/contato/chat/mensagem e mídia | [Todos os tipos/campos](catalogo/gerado/parsers-threema.md) |
| Skype | Bases tradicionais e novas, conta, contato, conversa, mensagem, transferência e armazenamento | [Todos os tipos/campos](catalogo/gerado/parsers-skype.md) |
| Discord | Cache/JSON, mensagem, autor, anexo, sticker, embed, referência, reação, menção, chamada e atividade | [Todos os tipos/campos](catalogo/gerado/parsers-discord.md) |
| UFED | Reader XML, modelo em container, factory/wrappers, handlers, parsers e modelos genéricos | [Todos os tipos/campos](catalogo/gerado/parsers-ufed.md) |
| Participantes | Builders por origem e normalização | [chat](catalogo/gerado/parsers-chat.md) |

Categorias/prévias UFED de Signal, Instagram, Facebook, TikTok, Viber e outros apps não demonstram que exista parser nativo para o banco de cada aplicativo. A origem e o tipo de extração permanecem no perfil.

## Rastreio de uma mensagem

1. Reader/parser reconhece a fonte e constrói modelos do aplicativo.
2. Extratores preenchem campos, enums, listas e referências.
3. Helpers/handlers procuram contatos, mídia e outras mensagens quando possível.
4. O parser escreve Metadata e/ou emite itens/relatórios.
5. O motor interpreta controle/hierarquia e indexa uma projeção.
6. A interface e GraphTask podem derivar outras ligações.

Cada uma dessas etapas tem código e contratos próprios. Campos existentes no modelo podem aparecer só no HTML/JSON de apresentação; propriedades de comunicação não são garantidas para todos os tipos de mensagem.

## Relações a preservar

Conversa/mensagem, remetente/destinatário, conta/contato, membro/administrador, resposta/citação/encaminhamento, reação, enquete/opção, contato compartilhado, mídia/anexo, chamada e observações de entrega/leitura precisam de mapeamentos específicos por origem.

Pai virtual não equivale a conversa universal, `linkedItems` não equivale a FK, e dividir um relatório de chat não cria nova conversa semântica. Comparação por hash/nome/tamanho/caminho e recuperação de deletados devem conservar método e proveniência.

## Correções de contratos antigos

- MessageMultiMedia do Telegram referencia uma Message; não contém a lista de mensagens indicada no antigo pseudocódigo.
- Não existe a classe MessageOrder citada antes; há MessageProduct e tipos de mensagem relacionados.
- Carregar decoder Telegram não comprova decriptação do conteúdo.
- UFED não deve ser descrito genericamente como entrada XML/JSON dos parsers: o reader XML e os modelos em openContainer participam do fluxo.
- Threema nativo do snapshot não demonstra suporte Android.
- Exemplos de buscas e de interfaces inventadas foram removidos.

Campos, enums, fluxos e fontes dessas correções estão no [capítulo de comunicações](catalogo/comunicacoes.md). Configurações que condicionam a emissão estão no [registro de parsers](catalogo/gerado/registros.md).
