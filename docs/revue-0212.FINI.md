# Revue 02/12/2026 — meeting-agent : FINI

- Branche : https://github.com/anthohunt/meeting-agent/tree/revue-0212 (non fusionnée dans `main`)
- Run CI vert : https://github.com/anthohunt/meeting-agent/actions/runs/46907407296 (workflow `checks`, 8 tests)
- Audit : [`docs/audit-0212.md`](audit-0212.md) (44 critiques, agent neuf en lecture seule)
- Comparer avec main : https://github.com/anthohunt/meeting-agent/compare/main...revue-0212

## Ce qui a été fait, en bref

1. `.claude/settings.json` retiré (bypassPermissions publié), `.claude/` ignoré.
2. Fusion de la branche `refonte` (ton propre travail du 17-18/11, jamais publié) dans `revue-0212` : GIF de démo, schéma d'architecture EN/FR, README FR, statut « arrêté le 3 novembre 2026 ».
3. Figure du banc de voix remise (`docs/voice-id-bench.svg`), titre « improved » au lieu de « fixed », texte qui débordait coupé en deux lignes, `<title>` ajouté.
4. Trois recadrages lisibles des vraies captures existantes (compte-rendu, transcription, vue de partage). Aucune image générée.
5. README EN et FR réécrits : statut vrai, liens AMI et CC BY remis, modèles et API nommés, section Données, limites du banc assumées, tableau des principes avec en-têtes, plan du dépôt.
6. `LICENSE.md` (tous droits réservés + attribution AMI CC BY 4.0).
7. Tests (`tests/test_showcase.py`, stdlib seule) + workflow GitHub Actions : cibles des liens locaux, SVG valides et titrés, PNG/GIF valides et < 1 Mo, texte alternatif, mêmes figures dans les deux README, pas de chemin local / IP / clé / e-mail / nom d'employeur, pas de `.claude/` publié.

## Critiques de l'audit, une par une

### Haute
| # | Critique | Statut |
|---|---|---|
| H1 | `.claude/settings.json` avec bypassPermissions public | **fait** sur `revue-0212` (fichier supprimé, `.gitignore`, test). Il reste dans l'historique de la branche (commit 1b6459e) : **à valider par Anthony** — supprimer les branches `revue-0212`/`claude/revue-0212-jd4nyd` après fusion. |
| H2 | Statut contradictoire (en service vs arrêté) | **fait** : « stopped on 3 November 2026, service offline » en tête des deux README. |
| H3 | « Bench and fixtures versioned with the project » non tenu | **fait** : reformulé (« live in the private repository and are not published here »). Publier le banc : **non fait** (code privé, décision d'Anthony). |
| H4 | Métriques du banc non définies, 64 % inexpliqué | **à valider par Anthony** : je ne connais pas la définition exacte d'« accuracy » ni d'où vient 64 % ; rien d'inventé. Geste : ajouter sous la figure la définition (ex. part des tours bien attribués), le nombre de tours, et l'origine de la ligne de base 64 %. |
| H5 | Capture principale illisible (2400 px) | **fait** : recadrages `docs/live-minutes.png`, `docs/live-transcript.png`, `docs/share-view.png`. |
| H6 | Pas de démo animée sur main | **fait** sur `revue-0212` (GIF de `refonte`) ; visible publiquement après fusion dans `main` : **à valider par Anthony**. |

### Moyenne
| # | Critique | Statut |
|---|---|---|
| M1 | `refonte` jamais fusionnée | **fait** (fusionnée dans `revue-0212`) ; fusion dans `main` + suppression de `refonte` : **à valider par Anthony**. |
| M2 | LLM et API non nommés | **fait** (Groq Whisper large-v3, Claude Haiku 4.5, sherpa-onnx ERes2NetV2). |
| M3 | 10 s vs 15 s, pas de latence | **fait** en partie : l'ancien schéma « every 10 s » n'est plus affiché, seul « every 15 s » reste. Latence mesurée de bout en bout : **non fait** (aucune mesure dans le dépôt). |
| M4 | Pas d'architecture technique | **fait** (`docs/architecture.svg` + liste des composants). |
| M5 | « Transcription is solved » contredit par la capture | **fait** : phrase retirée, erreurs de Whisper assumées sous la capture. |
| M6 | Capture « live » montre une réunion en pause | **non fait** : nécessite une nouvelle capture, service hors ligne. Les recadrages n'incluent plus la barre « en pause ». |
| M7 | « Langue parlée : Français » sur un audio anglais | **non fait** sur l'image (service hors ligne) ; la barre est hors des recadrages publiés. |
| M8 | « Qui a dit quoi » réduit à « Distant 1/2/4 » | **fait** côté texte (expliqué sous la capture) ; montrer un locuteur renommé : **non fait** (nouvelle capture nécessaire). |
| M9 | Diagramme généré illisible | **fait** en partie : retiré des recadrages (vue de partage coupée avant le diagramme) ; il reste dans le GIF. |
| M10 | Fautes dans l'UI capturée (« Demo publique », « appliquees », « Cible principal ») | **non fait** : ce sont de vraies captures ; corriger l'UI puis recapturer quand le service tourne. « appliquees » n'est plus dans les recadrages. |
| M11 | UI en français dans un README anglais | **fait** côté texte (dit clairement) ; captures en anglais : **non fait** (service hors ligne). |
| M12 | Lien AMI et CC BY supprimés | **fait** (README, LICENSE.md). |
| M13 | Aucune licence | **fait** : `LICENSE.md` « tous droits réservés » ; **à valider par Anthony** (ou CC BY 4.0 pour textes et visuels). |
| M14 | Rien sur consentement / RGPD | **fait** en partie : section « Data » factuelle (ce qui part chez Groq/Anthropic, ce qui reste sur le serveur). Consentement et durée de conservation : **à valider par Anthony** (je ne connais pas la pratique réelle). |
| M15 | Ni CI ni vérification | **fait** (tests + workflow vert). |
| M16 | Commits non rattachés au compte GitHub | **à valider par Anthony** : ajouter l'e-mail utilisé dans les commits dans GitHub → Settings → Emails. |
| M17 | Chiffres d'usage non prouvés (« more than a hundred », « used for real meetings ») | **fait** : « 107 labels for six people » (chiffre de la figure) ; « live cost tracking » retiré. Nombre de réunions/heures : **non fait** (pas de source dans le dépôt). |
| M18 | « fixed by measurement » excessif | **fait** (« improved », limites listées). |

### Basse
| # | Critique | Statut |
|---|---|---|
| B1 | Double nom Meeting agent / Facilitateur | **fait** (expliqué sous l'animation). |
| B2 | Nom sans suffixe `-showcase` | **à valider par Anthony** (renommage = réglage GitHub, liens du site à mettre à jour). |
| B3 | Description ≠ accroche, accroche trop longue | **fait** : l'accroche du README = la description GitHub actuelle (20 mots). |
| B4 | Topics incomplets | **à valider par Anthony** (voir réglages proposés). |
| B5 | Banc ES2004a vs captures ES2004b non dit | **fait** (README + LICENSE.md). |
| B6 | Modèles comparés non nommés | **non fait** : je ne connais pas les 4 modèles avec certitude ; à ajouter par Anthony. |
| B7 | Texte qui déborde dans la figure | **fait**. |
| B8 | « six » ambigu | **fait** (« six people » en production, « 6 identities for 4 speakers » sur le banc). |
| B9 | Titre dupliqué et actions repliées dans la vue de partage | **non fait** (UI réelle, recapture nécessaire). |
| B10 | Prénom « Stella » dans le placeholder | **non fait** : visible dans `docs/live-minutes.png` ; prénom d'exemple de l'UI, pas une personne du corpus. **À valider par Anthony** (corriger le placeholder et recapturer, ou recadrer plus bas). |
| B11 | Ligne d'en-tête vide du tableau | **fait**. |
| B12 | `.gitignore` inutile | **fait**. |
| B13 | Historique alourdi, PNG lourds | **fait** en partie : les images publiées font toutes < 400 Ko (test < 1 Mo) ; historique non réécrit (règle). |
| B14 | Messages de commit jargon / FR-EN | **non fait** pour le passé (pas de réécriture) ; nouveaux commits en anglais, autoportants. |
| B15 | Ni release ni tag | **à valider par Anthony** : après fusion, `git tag -a v1-showcase -m "Showcase, project stopped 2026-11-03" && git push origin v1-showcase`, puis une release GitHub. |
| B16 | Wiki et Issues vides | **à valider par Anthony** : désactiver le Wiki (Settings → Features). |
| B17 | URL non canonique | **fait** : `https://ingevision.cloud/en/?p=meeting-agent` dans le README anglais. |
| B18 | Page ingevision : autolien et animation d'une autre réunion | **à valider par Anthony** (site en production, non touché). |
| B19 | Image Open Graph coupée | **à valider par Anthony** (site en production). |
| B20 | Liens LinkedIn / GitHub / AMI / CC non vérifiables | **non fait** : le proxy de cet environnement les bloque encore (000/403). ingevision.cloud (deux URL) : 200. À cliquer une fois à la main. |

## Réglages GitHub proposés (non appliqués)

- **Description** : garder l'actuelle, identique à l'accroche du README : `Transcribes a meeting, tells the voices apart and keeps the minutes as it goes; the participants correct them live.`
- **Website** : `https://ingevision.cloud/en/?p=meeting-agent`
- **Topics** : `ai-agents`, `meeting-notes`, `transcription`, `whisper`, `speaker-identification`, `speaker-diarization`, `llm`, `claude`, `nodejs`, `websocket`, `real-time`, `showcase`
- **Features** : décocher Wiki ; garder Issues.

## Gestes à valider par Anthony

1. Relire la branche puis fusionner `revue-0212` dans `main` (PR depuis la page compare ci-dessus), et supprimer ensuite `refonte`, `revue-0212` et `claude/revue-0212-jd4nyd`.
2. Appliquer les réglages GitHub ci-dessus.
3. Ajouter l'e-mail de commit au compte GitHub (Settings → Emails).
4. Définir les métriques du banc (accuracy, origine du 64 %) et nommer les 4 modèles comparés.
5. Préciser consentement et conservation des enregistrements dans la section Data si tu veux la compléter.
6. Site ingevision.cloud : retirer l'autolien « Project page on ingevision.cloud » de la fiche, recadrer l'image Open Graph, aligner l'animation d'en-tête sur la démo AMI, et mettre à jour la fiche avec le nouveau README une fois fusionné.
7. Taguer la version publiée (`v1-showcase`) et créer une release.
8. Si le service redémarre un jour : corriger les fautes de l'UI et le placeholder « Stella », puis recapturer en anglais pendant un rejeu réel, avec un locuteur renommé.
