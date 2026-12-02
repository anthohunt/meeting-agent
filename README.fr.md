[English](README.md) · **Français**

# Agent de réunion

**Transcrit la réunion, distingue les voix et tient le compte-rendu au fil de l'eau ; les participants le corrigent en direct.**

![Un passage dans le système : parole, transcription, identification des voix, compte-rendu, écrans en direct, lien de partage](docs/demo.fr.gif)

*Vrais écrans d'un passage sur un enregistrement public ([AMI Meeting Corpus](https://groups.inf.ed.ac.uk/ami/corpus/), réunion ES2004b, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Le produit s'appelle « Facilitateur » à l'écran.*

**État : projet arrêté le 3 novembre 2026, service hors ligne. Le code est privé ; ce dépôt décrit ce que faisait le système et comment il était construit.**

## Ce qu'il fait

- **Transcription en direct.** Le micro est transcrit dans le navigateur, le son de la visio par Whisper ; chaque ligne est horodatée. Les voix distantes sont distinguées par empreinte vocale et se renomment une fois pour toute la réunion.
- **Compte-rendu en direct.** Un résumé, des décisions actées, reportées ou rejetées, des actions avec un seul responsable et une échéance jamais inventée. Chaque point cite la ligne de transcription qui le justifie ; un point sans source est signalé.
- **Corrections.** Chacun réécrit, supprime ou ajoute une ligne. Une ligne corrigée est verrouillée pour l'agent, et la correction lui revient comme une règle à suivre.
- **Conseil ou consigne.** Deux champs : *Conseil* répond aux questions sans rien changer ; *Consigne* modifie le compte-rendu ou le schéma.
- **Schémas.** L'agent ouvre un schéma quand quelqu'un décrit un système ou un processus, une fenêtre par sujet.
- **Partage.** Un lien montre le compte-rendu et les schémas en direct, en lecture seule, sans compte ; la transcription, la liste des connectés et le coût ne sont pas partagés. Export PDF.

## Écrans

**Le compte-rendu en cours d'écriture.** Décisions et actions avec leur responsable, sur la réunion AMI ci-dessus.

![Compte-rendu en direct : résumé, huit décisions actées, actions par responsable](docs/live-minutes.png)

**La transcription attribuée.** Les voix distantes s'appellent « Distant 1, 2, 4 » tant que personne ne les renomme. Les erreurs de Whisper sur la parole superposée sont laissées telles quelles.

![Transcription horodatée avec étiquettes de locuteurs](docs/live-transcript.png)

**Le lien de partage.** Ce que voit un lecteur extérieur : le compte-rendu seul, en lecture seule.

<p align="center"><img src="docs/share-view.png" alt="Vue de partage du compte-rendu, en lecture seule" width="620"></p>

<sub>Les responsables d'actions (designer, marketing, coordinateur) sont déduits de la discussion : personne n'annonce son rôle dans l'enregistrement.</sub>

## Architecture

![Architecture de l'agent de réunion : le navigateur envoie parole et corrections au serveur Node.js, qui envoie le son de la visio à Groq Whisper, demande qui parle au service d'empreintes vocales, fait mettre à jour le compte-rendu par Claude Haiku toutes les 15 secondes, enregistre un fichier JSON par réunion et pousse le compte-rendu en direct aux participants et au lien de partage en lecture seule](docs/architecture.fr.svg)

- **Serveur.** Node.js et WebSocket dans Docker sur un VPS, une seule page sans framework, un fichier JSON par réunion.
- **Transcription.** Groq Whisper large-v3 (API en ligne) pour le son de la visio.
- **Compte-rendu et schémas.** Claude Haiku 4.5 (API en ligne), mis à jour toutes les 15 secondes.
- **Identification des voix.** Un service Python sur le même serveur (sherpa-onnx, empreintes ERes2NetV2).

## Identification des voix : mesurer, puis changer

En production, l'identification des locuteurs avait créé 107 étiquettes de voix pour six personnes. Le défaut a été reproduit sur une réunion publique dont on connaît les locuteurs (AMI ES2004a, 4 personnes), rejouée comme la production reçoit le son, et chaque correction a été gardée ou abandonnée sur les chiffres.

![Banc d'identification des voix : de 40 identités à 6, pureté de 63 % à 76 %, exactitude de 60 % à 84 %, deux changements rejetés](docs/voice-id-bench.svg)

- Ignorer les tours de moins d'une seconde a été le plus gros gain : 29 % des tours sont aussi courts et leur empreinte n'est que du bruit.
- Encore imparfait : 6 identités pour 4 personnes, et deux voix proches peuvent fusionner. D'où la possibilité de renommer un locuteur une fois pour toute la réunion.
- Le banc porte sur une seule réunion publique. Ses scripts et données sont dans le dépôt privé et ne sont pas publiés ici.

## Principes

| Principe | En pratique |
|---|---|
| **La correction humaine fait foi** | Une ligne corrigée est verrouillée côté serveur ; aucune consigne ne peut l'annuler. |
| **Les corrections deviennent des règles** | Chaque correction est renvoyée à l'agent comme une consigne à généraliser. |
| **Conseiller et agir sont séparés** | Un champ ne fait que répondre ; seul l'autre peut modifier le compte-rendu. |
| **Mesurer avant de changer** | L'identification des voix a été réglée sur un banc rejouable. |

## Données

- Les écrans et le banc n'utilisent que le corpus public AMI : aucune donnée de client ni de collègue.
- Le son de la visio part chez Groq pour la transcription et la transcription chez Anthropic pour le compte-rendu (deux API en ligne, voir l'architecture). Les empreintes vocales étaient calculées sur le serveur du projet, pas par une API tierce.
- Le lien de partage n'expose jamais la transcription, la liste des participants ni le coût.

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `README.md`, `README.fr.md` | Cette page, en anglais et en français |
| `docs/` | Animation de démo, schéma d'architecture, figure du banc, vraies captures d'écran |
| `tests/` | Vérifie que chaque image et chaque lien local existent, que les SVG sont valides et qu'aucune donnée privée ne s'est glissée |
| `.github/workflows/` | Lance ces vérifications à chaque push |

Lancer les vérifications : `python3 -m unittest discover -s tests` (Python 3.9+, sans dépendance).

---

**Anthony Hunt** · [Page du projet sur ingevision.cloud](https://ingevision.cloud/?p=meeting-agent) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

<sub>Textes et images © 2026 Anthony Hunt, tous droits réservés ; voir [LICENSE.md](LICENSE.md). Données de démonstration : AMI Meeting Corpus, Université d'Édimbourg, CC BY 4.0, montrées telles que le système les a transcrites et résumées.</sub>
