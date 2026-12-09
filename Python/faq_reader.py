from pathlib import Path


def read_faq(path):
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })
        elif sections and line.strip():
            old_text = sections[-1]["text"]
            sections[-1]["text"] = (old_text + " " + line).strip()

    return sections


sections = read_faq("data/faq.md")

for number, section in enumerate(sections, start=1):
    print(number, section["title"])

print()
for number, section in enumerate(sections, start=1):
    print(number, section["title"])
    print("Answer:", section["text"])
    print()