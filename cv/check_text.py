"""Compte les données privées trouvées dans le texte d'un CV (termes lus dans .private-terms, jamais publié)."""
import pathlib, re, sys
text = sys.stdin.read()
terms = [r"\+33", r"\b0[1-79]([\s.-]?\d{2}){4}\b"]
f = pathlib.Path(__file__).parent.parent / ".private-terms"
if f.exists():
    terms += [t.strip() for t in f.read_text(encoding="utf-8").splitlines() if t.strip()]
print(sum(bool(re.search(t, text, re.I)) for t in terms))
