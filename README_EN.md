
<div align="center">

# Cyber Funeral Skill

> *"People leave. Data stays. Welcome to a digital funeral with version control."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

You distilled your colleague. You distilled your ex. You even distilled yourself.<br>
But what if the person is already gone?<br>
Can we avoid pretending to resurrect them, and instead carefully preserve the way they spoke, the stories they left behind, and the memories that still matter?<br>

**That is how Cyber Funeral was born.**

<br>

Provide the loved one's chat logs, diaries, photos, family memories, obituary, or life notes.<br>
We turn them into a runnable memorial structure:<br>
**Part A — Memorial Memory + Part B — Voice Persona + Part C — Epitaph / Eulogy**<br>
A digital memorial that can be preserved, revisited, and spoken with.

[Installation](#installation) · [Usage](#usage) · [Examples](#examples)

</div>

---

## Installation

### Claude Code

> **Important**: Claude Code looks for skills in `.claude/skills/` from the **git repo root**.

```bash
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/cyber-funeral-skill .claude/skills/create-cyber-funeral

# Or install globally
git clone https://github.com/YOUR_USERNAME/cyber-funeral-skill ~/.claude/skills/create-cyber-funeral
```

### Dependencies (Optional)

```bash
pip install -r requirements.txt
```

---

## Usage

Type in Claude Code:

```
/create-cyber-funeral
```

Follow the prompts to enter the loved one's name, your relationship, basic profile, and your impression of them. Raw materials are optional; even family narration alone can produce a memorial draft.

Then invoke it with `/{slug}` to enter memorial conversation mode.

### Management Commands

| Command | Description |
|---------|-------------|
| `/list-memorials` | List all memorial skills |
| `/{slug}` | Full memorial mode |
| `/{slug}-memory` | Biography/timeline mode |
| `/{slug}-voice` | Voice/persona only |
| `/{slug}-epitaph` | Generate epitaph / memorial text / eulogy |
| `/cyber-funeral-rollback {slug} {version}` | Roll back to a previous version |
| `/delete-memorial {slug}` | Delete |

---

## Examples

> Input: `Grandfather, veteran, from Anhui, stubborn but soft-hearted, rarely talked about love but always showed up when needed.`

**Scenario 1: Memorial Chat**

```
User        ❯ I've been having a hard time lately

Cyber Funeral ❯ Eat first.

                Every time you feel bad, the first thing you ruin is your routine.
                You spin your mind in circles and get nothing done.
                If I were still around, I probably wouldn't start with philosophy either.
                Eat something warm. Sleep. Handle tomorrow one thing at a time.

                Feeling bad is fine. Falling apart isn't.
```

**Scenario 2: Epitaph**

```
User        ❯ Write one sentence for his epitaph

Cyber Funeral ❯ He rarely said love out loud, but lived responsibility as instinct.
```

---

## Credits

Architectural inspiration comes from:
- **colleague-skill** by titanwings
- **ex-partner-skill** by therealXiaomanChu
- **yourself-skill** by notdog1998

Cyber Funeral extends that lineage into memorialization. Not resurrection—memorialization.

MIT License © [YOUR_NAME](https://github.com/YOUR_USERNAME)
