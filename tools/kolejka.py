"""Buduje tools/kolejka.tsv: kandydaci na nowe słowa, od najczęstszych.
Użycie: python3 kolejka.py de_50k.txt index.dic
  de_50k.txt: github.com/hermitdave/FrequencyWords (napisy OpenSubtitles, CC BY-SA 4.0)
  index.dic:  pakiet npm dictionary-de
Wymaga: pip install simplemma"""
import re, sys
from collections import Counter
from pathlib import Path
import simplemma
from nagraj import teksty

# imiona, nazwy i wulgaryzmy, które przechodzą przez słownik (lista do uzupełniania przy przeglądzie)
POMIN = set("""billy bill charles robert anna maria daniel martin marcel monroe franz london bush theresa ronald
miriam portland amsterdam atlanta neapel pentagon metropolis apache john jack george david michael peter paul frank
james tom joe mike sam max ben harry bob jim nick steve eric kevin scott ryan tony charlie henry richard thomas
sarah emma lucy alice jane mary lisa julia laura kate claire rachel linda susan amy grace jesse danny eddie johnny
jimmy frankie walter arthur louis simon adam alex andy chris dan dave ray roy lee jerry larry barry ted
new york paris chicago boston texas hollywood vegas manhattan brooklyn washington
ficken vögeln schwuchtel sperma scheißen sir sergeant scheiße scheiß arsch arschloch fotze hure nutte wichser schlampe""".split())

def haslo(w):
    p = w.split(", ")[0].split()
    if p[0] in ("der", "die", "das", "sich") and len(p) > 1:
        p = p[1:]
    return p[-1].lower()

freq_file, dic_file = sys.argv[1], sys.argv[2]
root = Path(__file__).resolve().parent.parent
mamy = {haslo(w) for w, _ in teksty((root / "index.html").read_text(encoding="utf-8")).values()}
mamy |= {simplemma.lemmatize(w, lang="de").lower() for w in mamy}
slownik = {}
for line in Path(dic_file).read_text(encoding="utf-8").split("\n")[1:]:
    w = line.split("/")[0].strip()
    if w:
        slownik.setdefault(w.lower(), set()).add(w)
licznik = Counter()
for line in Path(freq_file).read_text(encoding="utf-8").splitlines():
    w, n = line.split()
    if len(w) > 1 and re.fullmatch("[a-zäöüß]+", w):
        licznik[simplemma.lemmatize(w, lang="de").lower()] += int(n)
kandydaci = [k for k, _ in licznik.most_common() if k in slownik and k not in mamy and k not in POMIN][:6000]
out = ["nr\tsłowo\twystąpienia"]
out += [f"{i}\t{' / '.join(sorted(slownik[k]))}\t{licznik[k]}" for i, k in enumerate(kandydaci, 1)]
(root / "tools" / "kolejka.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(kandydaci), "kandydatów, pominięto słów już w aplikacji:", len(mamy))
