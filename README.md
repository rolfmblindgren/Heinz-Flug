# Heinz Flug – Usenet-innlegg

Samlingen har 342 Usenet-innlegg fra 1996–2001, satt med XeLaTeX.
Først kommer forsiden og kolofonen, deretter innholdsfortegnelsen.
Etter innleggene står etterordet «Frustrasjonens former» og et temaregister. Hver overskrift er et tema,
og under står de innleggene som hører til. Et innlegg kan stå flere steder.

Forsiden har plass til en illustrasjon. Legg den inn som `forside.pdf`
eller `forside.png` i denne mappen, så tar kompileringen den med.
Uten fila står tittelen øverst, og feltet under er tomt.

Kolofonen sier at innholdet er public domain, at utvalget er ved
Rolf Lindgren, og at ansvarlig utgiver er Grendel evidensbasert
psykologi AS. Nederst står en kort note om XeLaTeX og fontene.

## Kompilering

Kjør `xelatex Heinz-Flug.tex` tre ganger fra denne mappen.
To omganger er ikke nok: innholdsfortegnelsen vokser, og sidetallene
i både den og temaregisteret blir stående feil.

Courier Prime Regular følger med. Flug Han følger også med og dekker
米 og 隐. Fonten er et omdøpt, statisk delsett av Noto Sans Mono CJK SC
under SIL Open Font License.

Den ferdige PDF-en bruker Sabon LT Std i overskrifter og registre.
Sabon følger ikke med. Kjør tre ganger med stien til dine fontfiler.
Den avsluttende skråstreken er nødvendig.

    xelatex '\def\SabonPath{/sti/til/fonter/}\input{Heinz-Flug.tex}'

Uten Sabon bruker dokumentet Latin Modern Roman. Innleggene står i
Courier Prime med åtte tegn per tabulatorstopp.

`temaer.json` sier hvilke innlegg som hører til hvilke tema.
`lag_temaregister.py` skriver `temaregister.tex` på nytt når den fila endres.

## Sideskift

Innlegg som får plass på én side, holdes samlet med emnetittel og dato.
Lengre innlegg starter på en ny side. Første og siste linje i
verbatimblokken holdes sammen med nabolinjen ved et sideskift.

## Coda

The corpus ends, and then the themes are set in rows,  
and under each, the titles stand with date and page.  
One text may stand beneath more headings than it shows,  
and rus and language share the page the titles gave.  


<!--
Local Variables:
mode: markdown
End:
-->
