#!/usr/bin/env python3
"""
anki_add.py — add Anki flashcards to Big-Fat-Deck while writing wiki notes.

Requires: Anki desktop running with the AnkiConnect add-on (listens on :8765).

Examples
--------
# One card, tagged Network, sourced from the ip.md note (adds tag wiki::ip):
  ./scripts/anki_add.py -f "What is an IP address?" \
      -b "Four octets identifying a host on a network." -t Network -s ip

# Cloze card:
  ./scripts/anki_add.py --cloze -f "CVSS High = {{c1::7.0-8.9}}" -t Cybersecurity -s "Common Vulnerability Scoring System"

# Also stamp the source note with a "📇 Anki" marker:
  ./scripts/anki_add.py -f "..." -b "..." -t CLI -s ls --mark

# Interactive (prompts for each field):
  ./scripts/anki_add.py -s ip -t Network

# Show every card already sourced from a note:
  ./scripts/anki_add.py --list ip
"""
import argparse, json, re, sys, urllib.request, urllib.error, os

ANKI_URL   = os.environ.get("ANKICONNECT_URL", "http://127.0.0.1:8765")
DECK       = os.environ.get("ANKI_DECK", "Big-Fat-Deck")
WIKI_DIR   = os.environ.get("WIKI_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MARKER_TAG_DEFAULT = "#Note"


def call(action, **params):
    payload = json.dumps({"action": action, "version": 6, "params": params}).encode()
    try:
        r = urllib.request.urlopen(urllib.request.Request(ANKI_URL, payload), timeout=5)
    except urllib.error.URLError:
        sys.exit("✗ Cannot reach AnkiConnect at %s — is Anki open?" % ANKI_URL)
    res = json.load(r)
    if res.get("error"):
        sys.exit("✗ AnkiConnect error: %s" % res["error"])
    return res["result"]


def slug(s):
    s = s.lower().replace("(", "").replace(")", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def stamp_note(source, cat_tag):
    """Insert a '📇 Anki' marker at the top of the source note (below frontmatter/H1)."""
    path = os.path.join(WIKI_DIR, source + ".md")
    if not os.path.exists(path):
        print("  (note %s not found, skipping --mark)" % path); return
    txt = open(path, encoding="utf-8").read()
    if "📇 **Anki**" in txt:
        print("  (marker already present)"); return
    marker = "> 📇 **Anki** · %s · %s\n" % (DECK, cat_tag)
    m = re.match(r"^(---\n.*?\n---\n)", txt, re.S)     # yaml frontmatter
    if m:
        i = m.end(); new = txt[:i] + "\n" + marker + "\n" + txt[i:].lstrip("\n")
    elif txt.startswith("# "):
        nl = txt.index("\n") + 1
        new = txt[:nl] + "\n" + marker + "\n" + txt[nl:].lstrip("\n")
    else:
        new = marker + "\n" + txt.lstrip("\n")
    open(path, "w", encoding="utf-8").write(new)
    print("  ✎ stamped %s" % path)


def prompt(label, default=""):
    try:
        v = input("%s%s: " % (label, (" [%s]" % default) if default else ""))
    except EOFError:
        v = ""
    return v.strip() or default


def main():
    ap = argparse.ArgumentParser(description="Add Anki cards via AnkiConnect.")
    ap.add_argument("-f", "--front", help="Front field (or cloze text with --cloze)")
    ap.add_argument("-b", "--back",  default="", help="Back field")
    ap.add_argument("-t", "--tag",   action="append", default=[],
                    help="category tag(s), e.g. -t Network -t Tools")
    ap.add_argument("-s", "--source", help="source note name -> adds tag wiki::<slug>")
    ap.add_argument("--cloze", action="store_true", help="use the Cloze note type")
    ap.add_argument("--mark",  action="store_true", help="stamp the source note with a 📇 marker")
    ap.add_argument("--deck",  default=DECK)
    ap.add_argument("--list",  metavar="NOTE", help="list cards already sourced from NOTE and exit")
    args = ap.parse_args()

    call("version")  # connectivity check

    if args.list is not None:
        ids = call("findNotes", query="tag:wiki::%s" % slug(args.list))
        for n in call("notesInfo", notes=ids):
            front = re.sub("<[^>]+>", "", list(n["fields"].values())[0]["value"])
            print("  •", front[:80])
        print("(%d card(s) tagged wiki::%s)" % (len(ids), slug(args.list)))
        return

    front = args.front or prompt("Front")
    if not front:
        sys.exit("✗ Front is required.")
    back = args.back if args.front else prompt("Back")
    tags = list(args.tag) or [t for t in prompt("Tags (space-sep)").split() if t]
    source = args.source or prompt("Source note (optional)")

    if source:
        tags.append("wiki::" + slug(source))
    model  = "Cloze" if args.cloze else "Basic"
    fields = {"Text": front, "Back Extra": back} if args.cloze else {"Front": front, "Back": back}
    note = {"deckName": args.deck, "modelName": model, "fields": fields,
            "tags": tags, "options": {"allowDuplicate": False, "duplicateScope": "deck"}}

    if not call("canAddNotes", notes=[note])[0]:
        sys.exit("✗ Duplicate — a card with this front already exists in %s." % args.deck)

    nid = call("addNotes", notes=[note])[0]
    print("✓ added card %s  [%s]  tags: %s" % (nid, model, " ".join(tags) or "—"))

    if args.mark and source:
        cat = next((t for t in tags if not t.startswith("wiki::")), MARKER_TAG_DEFAULT)
        stamp_note(source, "#" + cat)


if __name__ == "__main__":
    main()
