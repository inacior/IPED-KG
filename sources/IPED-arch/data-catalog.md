# Índice do catálogo de dados do IPED

A primeira versão deste arquivo enumerava conceitos sem verificar toda a projeção dos parsers. Ela foi substituída pelo [catálogo técnico rastreável](catalogo/README.md), com capítulos por domínio e inventário de todas as fontes Java do snapshot.

O catálogo separa **modelo Java/entrada**, **metadados/subitens**, **apresentação** e **relações derivadas**. Um campo que existe numa classe não é necessariamente indexado; um conceito pode vir de mapa UFED ou biblioteca externa sem classe Java própria.

## Entidades, atributos e relações por domínio

| Domínio | Análise do comportamento | Campos e código por item |
|---|---|---|
| Item, fonte, proveniência, ID e hash | [Núcleo](catalogo/nucleo-proveniencia-grafo.md) | [API](catalogo/gerado/iped-api.md), [engine](catalogo/gerado/iped-engine.md) |
| UFED, modelos genéricos e referências | [Comunicações](catalogo/comunicacoes.md) | [UFED](catalogo/gerado/parsers-ufed.md) |
| WhatsApp, mensagens, enquetes, citações e reações | [Comunicações](catalogo/comunicacoes.md) | [WhatsApp](catalogo/gerado/parsers-whatsapp.md) |
| Telegram, grupos, mídia e enquetes | [Comunicações](catalogo/comunicacoes.md) | [Telegram](catalogo/gerado/parsers-telegram.md) |
| Threema, Skype e Discord | [Comunicações](catalogo/comunicacoes.md) | [Threema](catalogo/gerado/parsers-threema.md), [Skype](catalogo/gerado/parsers-skype.md), [Discord](catalogo/gerado/parsers-discord.md) |
| E-mail, mailbox, pastas, destinatários e calendário | [Comunicações](catalogo/comunicacoes.md) | [Mail](catalogo/gerado/parsers-mail.md) |
| Contatos vCard | [Comunicações](catalogo/comunicacoes.md) | [vCard](catalogo/gerado/parsers-vcard.md) |
| Navegação, buscas, downloads, cache e sessões | [Artefatos](catalogo/artefatos.md) | [Browsers](catalogo/gerado/parsers-browsers.md) |
| EVTX, EventTranscript e Timeline | [Artefatos](catalogo/artefatos.md) | [EVTX](catalogo/gerado/parsers-evtx.md), [EventTranscript](catalogo/gerado/parsers-eventtranscript.md), [Timeline](catalogo/gerado/parsers-winx.md) |
| Registry, LNK, JumpList e USN | [Artefatos](catalogo/artefatos.md) | [Registry](catalogo/gerado/parsers-registry.md), [LNK](catalogo/gerado/parsers-lnk.md), [USN](catalogo/gerado/parsers-usnjrnl.md), [JumpList/engine](catalogo/gerado/iped-engine.md) |
| Nuvem e sincronização | [Artefatos](catalogo/artefatos.md) | [GDrive](catalogo/gerado/parsers-gdrive.md) |
| Bancos, tabelas, recuperação e blobs | [Artefatos](catalogo/artefatos.md) | [SQLite](catalogo/gerado/parsers-sqlite.md), [JDBC](catalogo/gerado/parsers-jdbc.md), [Database](catalogo/gerado/parsers-database.md), [DBF](catalogo/gerado/parsers-java-dbf.md) |
| Compartilhamento P2P | [Artefatos](catalogo/artefatos.md) | [BitTorrent](catalogo/gerado/parsers-bittorrent.md), [eMule](catalogo/gerado/parsers-emule.md), [Ares](catalogo/gerado/parsers-ares.md), [Shareaza](catalogo/gerado/parsers-shareaza.md) |
| Containers, APK, documentos e plist | [Artefatos](catalogo/artefatos.md) | [Compressão](catalogo/gerado/parsers-compress.md), [APK](catalogo/gerado/parsers-apk.md), [Misc](catalogo/gerado/parsers-misc.md), [Plist](catalogo/gerado/parsers-plist.md) |
| Certificados, keystores e blobs de segurança | [Artefatos](catalogo/artefatos.md) | [Security](catalogo/gerado/parsers-security.md) |
| Imagem, vídeo, áudio, OCR e localização | [Artefatos](catalogo/artefatos.md) e [tarefas](catalogo/nucleo-proveniencia-grafo.md) | [Image](catalogo/gerado/parsers-image.md), [Video](catalogo/gerado/parsers-video.md), [OCR](catalogo/gerado/parsers-ocr.md), [Geo](catalogo/gerado/iped-geo.md), [Engine](catalogo/gerado/iped-engine.md) |
| Financeiro e cripto | [Núcleo: dados financeiros/detectores](catalogo/nucleo-proveniencia-grafo.md) | [OFX/OFC](catalogo/gerado/parsers-misc.md), [regex/scripts](catalogo/gerado/extensoes.md), [validadores](catalogo/gerado/iped-engine.md) |
| Tor e VLC | [Artefatos](catalogo/artefatos.md) | [Tor](catalogo/gerado/parsers-tor.md), [VLC](catalogo/gerado/parsers-vlc.md) |

## Reutilização na construção do grafo

- [Dicionário de propriedades](catalogo/gerado/propriedades.md): declaração e pontos candidatos de escrita por chave.
- [Parsers e configurações](catalogo/gerado/registros.md): suporte declarado, overrides MIME, perfis e parâmetros.
- [Relações estruturais CSV](catalogo/dados/relacoes-estruturais.csv): herança e referências de campos Java, sem inferência de predicados ontológicos.
- [Campos CSV](catalogo/dados/campos.csv): proprietário, tipo, forma, inicializador, escopo, arquivo, linha e permalink.
- [Projeções CSV](catalogo/dados/metadados.csv): operações e argumentos originais, chaves/valores resolvíveis e fonte.
- [Contrato de modelagem](catalogo/contrato-modelagem.md): regras para preservar proveniência, identidade, valores ausentes e diferenças por aplicativo.

## Correções materiais da versão inicial

A indicação de modelo financeiro estruturado não significava que OFX criava um item por transação: o parser gera XLS, e a rotina detalhada de investimentos não é chamada. `MONEY_TRANSFER` do GraphTask usa SWIFT e não comprova uma transferência. Detecção de endereço cripto não identifica uma carteira com saldo/titular.

A hierarquia de itens não equivale à rede semântica: um arquivo anexado pode estar em outra fonte; IDs virtuais são locais; um chat pode ter vários fragmentos de apresentação. As cardinalidades Java não foram convertidas em restrições OWL.

O detalhamento e as fontes de cada correção estão nos capítulos vinculados acima. A cobertura estática, os pontos dinâmicos e as dependências externas estão delimitados no [guia principal](catalogo/README.md).
