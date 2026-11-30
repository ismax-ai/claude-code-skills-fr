---
name: arrete-de-faire-ton-putain-de-chevalier-blanc
description: Skill de relecture pour Claude Code. Il retire d'un texte destiné au public les phrases inutiles que Claude ajoute sous ses visuels pour expliquer, dater ou justifier ce qu'il montre (« interface recréée », « textes masqués », « relevé le… », « exemple fictif », « à titre d'illustration »). À utiliser avant d'écrire ou de publier une page web, une page de vente, une formation, une légende, un carrousel, une newsletter ou une story, et quand l'utilisateur dit « chevalier blanc », « on le sait », « les gens ne sont pas cons », « pourquoi tu te justifies ».
---

# Arrête de faire ton putain de chevalier blanc

## Définition

Ce skill est une règle de relecture pour Claude Code. Il s'applique aux textes destinés à être lus par le public : pages web, pages de vente, formations en ligne, légendes, carrousels, newsletters, stories.

Il interdit une catégorie précise de phrases, appelées ici **phrases de chevalier blanc**. Une phrase de chevalier blanc accompagne un contenu montré au lecteur et ne lui apprend rien. Claude les écrit par excès d'explication. Elle prend l'une des quatre formes suivantes :

1. **La mention de fabrication.** Elle dit comment l'image ou l'exemple a été produit. Exemples : « Interface recréée. », « Textes masqués. », « Capture du tableau de bord. », « Image d'illustration. », « Simulation. »
2. **La date ou la source de lecture.** Elle dit quand et où une information a été relevée. Exemples : « Relevé le 29/11. », « Page d'aide lue le 29/11. », « Écrit par la commande le 26/11. »
3. **L'excuse.** Elle prévient le lecteur que le contenu n'est pas réel ou pas certain. Exemples : « Exemple fictif. », « Données fictives. », « À titre d'illustration. », « Repère à prendre comme une hypothèse, pas comme une loi. »
4. **L'explication de l'évident.** Elle décrit une image, un GIF ou une animation que le lecteur comprend seul. Exemple : « C'est la tête que fait une visiteuse » sous un GIF qui montre précisément cette tête.

## Pourquoi ces phrases sont retirées

Le lecteur ne les demande pas et elles ne lui apprennent rien. Elles allongent le texte et le rendent moins clair. Reproduire l'interface d'un réseau social, d'une application ou d'une conversation pour enseigner est une pratique courante, et le lecteur le sait : il n'y a rien à signaler. Le lui rappeler revient à le traiter comme s'il ne le savait pas.

## Ce que fait le skill

Avant d'écrire ou de modifier un texte public, Claude relit chaque légende et chaque phrase qui accompagne un visuel, et se pose une question : « Est-ce que cette phrase apprend quelque chose au lecteur ? » Si elle entre dans l'une des quatre formes, elle est supprimée. Elle n'est pas reformulée.

## Ce qui reste permis

- **Une date utile au lecteur**, quand l'information expire : un prix, la fin d'une offre, une date limite. La date est dite une seule fois, dans la phrase. Exemple : « L'offre se termine le 14 décembre. »
- **Un lien vers la source**, sous forme de bouton ou de lien (« Voir sur Instagram ↗ »), sans phrase de justification autour.
- **Une mention exigée par la loi**, par exemple une publicité ou un partenariat rémunéré, qu'il faut signaler.

Si un contenu est faux ou inventé, la solution n'est pas de l'annoncer comme tel : il est remplacé par un contenu réel.

## Le crochet (facultatif)

Le skill est livré avec un crochet Claude Code, `chevalier_blanc.py`, qui applique la règle automatiquement.

- **Déclenchement.** Il s'exécute avant chaque écriture de fichier par Claude (outils Write et Edit).
- **Ce qu'il lit.** Il lit seulement le texte nouveau, dans les fichiers `.html`, `.htm`, `.md`, `.mdx`, `.js`, `.txt` et `.json`.
- **Ce qu'il fait.** Si ce texte contient l'une des formules interdites, il refuse l'écriture et indique à Claude la phrase à retirer.
- **Ce qu'il ignore.** Les dossiers où ces formules sont citées comme interdites : `~/.claude/`, `plans/`, `audits/`, `specs/`, et les fichiers `CLAUDE.md` et `CAHIER*.md`.

Installation : copier le fichier dans `~/.claude/hooks/`, puis ajouter dans `~/.claude/settings.json` :

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/chevalier_blanc.py", "timeout": 10 }]
      }
    ]
  }
}
```

Vérification : `python3 ~/.claude/hooks/chevalier_blanc.py --self-test` doit afficher `self-test PASS`.

## Faire évoluer la règle

Chaque nouvelle formule relevée par l'utilisateur s'ajoute à la liste `MOTIFS` du crochet, avec un cas d'essai dans `self_test()`. L'auto-test doit ensuite passer à nouveau.
