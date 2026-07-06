# 🏡 Home

Welcome to my personal wiki — a digital garden of notes at various stages of ripeness, kept with the *garage door up* ([Andy Matuschak](https://notes.andymatuschak.org/Work_with_the_garage_door_up)). Content is unrefined and may contain errors.

> Browse by theme below, use the sidebar, or full-text search in your editor.

---

## 🗂️ About this repo

This repository is **two tools sharing one knowledge base**:

| Layer | Tool | Role |
| ----- | ---- | ---- |
| **Notes** | this Git repo — a GitHub **Wiki** | *understanding*: full explanations, context, `[[wikilinks]]`, images |
| **Flashcards** | **Anki** (deck `Big-Fat-Deck`) | *recall*: one atomic fact per card, reviewed with spaced repetition |

The notes are the **source of truth**; flashcards are derived from them. Both are
plain Markdown / plain data, so nothing is locked into a proprietary app.

### How it's edited & published

- **Written in Neovim** with [telekasten.nvim](https://github.com/renerocksai/telekasten.nvim)
  (flat vault, human-readable filenames, `#tags`, `[[wikilinks]]`). Fuzzy-find with
  `<leader>z`, browse tags with `<leader>zt`.
- **Published as a GitHub Wiki** — so every file must stay Wiki-compatible:
  `[[wikilinks]]`, `_Sidebar.md`, `_Footer.md`, `Home.md`, no folder-per-note.
- `Home.md` (this page) and `_Sidebar.md` are the curated maps of content.

### Wiki ⇄ Anki linking

Notes that have flashcards are wired to the deck **both ways**:

- **On the note** (top of the file): a marker line —
  `> 📇 **Anki** · Big-Fat-Deck · #Network` — plus the matching `#tag`.
- **On the card**: a hierarchical tag `wiki::<note-slug>` (e.g. `wiki::sql-injection`).

So you can pivot in either direction:

- *Card → note*: read the `wiki::…` tag, open that note in the wiki.
- *Note → cards*: in Anki search `tag:wiki::ip`, or list all wiki-sourced cards
  with `tag:wiki::*`.
- The `#tags` (`#Network`, `#Cybersecurity`, `#Machine-Learning`, `#CLI`, …) use the
  **same vocabulary** as the Anki tags, so both systems browse alike.

### Adding flashcards while you write

Anki must be **open** (the [AnkiConnect](https://ankiweb.net/shared/info/2055492159)
add-on serves an API on `:8765`). Then use the helper script — it dedupes against
the deck and can stamp the note for you:

```sh
# add a Basic card sourced from the ip.md note (auto-tags wiki::ip) and stamp the note
./scripts/anki_add.py -f "What is an IP address?" \
    -b "Four octets identifying a host on a network." -t Network -s ip --mark

# cloze card
./scripts/anki_add.py --cloze -f "CVSS High = {{c1::7.0-8.9}}" -t Cybersecurity -s "Common Vulnerability Scoring System"

# interactive (prompts for each field)
./scripts/anki_add.py -s ip -t Network

# list cards already sourced from a note
./scripts/anki_add.py --list ip
```

**From Neovim** (even faster): put the fact on a line as `Front :: Back`, then press
`<leader>za` — on the current line (normal mode) or a visual selection. It auto-fills
the source note from the filename, prompts for tags, and adds the card (cloze is
auto-detected from `{{c1::…}}`).

Which notes deserve cards? Short, atomic **facts/definitions/commands** you want to
*recall* (CLI flags, protocol/port facts, security definitions). Verbose reference
material (recipes, essays, how-to guides) stays as notes only.

### Reviewing

Just open Anki and study `Big-Fat-Deck` as usual. To drill one topic, filter by tag
(e.g. `tag:Network` or `tag:wiki::*` for everything sourced from this wiki).

---

> Browse the notes by theme below.

## 🍳 Recipes & Food

- [[Amendes grillées]]
- [[Beurre de cacahuètes]]
- [[boulgour]]
- [[Brocoli au four]]
- [[Burrito de champignons et kale]]
- [[Couscous de légumes]]
- [[Crême Chantilly]]
- [[crêpes]]
- [[cucumber-salad]]
- [[Cuisson d'aliments]]
- [[Damn good cookies]]
- [[Granola]]
- [[green-bean-salad]]
- [[Gronola bars]]
- [[guacamole]]
- [[Hachis parmentier]]
- [[haricots-blancs]]
- [[Korean Chickpeas, Carrots & Potatoes]]
- [[levain]]
- [[marrons]]
- [[Noix de Saint-Jacques]]
- [[oven-potatoes]]
- [[Overnight Oats]]
- [[Pain au Levain]]
- [[Pain Brioché 🍞]]
- [[Pain Complet]]
- [[Pain d’épeautre]]
- [[Pancakes]]
- [[panettone]]
- [[Parsnip]]
- [[pate-tartiner-choco-pruneaux]]
- [[pizza]]
- [[Poivrons au four]]
- [[Pommes de terre au four]]
- [[popcorn]]
- [[Pot au feu]]
- [[Pâtes aux brocoli]]
- [[Pâtes aux pistaches]]
- [[Quinoa]]
- [[Really Quick Broccoli Pasta]]
- [[recette.country-style-barbecue-chicken]]
- [[recette.flan-libanais]]
- [[recette.honey-mustard-dressing]]
- [[recette.perle-couscous]]
- [[Risotto]]
- [[roast-chicken]]
- [[Soupe de butternut]]
- [[Soupe pommes de terre et poireaux]]
- [[Southwersten quinoa style]]
- [[Steel cut oats]]
- [[Vegan baked beans]]
- [[vegan-pulled-pork]]
- [[Velouté de patate douce et beurre de cacahuètes]]
- [[Yaki Udon (Stir Fried Udon Noodles)]]

## 🌐 Networking

- [[arp]]
- [[Domain Name System (DNS)]]
- [[Dynamic Host Configuration Protocol]]
- [[File Transfer Protocol (FTP)]]
- [[frames]]
- [[http]]
- [[hub]]
- [[Internet]]
- [[Internet Architecture]]
- [[ip]]
- [[mac]]
- [[name-based-virtual-hosting]]
- [[nat]]
- [[netstat]]
- [[Network]]
- [[nginx]]
- [[nic]]
- [[nslookup]]
- [[openvpn]]
- [[OSI-Model]]
- [[packets]]
- [[ping]]
- [[port]]
- [[protocol]]
- [[rdp]]
- [[router]]
- [[smtp]]
- [[snmp]]
- [[subnetting]]
- [[switch]]
- [[tcp-ip-model]]
- [[telnet]]
- [[topology]]
- [[transmission]]
- [[Transmission Control Protocol]]
- [[udp]]
- [[vpn]]
- [[winrm]]
- [[Wireless Networks]]
- [[world-wide-web]]
- [[xfreerdp]]

## 🔐 Security & Pentesting

- [[0din]]
- [[Active-Directory]]
- [[advanced-persistent-threat-apt]]
- [[authentification]]
- [[brute-force]]
- [[Cheat Sheet]]
- [[Common Vulnerability Scoring System]]
- [[cookies]]
- [[cryptography]]
- [[ddos]]
- [[enumeration]]
- [[firewalls]]
- [[gobuster]]
- [[IDS]]
- [[infosec]]
- [[insider-threats]]
- [[local-file-inclusion]]
- [[metasploit-framework]]
- [[netcat]]
- [[nmap]]
- [[ntlm]]
- [[OSINT]]
- [[public-exploits]]
- [[ransomware]]
- [[remote-file-inclusion]]
- [[responder]]
- [[sandboxing]]
- [[script]]
- [[searchsploit]]
- [[seclists]]
- [[sherlock]]
- [[smb]]
- [[social-engineering]]
- [[sql-injection]]
- [[ssh]]
- [[threat-intelligence]]
- [[Windows-Domain]]
- [[wordlist]]
- [[📑 Glossaire]]
- [[🧑🏻‍💻 Penetration Testing]]

## 🐧 Linux & CLI

- [[advanced-packaging-toolkit-apt]]
- [[cd]]
- [[command-prompt]]
- [[df]]
- [[dir]]
- [[file-descriptors]]
- [[find]]
- [[help]]
- [[history]]
- [[homebrew]]
- [[hostname]]
- [[id]]
- [[ifconfig]]
- [[ipconfig]]
- [[jobs]]
- [[kernel]]
- [[linux]]
- [[locate]]
- [[ls]]
- [[lsblk]]
- [[lsof]]
- [[lspci]]
- [[lsusb]]
- [[ohmyzsh]]
- [[ps]]
- [[rsync]]
- [[shell]]
- [[ss]]
- [[su]]
- [[systeminfo]]
- [[touch]]
- [[type]]
- [[uname]]
- [[wc]]
- [[which]]
- [[who]]
- [[whoami]]
- [[Windows]]

## 🤖 AI & Machine Learning

- [[AI Layer Cake]]
- [[ai-space]]
- [[ai-system-architecture]]
- [[Computing Machinery and Intelligence]]
- [[hg-transformers]]
- [[kaggle]]
- [[llm-jailbreak]]
- [[Loss Function]]
- [[On the Measure of Intelligence]]
- [[Splitting data set]]
- [[thm-ai-security]]
- [[transformers]]

## 💻 Software & Dev Tools

- [[appimage]]
- [[aws]]
- [[blockchain]]
- [[closeread]]
- [[cloud]]
- [[Computer Science]]
- [[containers]]
- [[data-representation]]
- [[database]]
- [[devcontainer]]
- [[django]]
- [[docker]]
- [[ecosystem]]
- [[git]]
- [[hypervisor]]
- [[logseq]]
- [[markdown]]
- [[mongodb]]
- [[mysql]]
- [[Nextpad++]]
- [[obsidian]]
- [[open-source-software-industry]]
- [[OSS Licenses]]
- [[php]]
- [[quarto]]
- [[redis]]
- [[shinylive]]
- [[SWE]]
- [[Text-Editing]]
- [[uefi]]
- [[virtual-machine]]
- [[Virtualisation]]
- [[vps]]
- [[Zed]]

## 📚 Reading & Ideas

- [[autobiographie]]
- [[BD]]
- [[books]]
- [[Conjugaison]]
- [[Daring Fireball Electron and the Decline of Native Apps]]
- [[dire-na-pas-pas-dire]]
- [[La vérité sur l’affaire Harry Quebert]]
- [[Learning]]
- [[Liste des livres]]
- [[Online Presence]]
- [[Play the game]]
- [[Thoughts on OpenAI acquiring Astral and uvruffty]]
- [[“Prototyping turned into an excuse for not thinking” – Unsung]]
- [[🧠 Lifelong Leaner]]

## 🌱 Life & Society

- [[Crassula]]
- [[crossfit]]
- [[information]]
- [[Libra]]
- [[Society-&-Citizen]]
- [[trek_gravel]]
- [[Tricia]]
- [[Tricia Gourmandise]]
- [[UX-Enshitification]]

## 🗒️ Blog-post Drafts

- [[breathtaking-view]]
- [[like-glove]]
- [[low-logic]]
- [[multilanguage]]
- [[sec0]]
- [[spatial-navigation]]
