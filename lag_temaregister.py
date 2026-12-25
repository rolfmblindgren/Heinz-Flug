#!/usr/bin/env python3
"""Bygg temaregister.tex fra temaer.json og innleggene i Heinz-Flug.tex."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "Heinz-Flug.tex"
DATA = ROOT / "temaer.json"
OUT = ROOT / "temaregister.tex"

BLOCK = re.compile(
  r"\\begin\{Innleggsblokk\}\{(.*)\}\{(\d{2}\.\d{2}\.\d{4})\}\{https://"
)


def innlegg_fra_tex():
  tekst = TEX.read_text(encoding="utf-8")
  funnet = BLOCK.findall(tekst)
  if len(funnet) != 342:
    raise SystemExit(f"Fant {len(funnet)} innlegg, ventet 342")
  return [
    {"n": i, "tittel": tittel, "dato": dato}
    for i, (tittel, dato) in enumerate(funnet, start=1)
  ]


def linje(post):
  merke = f"innlegg:{post['n']:03d}"
  tekst = f"{post['tittel']} ({post['dato']})"
  return (
    f"\\temalinje{{{merke}}}{{{tekst}}}"
  )


def main():
  data = json.loads(DATA.read_text(encoding="utf-8"))
  poster = {p["n"]: p for p in innlegg_fra_tex()}
  kjente = {t["id"] for t in data["temaer"]}
  per_tema = {t["id"]: [] for t in data["temaer"]}

  for nokkel, temaer in data["innlegg"].items():
    n = int(nokkel)
    if n not in poster:
      raise SystemExit(f"Ukjent innlegg {n}")
    for tema in temaer:
      if tema not in kjente:
        raise SystemExit(f"Ukjent tema {tema} på innlegg {n}")
      per_tema[tema].append(n)

  linjer = [
    "% Generert av lag_temaregister.py. Ikke rediger for hånd.",
    "\\clearpage",
    "\\phantomsection",
    "\\section*{Temaregister}",
    "\\addcontentsline{toc}{section}{Temaregister}",
    "\\label{temaregister}",
    "",
    "Temaregisteret står etter innleggene. Hver overskrift er et tema.",
    "Under står de innleggene som hører til, med dato og side.",
    "Et innlegg kan stå under flere tema.",
    "Emnetittel eller signatur alene avgjør ikke plasseringen.",
    "Et sitat fra en Beatles-låt er ikke nok til at innlegget havner under Beatles.",
    "",
    "Logistikk er her kalt Reiser.",
    "Referanser til programmering er utvidet til Datamaskiner.",
    "Musikk, film og TV, og arbeid er tatt med fordi de går igjen i tekstene.",
    "Psykiatri er utvidet til å ta med sykehus, medisiner og annen behandling.",
    "",
  ]

  uten = [n for n in poster if str(n) not in data["innlegg"]]
  linjer.append(
    f"{len(data['innlegg'])} av {len(poster)} innlegg står under minst ett tema."
  )
  if uten:
    linjer.append(
      "Innlegg som ikke traff noen av temaene, står bare i innholdsfortegnelsen foran."
    )
  linjer.append("")

  for tema in data["temaer"]:
    nummer = sorted(set(per_tema[tema["id"]]))
    linjer.append("\\phantomsection")
    linjer.append(f"\\subsection*{{{tema['tittel']}}}")
    linjer.append("\\nopagebreak")
    linjer.append(
      f"\\addcontentsline{{toc}}{{subsection}}{{{tema['tittel']}}}"
    )
    linjer.append(f"\\label{{tema:{tema['id']}}}")
    linjer.append(f"{len(nummer)} innlegg.")
    linjer.append("")
    for n in nummer:
      linjer.append(linje(poster[n]))
    linjer.append("")

  OUT.write_text("\n".join(linjer) + "\n", encoding="utf-8")
  print(f"Skrev {OUT.name}: {len(data['innlegg'])} klassifiserte innlegg")
  for tema in data["temaer"]:
    print(f"  {tema['tittel']}: {len(set(per_tema[tema['id']]))}")


if __name__ == "__main__":
  main()


# Local Variables:
# mode: python
# End:
