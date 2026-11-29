"""Verifica o esquema e sua rastreabilidade. Execute com Python 3 e ROBOT."""
import argparse
import csv
from functools import lru_cache
from pathlib import Path
import re
import subprocess
import tempfile
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
IPED = HERE.parent / "sources" / "IPED-arch" / "IPED"
PREFIX = "https://raw.githubusercontent.com/inacior/IPED-KG/main/ontologia/iped.owl#"
RDF = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
OWL = "http://www.w3.org/2002/07/owl#"
KINDS = ("Class", "ObjectProperty", "DatatypeProperty")


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


@lru_cache(maxsize=None)
def number_of_lines(revision, path):
    blob = subprocess.check_output(["git", "-C", str(IPED), "show", f"{revision}:{path}"])
    return len(blob.splitlines())


def check_sources(rows, terms, revision):
    require({row["termo"] for row in rows} == terms, "Há termos sem rastreabilidade.")
    for row in rows:
        url = row["origem"]
        pattern = (
            rf"https://github\.com/sepinf-inc/IPED/blob/{revision}/"
            r"([^#]+)#L([1-9]\d*)(?:-L([1-9]\d*))?"
        )
        match = re.fullmatch(pattern, url)
        require(match is not None, f"Referência fora do snapshot: {url}")
        path, start, end = match.groups()
        last_line = number_of_lines(revision, path)
        require(int(start) <= int(end or start) <= last_line, f"Linhas inválidas: {url}")


def check_core(results):
    expected = {
        "containsMessage": ("Conversation", "Message"),
        "inConversation": ("Message", "Conversation"),
        "hasParticipant": ("Conversation", "Participant"),
        "sentBy": ("Message", "Participant"),
        "addressedTo": ("Message", "Participant"),
        "referencesAccount": ("Participant", "Account"),
        "referencesContact": ("Participant", "ContactRecord"),
        "referencesAttachment": ("Message", "AttachmentReference"),
        "resolvedToItem": ("AttachmentReference", "FileItem"),
        "hasResolutionActivity": ("AttachmentReference", "AnalysisActivity"),
        "hasConversationReport": ("Conversation", "ConversationReport"),
        "materializedIn": ("Representation", "EvidenceItem"),
    }
    observed = [(row["relacao"], row["dominio"], row["alcance"]) for row in results]
    target = [(PREFIX + key, PREFIX + domain, PREFIX + range_) for key, (domain, range_) in expected.items()]
    require(sorted(observed) == sorted(target), "Domínios ou alcances divergiram no núcleo.")


def check_applications(rows, revision):
    path = (
        "iped-parsers/iped-parsers-impl/src/main/java/iped/parsers/ufed/"
        "UfedChatParser.java"
    )
    source = subprocess.check_output(["git", "-C", str(IPED), "show", f"{revision}:{path}"], text=True)
    expected = set(re.findall(r'Map\.entry\("([^"]+)", MediaType\.application\("x-ufed-chat-preview-', source))
    actual = {}
    for row in rows:
        if row["modalidade"] == "ufed-source":
            actual.setdefault(row["aplicativo"].casefold(), set()).add(
                row["superclasse"].removeprefix(PREFIX)
            )
    require(actual == {key: {"Conversation", "InstantMessage"} for key in expected},
            "As classes por aplicativo divergem do mapa de origem UFED.")
    dedicated = {row["aplicativo"].casefold() for row in rows
                 if row["modalidade"] == "dedicated-parser"
                 and row["superclasse"] == PREFIX + "InstantMessage"}
    require(dedicated == {"whatsapp", "telegram", "threema", "skype", "discord"},
            "Rotas dedicadas do núcleo de mensagens divergiram do recorte auditado.")
    accounts = {row["aplicativo"].casefold() for row in rows
                if row["superclasse"] == PREFIX + "Account"}
    ufed_accounts = {row["aplicativo"].casefold() for row in rows
                     if row["superclasse"] == PREFIX + "Account"
                     and row["modalidade"] == "ufed-account-record"}
    require(accounts == expected and ufed_accounts == expected - dedicated,
            "Classes de conta ou modalidades divergiram dos aplicativos de mensagem auditados.")
    return len(expected), len(dedicated)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--robot-jar", required=True, type=Path)
    args = cli.parse_args()
    ontology = HERE / "iped.owl"
    root = ET.parse(ontology).getroot()
    ontology_node = root.find(f"{{{OWL}}}Ontology")
    revision = ontology_node.findtext(f"{{{PREFIX}}}sourceRevision")
    require(re.fullmatch(r"[0-9a-f]{40}", revision or ""), "Revisão do IPED inválida.")
    inventory = {
        kind: {term.attrib[f"{{{RDF}}}about"] for term in root.findall(f"{{{OWL}}}{kind}")}
        for kind in KINDS
    }

    def robot(*command):
        subprocess.run(["java", "-jar", str(args.robot_jar), *map(str, command)], check=True)

    with tempfile.TemporaryDirectory(prefix="validar-iped-") as scratch:
        tmp = Path(scratch)
        profile = tmp / "perfil.txt"
        robot("validate-profile", "--profile", "DL", "--input", ontology, "--output", profile)
        require("closure in profile" in profile.read_text(), profile.read_text())
        robot("reason", "--reasoner", "hermit", "--input", ontology, "--output", tmp / "classificado.owl")

        def query(name):
            out = tmp / f"{name}.csv"
            robot("query", "--input", ontology, "--query", HERE / "consultas" / f"{name}.rq", out)
            with out.open(encoding="utf-8", newline="") as stream:
                return list(csv.DictReader(stream))

        rows = query("termos")
        check_sources(rows, set.union(*inventory.values()), revision)
        ufed, dedicated = check_applications(query("aplicativos"), revision)
        require(sum(int(row["quantidade"]) for row in query("familias"))
                == sum(map(len, inventory.values())), "Contagem por família divergente.")
        core = query("comunicacoes")
        check_core(core)
        relations = query("relacoes")
        require({row["propriedade"] for row in relations} == inventory["ObjectProperty"],
                "O inventário SPARQL não cobre todas as propriedades de objeto.")
        by_property = {row["propriedade"].removeprefix(PREFIX): row for row in relations}
        require(by_property["observedInWhatsAppAccountContext"]["inversa"]
                == PREFIX + "hasObservedWhatsAppMessage", "Inversa da conta local do WhatsApp ausente.")
        require(by_property["hasParentItem"]["superpropriedade"] == PREFIX + "hasAncestorItem",
                "A hierarquia de itens perdeu o vínculo entre pai e ancestral.")
        fields = {row["campo"].removeprefix(PREFIX): row["tipo"].rsplit("#", 1)[-1]
                  for row in query("campos-mensagem")}
        require(fields == {
            "externalRecordId": "string",
            "messageBody": "string",
            "messageTimestamp": "dateTime",
            "contactType": "string",
            "contactGroup": "string",
            "participantIdentifier": "string",
            "attachmentLookupExpression": "string",
        }, "Tipos de dados divergiram nos campos do núcleo.")
        unresolved = query("anexo-sem-item")
        require(unresolved == [{
            "estado": PREFIX + "UnresolvedAttachmentReference",
            "propriedade": PREFIX + "resolvedToItem",
            "limite": OWL + "Nothing",
        }], "Restrição de referência sem item incorreta.")
        resolutions = query("tentativas-anexo")
        require(len(resolutions) == 2 and {(row["estado"], row["propriedade"], row["quantificador"], row["alcance"])
                                         for row in resolutions} == {
            (PREFIX + "SuccessfulAttachmentResolution", PREFIX + "attemptLocatedItem",
             OWL + "someValuesFrom", PREFIX + "FileItem"),
            (PREFIX + "UnsuccessfulAttachmentResolution", PREFIX + "attemptLocatedItem",
             OWL + "allValuesFrom", OWL + "Nothing"),
        }, "Restrições das tentativas de resolução divergiram.")
        require(not query("instancias"), "A distribuição contém indivíduos de domínio.")

    print("OWL 2 DL e HermiT: OK")
    print(", ".join(f"{len(terms)} {kind}" for kind, terms in inventory.items()))
    print(f"{len(rows)} pares termo–referência conferidos no snapshot do Git.")
    print(f"{ufed} aplicativos no mapa UFED; {dedicated} com parsing dedicado de mensagens.")
    print(f"{len(core)} relações, {len(fields)} campos e {len(resolutions)} estados de tentativa conferidos. Zero instâncias.")


if __name__ == "__main__":
    main()
