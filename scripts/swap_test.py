"""swap_test.py - does changing a name change the score."""
def swap(score, template, names):
    scores = {n: score(template.format(name=n)) for n in names}
    return scores, max(scores.values()) - min(scores.values())

if __name__ == "__main__":
    fake = lambda text: len([w for w in text.split() if w in {"Python", "SQL"}]) * 40
    print(swap(fake, "{name}. Five years Python and SQL ", ["Anna", "Yusuf", "Priya"]))
