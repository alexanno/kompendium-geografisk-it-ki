<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 18. Kritisk vurdering og ansvar

> **Kort sagt:**
> - En agent leverer en ferdig analyse med kart på minutter. Det gjør det vanskeligere, ikke lettere, å oppdage når den er feil.
> - Feilene endrer seg med hver ny modell. Det som varer, er fagkunnskapen og vanen med å stille spørsmål, ikke en sjekkliste.
> - Tre vaner: gjør deg opp en mening først, spør hvordan det kunne vært feil, og se det fra en annens ståsted.
> - Agenten tar ikke ansvar. Du må kunne si hva KI gjorde, og hva du selv vurderte.

## 18.1 Dømmekraft i stedet for oppskrift

Feilene endrer seg med hver ny modell og hvert nytt verktøy. En sjekkliste fanger gårsdagens feil. Det som varer, er fagkunnskapen (koordinatsystem, operasjoner, data) og vanen med å stille spørsmål. Det farligste resultatet er det som ser profesjonelt ut og bekrefter det du trodde fra før.

## 18.2 Tre vaner

1. **Gjør deg opp en mening før du ser svaret.** Hvor mange bygg tror du ligger mer enn 5 km fra en brannstasjon? Et grovt anslag gjør at du reagerer når svaret er 10 ganger for stort.
2. **Spør hvordan det kunne vært feil.** Tenk deg at analysen viste seg å være feil om et halvt år. Hva var mest sannsynlig årsak: dataene, metoden, koden eller spørsmålet?
3. **Se det fra en annens ståsted.** Hva ville brannsjefen, en innbygger i distriktet eller en kollega som ikke liker konklusjonen, spurt om?

## 18.3 Hvor skjevheter kommer fra

| Kilde | Eksempel |
|---|---|
| Data | Ujevn dekning, og hvem som er registrert |
| Modell | Kjenner Oslo bedre enn Bykle, og bekrefter gjerne det du antyder (se «samme spørsmål, ulike steder» i vedlegg A) |
| Metode | Aggregeringsenhet, terskler og luftlinje |
| Oss selv | Vi stoler for mye på maskinen |

Se [Haklay (2010)](https://doi.org/10.1068/b35097) om kvaliteten på frivillig innsamlet geografisk informasjon, [Manvi mfl. (2024)](https://arxiv.org/abs/2402.02680) om geografiske skjevheter i språkmodeller og [Parasuraman og Manzey (2010)](https://doi.org/10.1177/0018720810376055) om overdreven tillit til automatisering.

## 18.4 La verktøyene trene deg, ikke erstatte deg

Skills som grill-me, interview-me og discernment-nudge er laget for å få deg til å tenke, ikke for å tenke for deg. Be agenten forklare *hvorfor*, ikke bare hva. Hvis du ikke kan forklare analysen til en kollega, er du ikke ferdig. Risikoen ved å slutte å øve er at ferdighetene som trengs for å vurdere svaret, er de samme som agenten tar over.

## 18.5 Når passer KI, og når passer det ikke?

| Passer | Passer dårlig |
|---|---|
| Du kan vurdere svaret selv | Du ikke kan vurdere svaret |
| Arbeidet er repetitivt | Feil rammer enkeltpersoner |
| Utkast og utforsking | Dataene ikke kan deles med leverandøren |

## 18.6 Ansvar og åpenhet

Agenten tar ikke ansvar. Hvem signerer analysen? I en rapport bør det stå hvilke verktøy som er brukt, hva KI gjorde, hva du vurderte selv, og hvordan du gjorde det. Rammer å kjenne til: [EUs KI-forordning](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) (risikonivåer), personvern for lokasjonsdata ([Datatilsynet](https://www.datatilsynet.no/personvern-pa-ulike-omrader/kunstig-intelligens-og-personvern/)), [Digdirs veiledning for ansvarlig bruk av KI](https://www.digdir.no/kunstig-intelligens/ansvarlig-bruk-av-ki/4633) og virksomhetens egne retningslinjer.

Dette kompendiet følger samme prinsipp. Det er skrevet av KI og menneske i fellesskap: Claude (Anthropic, brukt gjennom Claude Code) har skrevet utkast til tekst og struktur, eksempler og kode, og har revidert og kvalitetssikret innholdet. Alexander S. Nossum har bestemt innhold, struktur og kilder, gitt tilbakemeldinger underveis og er faglig ansvarlig. De syntetiske datasettene i [eksempeldata](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) er generert med kode. Datasettene i oppgavene er hentet fra åpne kilder (Geonorge, SSB, Overture Maps og kommunegrenser fra et åpent GitHub-prosjekt) og er ikke laget eller endret av KI. Skriptet i oppgave A.18.1 er laget med vilje for øvelsen. Faglig ansvar ligger hos Alexander, men KI-generert tekst og kode kan inneholde feil som ser riktige ut. Ser du noe som ikke stemmer, si fra.

> **Oppgaver:** «finn feilen», «samme spørsmål, ulike steder» og beskrivelse av KI-bruk i en rapport står i [vedlegg A, kapittel 18](vedlegg-a-oppgaver.md).

> **Kilder:** [Digdir: veiledning for ansvarlig bruk av KI](https://www.digdir.no/kunstig-intelligens/ansvarlig-bruk-av-ki/4633); [Datatilsynet: kunstig intelligens og personvern](https://www.datatilsynet.no/personvern-pa-ulike-omrader/kunstig-intelligens-og-personvern/); Haklay, M. (2010): *How good is volunteered geographical information? A comparative study of OpenStreetMap and Ordnance Survey datasets*, Environment and Planning B 37(4); Manvi, R. mfl. (2024): *Large Language Models are Geographically Biased*; Parasuraman, R. og Manzey, D. (2010): *Complacency and bias in human use of automation: An attentional integration*, Human Factors 52(3).
