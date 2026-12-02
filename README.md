**English** · [Français](README.fr.md)

# Meeting agent

**Transcribes a meeting, tells the voices apart and keeps the minutes as it goes; the participants correct them live.**

![One pass through the system: speech in, transcript, voice labels, minutes, live screens, share link](docs/demo.gif)

<details><summary>French version of the animation</summary>

![Un passage dans le système : parole, transcription, identification des voix, compte-rendu, écrans en direct, lien de partage](docs/demo.fr.gif)

</details>

*Real screens from a run on a public recording ([AMI Meeting Corpus](https://groups.inf.ed.ac.uk/ami/corpus/), meeting ES2004b, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The interface is in French; the product name on screen is "Facilitateur".*

**Status: project stopped on 3 November 2026, service offline. The code is private; this repository documents what the system did and how it was built.**

## What it does

- **Live transcript.** The microphone is transcribed in the browser, the call's audio by Whisper; every line is time-stamped. Remote voices are labelled by voiceprint and can be renamed once for the whole meeting.
- **Live minutes.** A summary, decisions marked agreed, postponed or rejected, actions with one owner and a deadline that is never invented. Each item cites the transcript line behind it; an unsourced item is flagged.
- **Human edits.** Anyone rewrites, deletes or adds a line. An edited line is locked against the agent, and the correction goes back to it as a rule to follow.
- **Advice or instruction.** Two inputs: *Advice* answers questions without changing anything; *Instruction* edits the minutes or the diagram.
- **Diagrams.** The agent opens a diagram when someone describes a system or a process, one window per topic.
- **Sharing.** A link shows the minutes and diagrams live, read-only, without an account; the transcript, who is online and the cost are not shared. PDF export.

## Screens

**Minutes being written.** Decisions and actions with their owner, from the AMI run above.

![Live minutes: summary, eight agreed decisions, actions grouped by owner](docs/live-minutes.png)

**Attributed transcript.** Remote voices are labelled "Distant 1, 2, 4" until someone renames them. Whisper's mistakes on overlapping speech are left as they came out.

![Live transcript with time stamps and speaker labels](docs/live-transcript.png)

**Share link.** What an outside reader sees: minutes only, read-only.

<p align="center"><img src="docs/share-view.png" alt="Read-only share view of the minutes" width="620"></p>

<sub>The action owners (designer, marketing, coordinator) were inferred from the discussion: nobody states their role in the recording.</sub>

## Architecture

![Meeting agent architecture: the browser sends speech and edits to the Node.js server, which sends call audio to Groq Whisper, asks a voiceprint service who spoke, has Claude Haiku update the minutes every 15 seconds, saves one JSON file per meeting, and pushes the minutes live to participants and to a read-only share link](docs/architecture.svg)

<details><summary>French version of the diagram</summary>

![Architecture de l'agent de réunion](docs/architecture.fr.svg)

</details>

- **Server.** Node.js and WebSocket in Docker on one VPS, a single page without a framework, one JSON file per meeting.
- **Transcription.** Groq Whisper large-v3 (online API) for the call audio.
- **Minutes and diagrams.** Claude Haiku 4.5 (online API), updated every 15 seconds.
- **Voice ID.** A Python service on the same server (sherpa-onnx, ERes2NetV2 embeddings).

## Voice identification: measured, then changed

In production the speaker identification had created 107 voice labels for six people. The failure was reproduced on a public meeting with known speakers (AMI ES2004a, 4 speakers), replayed the way production receives audio, and each fix was kept or dropped on the numbers.

![Voice identification bench: 40 identities down to 6, purity 63% to 76%, accuracy 60% to 84%, two rejected changes](docs/voice-id-bench.svg)

- Ignoring turns under one second was the biggest gain: 29 % of turns are that short and their voiceprint is noise.
- Still imperfect: 6 identities for 4 speakers, and two similar voices can merge. That is why a speaker can be renamed once for the whole meeting.
- The bench was a single public meeting. Its scripts and fixtures live in the private repository and are not published here.

## Design principles

| Principle | In practice |
|---|---|
| **The human edit is final** | An edited line is locked on the server; no prompt can undo it. |
| **Corrections become rules** | Each edit is fed back to the agent as an instruction to generalise. |
| **Advice and action are separate** | One input only answers questions; only the other may change the minutes. |
| **Measure before changing** | Speaker identification was tuned on a replayable bench. |

## Data

- The screens and the bench use only the public AMI corpus: no client or colleague material.
- Call audio is sent to Groq for transcription and the transcript to Anthropic for the minutes (both online APIs, see the architecture). Voiceprints were computed on the project's own server, not by a third-party API.
- The share link never exposes the transcript, the attendee list or the cost.

## Repository contents

| Path | What it is |
|---|---|
| `README.md`, `README.fr.md` | This page, in English and French |
| `docs/` | Demo animation, architecture diagram, bench figure, real screen captures |
| `tests/` | Checks that every image and link target exists, the SVGs parse and no private data slips in |
| `.github/workflows/` | Runs those checks on every push |

Run the checks locally with `python3 -m unittest discover -s tests` (Python 3.9+, no dependencies).

---

**Anthony Hunt** · [Project page on ingevision.cloud](https://ingevision.cloud/en/?p=meeting-agent) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

<sub>Text and images © 2026 Anthony Hunt, all rights reserved; see [LICENSE.md](LICENSE.md). Demonstration data: AMI Meeting Corpus, University of Edinburgh, CC BY 4.0, shown as transcribed and summarised by the system.</sub>
