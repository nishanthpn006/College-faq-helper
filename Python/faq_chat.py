from pathlib import Path
import re


STOP_WORDS = {
    "a", "an", "the", "is", "are", "am",
    "what", "when", "where", "who", "how",
    "do", "does", "can", "could",
    "i", "me", "my", "you", "your",
    "for", "to", "of", "in", "on", "about",
    "please", "tell", "give"
}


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


def words(text):
    all_words = re.findall(r"[a-z0-9]+", text.lower())

    return {
        word
        for word in all_words
        if word not in STOP_WORDS and len(word) > 1
    }


def find_answer(question, sections):
    question_words = words(question)
    best_section = None
    best_score = 0

    for section in sections:
        searchable_text = section["title"] + " " + section["text"]
        section_words = words(searchable_text)
        score = len(question_words & section_words)

        if score > best_score:
            best_score = score
            best_section = section

    if best_section is None:
        return None

    return best_section


faq_path = Path(__file__).resolve().parent.parent / "data" / "faq.md"
sections = read_faq(faq_path)

print("College FAQ Helper")
print("Ask a question, or type bye to stop.")

while True:
    question = input("\nYou: ").strip()

    if question.lower() == "bye":
        print("Bot: Goodbye!")
        break

    answer = find_answer(question, sections)

    if answer:
        print("Bot:", answer["text"])
        print("Source:", answer["title"])
    else:
        print("Bot: I do not know. Please contact the college office.")