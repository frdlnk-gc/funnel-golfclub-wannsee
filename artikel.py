# Nach jedem build.py ausführen: Artikel für „Golf- und Land-Club Berlin-Wannsee e.V.“ (der Club)
import pathlib
p = pathlib.Path(__file__).with_name("index.html")
t = p.read_text()
F = "Golf- und Land-Club Berlin-Wannsee e.V."
for a, b in [
    (f"bei {F} in", f"beim {F} in"),
    (f'"h1-sub">bei {F}', f'"h1-sub">beim {F}'),
    (f"Das bietet dir {F}", f"Das bietet dir der {F}"),
    (f"Einblicke bei {F}", f"Einblicke beim {F}"),
    (f">Über {F}", f">Über den {F}"),
    (f"</span>{F} meldet", f"</span>Der {F} meldet"),
    (f"damit {F} dir", f"damit der {F} dir"),
    (f"<p>{F} hat jetzt", f"<p>Der {F} hat jetzt"),
    (f"direkt an {F}.", f"direkt an den {F}."),
    (f"Möchtest du {F}", f"Möchtest du dem {F}"),
]:
    n = t.count(a)
    if not n: print("nicht gefunden:", a[:50]); continue
    t = t.replace(a, b)
p.write_text(t)
print("ok")
