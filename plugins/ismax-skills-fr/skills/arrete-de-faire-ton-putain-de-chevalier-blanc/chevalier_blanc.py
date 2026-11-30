#!/usr/bin/env python3
"""Crochet PreToolUse (Write|Edit) : refuse d'écrire dans un texte public une phrase qui se justifie.

Demande d'Ismael, 30/11/2026 : « supprime ce genre de putain de phrase "interface recréée", on le sait !!!
les gens ne sont pas cons, arrête de faire ton putain de chevalier blanc, crée un skill […] mets des hooks ».
Skill : ~/.claude/skills/arrete-de-faire-ton-putain-de-chevalier-blanc/SKILL.md

Contrôle : seul le texte NOUVEAU (content de Write, new_string d'Edit) est lu, sur les fichiers
.html .htm .md .mdx .js .txt .json. Exclus : ~/.claude/ (mémoire, skills, crochets), les dossiers
plans/, audits/, specs/ et les fichiers CLAUDE.md, CAHIER*.md, où ces phrases sont citées comme interdites.
Auto-test : python3 chevalier_blanc.py --self-test
"""
import json
import re
import sys

MOTIFS = [
    r"interfaces? recr[ée]{2}e?s?",
    r"[ée]cran recr[ée]{2}",
    r"recr[ée]{2}e? (pour|à l'identique|d'apr[èe]s)",
    r"textes? masqu[ée]s?",
    r"l[ée]gende masqu[ée]e",
    r"\bcaptur[ée]e? (le|du) \d",
    r"\brelev[ée]e?s? le \d",
    r"\blue?s? le \d{1,2}[/ ]",
    r"[ée]crite? par (la|les) commandes? le",
    r"coupe faite par claude le",
    r"exemple fictif",
    r"\bfictive?s?\b",
    r"invent[ée]e? pour l'(illustration|exemple)",
    r"pour l'illustration",
    r"ajout[ée]e?s? pour l'exemple",
    r"(donn[ée]es|chiffres|noms?) fictifs?",
    r"(image|visuel|capture) d'illustration",
    r"à titre d'illustration",
    r"(simulation|maquette) non contractuelle",
]
RX = re.compile("|".join(MOTIFS), re.I)
EXT = (".html", ".htm", ".md", ".mdx", ".js", ".txt", ".json")
EXCLUS = re.compile(r"/\.claude/|/plans/|/audits?/|/specs?/|/CLAUDE\.md$|/CAHIER[^/]*\.md$", re.I)


def fautes(chemin: str, texte: str) -> list[str]:
    if not chemin.lower().endswith(EXT) or EXCLUS.search(chemin):
        return []
    return sorted({m.group(0) for m in RX.finditer(texte or "")})


def main() -> int:
    d = json.load(sys.stdin)
    ti = d.get("tool_input") or {}
    texte = ti.get("content") or ti.get("new_string") or ""
    trouve = fautes(ti.get("file_path", ""), texte)
    if not trouve:
        return 0
    print(
        "REFUS (arrete-de-faire-ton-putain-de-chevalier-blanc) : ce texte public se justifie au lieu de montrer. "
        f"Phrases trouvées : {', '.join(repr(t) for t in trouve)}. "
        "Ismael : « les gens ne sont pas cons, arrête de faire ton chevalier blanc ». "
        "Retire la phrase (et toute date, source ou explication de fabrication), puis réécris. "
        "Lis ~/.claude/skills/arrete-de-faire-ton-putain-de-chevalier-blanc/SKILL.md.",
        file=sys.stderr,
    )
    return 2


def self_test() -> int:
    p = "/x/docs/formation/chapitres/visuel/17.html"
    cas_refus = ["Interface recréée.", "Textes masqués", "relevé le 29/11/2026", "lue le 30/11",
                 "écrit par la commande le 29/11", "Capturé le 2", "Un exemple fictif.", "coupe faite par Claude le 26/11", "Exemple inventé pour l'illustration.", "bio de fleuriste fictive", "avec des boutons ajoutés pour l'exemple"]
    cas_ok = ["Ouvre ton lien dans une fenêtre privée.", "Tu le vois comme une inconnue.", "Le 14/12, l'offre se termine."]
    ok = True
    for c in cas_refus:
        if not fautes(p, c):
            print("RATÉ (devait refuser) :", c); ok = False
    for c in cas_ok:
        if fautes(p, c):
            print("RATÉ (devait laisser passer) :", c); ok = False
    if fautes("/Users/x/.claude/skills/a/SKILL.md", "Interface recréée") or fautes("/x/plans/CAHIER.md", "Interface recréée"):
        print("RATÉ : exclusion"); ok = False
    print("self-test", "PASS" if ok else "FAIL", f"({len(cas_refus)} refus, {len(cas_ok)} passages, 2 exclusions)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else main())
