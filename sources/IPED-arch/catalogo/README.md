# Catálogo técnico do IPED para construção do grafo

Este é o ponto de entrada do catálogo revisado. A base é o código oficial do IPED no commit [`3bf1af4743ef6e8fda76894c6be5116219af3ae5`](https://github.com/sepinf-inc/IPED/tree/3bf1af4743ef6e8fda76894c6be5116219af3ae5), versão `4.4.0-SNAPSHOT`, disponível no [clone local](../IPED/). Todos os links de código remoto fixam esse commit e a linha: atualizações da branch não mudam a referência da análise.

O catálogo descreve o software e seus contratos de dados. Nenhuma evidência de caso foi processada ou adicionada ao grafo. Classes conceituais sugeridas são marcadas como propostas; uma classe Java, uma categoria da interface e um tipo MIME não são automaticamente classes ontológicas equivalentes.

## Leitura por necessidade

| Necessidade | Documento |
|---|---|
| Entender item, fonte, ID, hashes, metadados, parsing, índice e relações do grafo interno | [Núcleo, proveniência e GraphTask](nucleo-proveniencia-grafo.md) |
| Definir mensagem, conversa, participante, conta, contato, chamada, anexo e e-mail | [Comunicações e modelos por aplicativo](comunicacoes.md) |
| Definir navegação, eventos Windows, bancos, P2P, nuvem, arquivos, mídia e geodados | [Demais artefatos e suas projeções](artefatos.md) |
| Traduzir os achados para o projeto do grafo e revisar a ontologia preliminar | [Contrato de modelagem](contrato-modelagem.md) |
| Procurar qualquer classe, interface, enum ou campo Java declarado | [Índice integral por família/módulo](gerado/README.md) |
| Ver registro, perfil, parâmetros e expressões de tipos aceitos dos parsers | [Registro de parsers e tarefas](gerado/registros.md) |
| Procurar chaves e seus pontos de escrita | [Dicionário de propriedades](gerado/propriedades.md) |
| Procurar MIME e associações, sem confundir entrada e saída | [Inventário MIME](gerado/tipos-mime.md) |
| Procurar scripts, detectores e categorias | [Extensões](gerado/extensoes.md) |

## Cobertura auditável do snapshot

O inventário foi produzido com a API de árvores sintáticas do compilador Java (`JavacTask.parse`), sem resolver dependências ou executar o IPED. O [manifesto](dados/manifesto.json) registra contagens e SHA-256 dos 6.198 arquivos rastreados do clone.

- 1.336 fontes Java analisadas: 1.217 de produção e 119 de teste, sem erro de sintaxe.
- 1.550 tipos nomeados de produção; 2.077 declarações incluindo classes anônimas.
- 9.172 campos/constantes declarados de produção, incluindo 302 constantes de enum.
- 83 tipos locais com `getSupportedTypes` próprio ou registro XML de parser. Incluem bases/adaptadores; não significam 83 formatos ou aplicativos.
- 1.718 pontos candidatos de projeção/ligação e 97 acessos a campos dinâmicos.
- 1.512 referências estruturais internas entre tipos, por herança/interface/campo.
- 602 ocorrências ativas nos registros XML e serviços examinados, mantendo perfis distintos.
- 1.068 ocorrências MIME em construtores e configurações, com repetições preservadas.
- 245 arquivos em árvores de teste, incluindo as 119 fontes Java e fixtures/recursos.
- 20 scripts distribuídos e 188 categorias da configuração padrão.

As contagens têm denominadores distintos. Campos de infraestrutura/UI também estão no inventário para que a seleção dos conceitos de domínio seja explícita. Cada família dos parsers e cada módulo de produção tem seu próprio apêndice; todos os campos declarados aparecem ali com tipo, forma, inicializador e link. Métodos completos permanecem no JSON.

## Quatro representações que precisam ser distinguidas

1. **Modelo de entrada/intermediário:** campo Java, getter UFED, DTO JSON, coluna SQL ou objeto de biblioteca.
2. **Projeção em item:** chave escrita em `Metadata`, atributo básico, extra ou subitem emitido.
3. **Apresentação:** HTML, texto, JSON em preview, planilha ou thumbnail. Informação presente aqui pode não existir como metadado separado.
4. **Relação derivada:** busca por hash/caminho/ID, agrupamento, proximidade ou fusão heurística do GraphTask.

Os capítulos manuais percorrem essas representações e registram a configuração que condiciona a emissão. O inventário sintático fornece cobertura por símbolo e os pontos de origem; não substitui a interpretação do fluxo.

## Navegação por família de dados

| Família | Inventário de tipos/campos |
|---|---|
| Núcleo comum e propriedades | [iped-api](gerado/iped-api.md) |
| Engine, leitores, tarefas, índice e grafo | [iped-engine](gerado/iped-engine.md) |
| UFED especializado e genérico | [ufed](gerado/parsers-ufed.md) |
| Construção de participantes | [chat](gerado/parsers-chat.md) |
| WhatsApp | [whatsapp](gerado/parsers-whatsapp.md) |
| Telegram | [telegram](gerado/parsers-telegram.md) |
| Threema | [threema](gerado/parsers-threema.md) |
| Skype | [skype](gerado/parsers-skype.md) |
| Discord | [discord](gerado/parsers-discord.md) |
| E-mail, calendários e contatos Win10 | [mail](gerado/parsers-mail.md) |
| vCard | [vcard](gerado/parsers-vcard.md) |
| Chrome/Edge/Firefox/Safari/IE | [browsers](gerado/parsers-browsers.md) |
| Windows Event Transcript | [eventtranscript](gerado/parsers-eventtranscript.md) |
| EVTX | [evtx](gerado/parsers-evtx.md) |
| Timeline | [winx](gerado/parsers-winx.md) |
| Registro Windows | [registry](gerado/parsers-registry.md) |
| Atalhos | [lnk](gerado/parsers-lnk.md) |
| USN Journal | [usnjrnl](gerado/parsers-usnjrnl.md) |
| Google Drive | [gdrive](gerado/parsers-gdrive.md) |
| SQLite, recuperação e JDBC | [sqlite](gerado/parsers-sqlite.md), [jdbc](gerado/parsers-jdbc.md) |
| EDB, Access, DBF | [database](gerado/parsers-database.md), [java-dbf](gerado/parsers-java-dbf.md) |
| BitTorrent, eMule, Shareaza e Ares | [bittorrent](gerado/parsers-bittorrent.md), [emule](gerado/parsers-emule.md), [shareaza](gerado/parsers-shareaza.md), [ares](gerado/parsers-ares.md) |
| ZIP/RAR/7z e compressão | [compress](gerado/parsers-compress.md) |
| APK | [apk](gerado/parsers-apk.md) |
| XML/OLE/PDF/OFX/OFC | [misc](gerado/parsers-misc.md) |
| Certificados, keystore e CAPI | [security](gerado/parsers-security.md) |
| Plist e NSKeyedArchive | [plist](gerado/parsers-plist.md) |
| Imagem, vídeo e OCR | [image](gerado/parsers-image.md), [video](gerado/parsers-video.md), [ocr](gerado/parsers-ocr.md) |
| Geodados | [iped-geo](gerado/iped-geo.md) |
| Tor e VLC | [tor](gerado/parsers-tor.md), [vlc](gerado/parsers-vlc.md) |
| Dispatch/fallback/isolamento/extensões | [standard](gerado/parsers-standard.md), [fork](gerado/parsers-fork.md), [external](gerado/parsers-external.md), [python](gerado/parsers-python.md) |
| Utilidades do parsing | [util](gerado/parsers-util.md) |

O índice gerado inclui também app, viewers, BFAC, utils e carvers. Isso permite rastrear apresentação, relatórios e estado auxiliar sem confundi-los com modelos de artefato.

## Dados para reutilização no projeto

| Arquivo | Conteúdo e contrato |
|---|---|
| [fontes.json](dados/fontes.json) | Pacote, imports, módulo/família, escopo, SHA e permalink de cada fonte Java |
| [tipos.json](dados/tipos.json) | Classes, interfaces, enums, tipos internos/anônimos, herança e interfaces |
| [campos.json](dados/campos.json) / [CSV](dados/campos.csv) | Todos os campos declarados, tipo Java, modificadores, inicializador e constantes resolvíveis |
| [metodos.json](dados/metodos.json) | Assinaturas e posições de métodos/construtores, incluindo getters computados |
| [parsers.json](dados/parsers.json) / [CSV](dados/parsers.csv) | Expressões e candidatos estáticos de entrada, registros, escritas MIME e emissões da classe |
| [metadados.json](dados/metadados.json) / [CSV](dados/metadados.csv) | Chamadas candidatas: receptor, operação, método, argumentos, chave/valor resolvíveis e origem |
| [propriedades.json](dados/propriedades.json) | Constantes do núcleo e pontos de escrita agrupados por chave/expressão |
| [campos-dinamicos.json](dados/campos-dinamicos.json) | Acessos a mapas/modelos; chave literal ou expressão e getter/método |
| [chamadas.json](dados/chamadas.json) | Chamadas AST das operações selecionadas, inclusive as que não passaram pelo filtro de Metadata |
| [relacoes-estruturais.json](dados/relacoes-estruturais.json) / [CSV](dados/relacoes-estruturais.csv) | Referências internas resolvidas por campo/herança/interface, sem inferir semântica de domínio |
| [tipos-nao-resolvidos.json](dados/tipos-nao-resolvidos.json) | Tipos externos, parâmetros genéricos e referências não resolvidas conservadoramente |
| [registros-config.json](dados/registros-config.json) | Ocorrências ativas de parsers, tarefas, providers e definições MIME |
| [tipos-mime.json](dados/tipos-mime.json) | Construtores MediaType e associações XML/categorias; expressões dinâmicas preservadas |
| [literais-formato-mime.json](dados/literais-formato-mime.json) | Literais sintaticamente parecidos com MIME; podem ser caminhos e não são confirmação de tipo |
| [scripts.json](dados/scripts.json), [regex.json](dados/regex.json), [categorias.json](dados/categorias.json) | Extensões, entradas ativas de RegexConfig e classificação da interface |
| [dependencias.json](dados/dependencias.json) | Declarações Maven e versões/expressões; não é árvore de dependências resolvida |
| [testes.json](dados/testes.json) | Caminhos de fontes de teste e fixtures, sem copiar conteúdo de evidências |
| [manifesto.json](dados/manifesto.json) | Snapshot, método, denominadores de cobertura e hashes dos arquivos rastreados |

## Limites que fazem parte do catálogo

- O UFED aceita `GenericModel`, chaves e tipos fornecidos pelo XML. O conjunto possível de campos não é finito no código. O catálogo cobre as classes, getters, fábrica, handlers e mecanismo genérico desse snapshot.
- Tika, bibliotecas de PST/SQLite, decoders Telegram, ferramentas externas e plugins fornecem contratos fora do clone. Registros e dependências são catalogados; seus símbolos internos não são apresentados como código IPED inspecionado.
- `JavacTask.parse` garante extração sintática dos membros, sem análise semântica de dependências. As chamadas de Metadata usam filtro conservador por expressão/receptor; podem exigir confirmar tipos, helpers, condições e renomeações. Todas as operações selecionadas ficam em chamadas.json para auditoria.
- A expansão de constantes/coleções é parcial e mantém as expressões não resolvidas. Retorno declarado de `getSupportedTypes` não garante disponibilidade em cada plataforma/configuração.
- Um caminho de teste comprova que o recurso está versionado; seus resultados não foram executados nesta catalogação. O inventário informa tamanho de fixtures, inclusive arquivos vazios que não demonstram disponibilidade de amostra funcional. Confiança empírica e teste ponta a ponta pertencem à fase de validação do futuro esquema.

Esses limites não são campos omitidos: são pontos de extensão/dinamismo explicitamente representados, para que a ontologia não imponha um fechamento que o próprio IPED não possui.

## Reproduzir e conferir

Requisitos: Python 3.9+ e JDK completo 17+. A ferramenta usa apenas a biblioteca padrão e o compilador local; não instala dependências, não faz build nem executa o IPED.

Na raiz deste projeto:

```sh
python3 sources/IPED-arch/catalogo/ferramentas/gerar_catalogo.py
python3 sources/IPED-arch/catalogo/ferramentas/gerar_catalogo.py --check
python3 sources/IPED-arch/catalogo/ferramentas/validar_referencias.py
```

A geração exige o commit fixado e arquivos rastreados do clone sem alterações. A verificação compara conjunto de arquivos, SHA-256 das fontes e dos geradores, contagens, proprietários dos campos e arquivo/linha/permalink de registros, inclusive referências aninhadas. O segundo validador confere links locais, títulos, referências Markdown e arquivos/intervalos de linha dos permalinks contra o clone. Os capítulos manuais não são sobrescritos.

Para reconstruir o checkout em uma nova cópia deste projeto:

```sh
git clone --no-checkout https://github.com/sepinf-inc/IPED.git sources/IPED-arch/IPED
git -C sources/IPED-arch/IPED checkout --detach 3bf1af4743ef6e8fda76894c6be5116219af3ae5
```

O checkout atual é um clone Git aninhado e shallow, independente do repositório deste projeto; não foi convertido em submódulo. A identidade do snapshot está preservada no manifesto e nos links permanentes.
