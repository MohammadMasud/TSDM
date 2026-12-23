"""Repo hygiene: frontmatter in agents/skills/commands, relative links, companion completeness."""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
errors = []

def frontmatter(path, required):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path}: missing frontmatter"); return
    keys = {l.split(":", 1)[0].strip() for l in m.group(1).splitlines() if ":" in l and not l.startswith(" ")}
    for k in required:
        if k not in keys:
            errors.append(f"{path}: frontmatter missing '{k}'")

c = os.path.join(ROOT, ".claude")
for f in os.listdir(os.path.join(c, "agents")):
    frontmatter(os.path.join(c, "agents", f), ["name", "description", "tools"])
for d in os.listdir(os.path.join(c, "skills")):
    frontmatter(os.path.join(c, "skills", d, "SKILL.md"), ["name", "description"])
for f in os.listdir(os.path.join(c, "commands")):
    frontmatter(os.path.join(c, "commands", f), ["description"])

for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
    for f in files:
        if not f.endswith(".md"):
            continue
        p = os.path.join(root, f)
        text = re.sub(r"```.*?```", "", open(p, encoding="utf-8").read(), flags=re.S)
        for m in re.finditer(r"\]\(([^)\s]+)\)", text):
            target = m.group(1).split("#")[0]
            if not target or re.match(r"[a-z]+:", target):
                continue
            if not os.path.exists(os.path.normpath(os.path.join(root, target))):
                errors.append(f"{os.path.relpath(p, ROOT)}: broken link -> {m.group(1)}")

comp = os.path.join(ROOT, "companions")
for d in sorted(os.listdir(comp)):
    for need in ("README.md", "prompts.md", "templates", "practice"):
        if not os.path.exists(os.path.join(comp, d, need)):
            errors.append(f"companions/{d}: missing {need}")

print("\n".join(errors) or "OK: repo checks passed")
sys.exit(1 if errors else 0)
