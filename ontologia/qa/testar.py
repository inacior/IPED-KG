"""Conferência semântica, SHACL e interoperabilidade do vocabulário."""
import argparse
from pathlib import Path
import subprocess
import tempfile

from pyshacl import validate
from rdflib import Graph, Namespace
from rdflib.compare import isomorphic
from rdflib.namespace import OWL, RDF, SH

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/"
IPED = Namespace(BASE + "iped.owl#")
PRELUDE = (
    f"@prefix iped: <{IPED}> . "
    "@prefix ex: <urn:iped:synthetic:> . "
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> . "
)
REFERENCE = "ex:r a iped:AttachmentReference ; iped:hasResolutionAttempt ex:a . "
FILE = "ex:f a iped:FileItem . "
SUCCESS = "ex:a a iped:SuccessfulAttachmentResolution . "
FAILURE = "ex:a a iped:UnsuccessfulAttachmentResolution . "
FOUND = "ex:a iped:attemptLocatedItem ex:f . "
REPROCESSING = (
    REFERENCE + FILE + FAILURE
    + "ex:r iped:hasResolutionAttempt ex:b . "
    + "ex:b a iped:SuccessfulAttachmentResolution ; iped:attemptLocatedItem ex:f . "
)

# For each negative case, verify the actual constraint reported.
CASES = {
    "origem-incerta": ("ex:m a iped:InstantMessage .", None),
    "anexo-sem-tentativa": (
        "ex:m a iped:Message ; iped:referencesAttachment ex:r . ex:r a iped:AttachmentReference .",
        None,
    ),
    "reprocessamento": (REPROCESSING, None),
    "sucesso-sem-item-explicito": (REFERENCE + SUCCESS, SH.MinCountConstraintComponent),
    "falha-com-item": (REFERENCE + FAILURE + FOUND + FILE, SH.MaxCountConstraintComponent),
    "tentativa-sem-referencia": (FAILURE, SH.MinCountConstraintComponent),
    "remetente-com-tipo-incorreto": (
        "ex:m a iped:Message ; iped:sentBy ex:f . " + FILE, SH.ClassConstraintComponent,
    ),
    "data-com-datatype-incorreto": (
        'ex:m a iped:WhatsAppMessage ; iped:messageTimestamp "ontem" .', SH.DatatypeConstraintComponent,
    ),
    "whatsapp-conta-desconhecida": ("ex:m a iped:WhatsAppMessage .", None),
    "whatsapp-conta-identificada": (
        "ex:m a iped:WhatsAppMessage ; iped:observedInWhatsAppAccountContext ex:local . "
        "ex:local a iped:WhatsAppAccount .", None,
    ),
    "whatsapp-contexto-de-outro-app": (
        "ex:m a iped:WhatsAppMessage ; iped:observedInWhatsAppAccountContext ex:other . "
        "ex:other a iped:TelegramAccount .", SH.ClassConstraintComponent,
    ),
    "threema-conta-desconhecida": ("ex:m a iped:ThreemaMessage .", None),
    "discord-contexto-de-outro-app": (
        "ex:m a iped:DiscordMessage ; iped:observedInDiscordAccountContext ex:a . "
        "ex:a a iped:SkypeAccount .", SH.ClassConstraintComponent,
    ),
    "ufed-identificador-sem-conta-resolvida": (
        'ex:c a iped:SignalConversation ; iped:ufedConversationReportedAccount "abc" .', None,
    ),
    "ufed-referencia-a-contato-em-vez-de-conta": (
        "ex:c a iped:SignalConversation ; iped:ufedConversationReferencedAccount ex:a . "
        "ex:a a iped:ContactRecord .", SH.ClassConstraintComponent,
    ),
}

MESSAGES = """
ex:incoming a iped:WhatsAppMessage ;
    iped:observedInWhatsAppAccountContext ex:local ;
    iped:sentBy ex:remoteParty ; iped:addressedTo ex:localParty .
ex:groupMessage a iped:WhatsAppBusinessMessage ;
    iped:observedInWhatsAppAccountContext ex:local ;
    iped:sentBy ex:localParty ; iped:addressedToConversation ex:chat ;
    iped:hasWhatsAppQuoteReference ex:quote, ex:unresolved .
ex:chat a iped:WhatsAppConversation ;
    iped:containsMessage ex:groupMessage ;
    iped:hasParticipant ex:localParty, ex:remoteParty .
ex:remoteParty iped:referencesAccount ex:remote .
ex:localParty iped:referencesAccount ex:local .
ex:local a iped:WhatsAppAccount .
ex:remote a iped:WhatsAppAccount .
ex:quote iped:pointsToMessage ex:incoming .
ex:unresolved iped:referencedMessageId "unknown" .
"""
OTHER_APPS = """
ex:skype a iped:SkypeMessage ; iped:observedInSkypeAccountContext ex:skypeAccount .
ex:skypeAccount a iped:SkypeAccount .
ex:threema a iped:ThreemaMessage ; iped:observedInThreemaAccountContext ex:threemaAccount .
ex:threemaAccount a iped:ThreemaAccount .
ex:telegram a iped:TelegramMessage ; iped:observedInTelegramAccountContext ex:telegramAccount .
ex:telegramAccount a iped:TelegramAccount .
ex:discord a iped:DiscordMessage ;
    iped:observedInDiscordAccountContext ex:discordLocal ; iped:sentBy ex:discordAuthor .
ex:discordAuthor iped:referencesAccount ex:discordRemote .
ex:discordLocal a iped:DiscordAccount .
ex:discordRemote a iped:DiscordAccount .
ex:signal a iped:SignalMessage .
ex:signalChat a iped:SignalConversation ; iped:containsMessage ex:signal ;
    iped:ufedConversationReferencedAccount ex:signalAccount .
ex:signalAccount a iped:SignalAccount .
ex:viber a iped:ViberMessage ; iped:inConversation ex:viberChat .
ex:viberChat a iped:ViberConversation ; iped:ufedConversationReportedAccount "account-id-only" .
"""
PROVENANCE = """
ex:record iped:documentedInItem ex:item .
ex:item iped:fromEvidenceSource ex:source ; iped:hasParentItem ex:parent .
ex:parent iped:hasParentItem ex:root .
ex:observation iped:observedIn ex:item .
ex:db iped:databaseHasTable ex:table .
ex:table iped:tableHasRow ex:row .
ex:box iped:hasMailFolder ex:folder .
ex:folder iped:containsEmail ex:email .
ex:msg iped:referencesAttachment ex:r .
ex:directMsg iped:referencesAttachment ex:directRef .
ex:directRef iped:resolvedToItem ex:f .
ex:torrent iped:torrentHasPayloadEntry ex:payload .
ex:payload iped:torrentPayloadMatchedItem ex:matched .
ex:geo iped:geoFileHasFeature ex:feature .
ex:parentKey iped:registryKeyHasSubkey ex:childKey .
""" + REPROCESSING


def deny(subject, property_, target):
    return (
        f" [] a <{OWL.NegativePropertyAssertion}> ; "
        f"<{OWL.sourceIndividual}> ex:{subject} ; "
        f"<{OWL.assertionProperty}> iped:{property_} ; "
        f"<{OWL.targetIndividual}> ex:{target} . "
    )


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def fixture(ttl):
    return Graph().parse(data=PRELUDE + ttl, format="turtle")


def reason(robot, temp, vocabulary, name, ttl, coherent):
    merged = Graph()
    merged += vocabulary
    merged += fixture(ttl)
    source = temp / (name + ".owl")
    merged.serialize(destination=source, format="xml")
    result = subprocess.run(
        ["java", "-jar", str(robot), "reason", "--reasoner", "hermit",
         "--input", str(source), "--output", str(temp / (name + "-reasoned.owl"))],
        text=True, capture_output=True,
    )
    if coherent:
        require(result.returncode == 0, result.stdout + result.stderr)
    else:
        message = (result.stdout + result.stderr).lower()
        require(result.returncode != 0 and "inconsisten" in message, message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--robot-jar", type=Path, required=True)
    args = parser.parse_args()
    owl = Graph().parse(ROOT / "iped.owl", format="xml")
    require(not set(owl.subjects(RDF.type, OWL.NamedIndividual)), "O vocabulário contém indivíduos nomeados.")
    approved, _, report = validate(owl, shacl_graph=str(ROOT / "qa/vocabulario.shacl.ttl"))
    require(approved, report)
    shapes = str(ROOT / "perfil-exportacao.shacl.ttl")
    for name, (data, violation) in CASES.items():
        conforms, results, report = validate(fixture(data), shacl_graph=shapes, ont_graph=owl)
        actual = set(results.objects(None, SH.sourceConstraintComponent))
        require(conforms == (violation is None) and (violation is None or violation in actual), f"{name}: {report}")

    query = (ROOT / "consultas/contas-whatsapp.rq").read_text(encoding="utf-8")
    synthetic = owl + fixture(MESSAGES)
    selected = {(str(m).rsplit(":", 1)[-1], str(role), str(account).rsplit(":", 1)[-1])
                for m, role, account in synthetic.query(query)}
    require(selected == {
        ("incoming", "contexto da extração", "local"),
        ("incoming", "remetente", "remote"),
        ("incoming", "destinatário endereçado", "local"),
        ("groupMessage", "contexto da extração", "local"),
        ("groupMessage", "remetente", "local"),
    }, f"Papéis de conta divergiram no SPARQL: {selected}")
    all_apps_query = (ROOT / "consultas/contas-aplicativos.rq").read_text(encoding="utf-8")
    selected = {(str(app), str(m).rsplit(":", 1)[-1], str(role), str(account).rsplit(":", 1)[-1])
                for app, m, role, account in (owl + fixture(OTHER_APPS)).query(all_apps_query)}
    require(selected == {
        ("Skype", "skype", "contexto da mensagem", "skypeAccount"),
        ("Threema", "threema", "contexto da mensagem", "threemaAccount"),
        ("Telegram", "telegram", "contexto da mensagem", "telegramAccount"),
        ("Discord", "discord", "contexto da mensagem", "discordLocal"),
        ("Discord", "discord", "remetente", "discordRemote"),
        ("Signal", "signal", "contexto da conversa", "signalAccount"),
    }, f"Papéis entre aplicativos divergiram no SPARQL: {selected}")

    with tempfile.TemporaryDirectory(prefix="iped-qa-") as directory:
        tmp = Path(directory)
        turtle = tmp / "iped.ttl"
        owl.serialize(destination=turtle, format="turtle")
        require(isomorphic(owl, Graph().parse(turtle, format="turtle")), "RDF/XML e Turtle divergiram.")
        reason(args.robot_jar, tmp, owl, "resultados-por-tentativa", REPROCESSING, True)
        reason(args.robot_jar, tmp, owl, "sucesso-sem-tripla", REFERENCE + SUCCESS, True)
        reason(args.robot_jar, tmp, owl, "falha-com-item", REFERENCE + FAILURE + FOUND + FILE, False)
        reason(args.robot_jar, tmp, owl, "papeis-sem-inferencias-indevidas", MESSAGES + PROVENANCE + "".join([
            deny("incoming", "sentByAccount", "local"),
            deny("groupMessage", "addressedToAccount", "remote"),
            deny("groupMessage", "addressedToAccount", "local"),
            deny("groupMessage", "quotesWhatsAppMessage", "groupMessage"),
            deny("item", "hasParentItem", "root"),
            deny("r", "resolvedToItem", "f"),
        ]), True)
        expected_edges = [
            ("incoming", "sentByAccount", "remote"),
            ("incoming", "addressedToAccount", "local"),
            ("local", "hasObservedWhatsAppMessage", "incoming"),
            ("chat", "conversationHasParticipantAccount", "remote"),
            ("groupMessage", "quotesWhatsAppMessage", "incoming"),
            ("incoming", "referencedByMessage", "groupMessage"),
            ("record", "recordFromEvidenceSource", "source"),
            ("observation", "observationFromEvidenceSource", "source"),
            ("root", "hasDescendantItem", "item"),
            ("db", "databaseHasRow", "row"),
            ("box", "mailboxContainsEmail", "email"),
            ("msg", "hasLocatedAttachmentItem", "f"),
            ("directMsg", "hasLocatedAttachmentItem", "f"),
            ("torrent", "torrentDescriptorMatchedPayloadItem", "matched"),
            ("feature", "geoFeatureExtractedFrom", "geo"),
            ("childKey", "registryKeyHasParentKey", "parentKey"),
        ]
        for index, (subject, property_, target) in enumerate(expected_edges, 1):
            reason(args.robot_jar, tmp, owl, f"{index}-{property_}",
                   MESSAGES + PROVENANCE + deny(subject, property_, target), False)
        reason(args.robot_jar, tmp, owl, "contexto-ufed-da-conversa",
               OTHER_APPS + deny("signalChat", "conversationObservedInAccountContext", "signalAccount"), False)
        reason(args.robot_jar, tmp, owl, "contextos-e-papeis-independentes", OTHER_APPS + "".join([
            deny("signal", "observedInAccountContext", "signalAccount"),
            deny("signal", "sentByAccount", "signalAccount"),
            deny("discord", "sentByAccount", "discordLocal"),
            deny("discord", "addressedToAccount", "discordLocal"),
        ]), True)
    print(f"SHACL: documentação do vocabulário e {len(CASES)} cenários sintéticos conferidos.")
    print(f"HermiT: {len(expected_edges) + 6} cenários semânticos conferidos. RDF/XML e Turtle isomorfos.")
    print("SPARQL: papéis distinguidos em mensagens privadas, de grupo e de diferentes aplicativos.")


if __name__ == "__main__":
    main()
