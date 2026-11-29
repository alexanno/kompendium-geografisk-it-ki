<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 19. Fra problemstilling til prosjektskisse

> **Kort sagt:**
> - Et godt prosjekt starter i et problem og en bruker, ikke i et verktøy. Skriv først hva som skal bli bedre, for hvem, og hvordan du vil se at det ble det.
> - En skisse har seks deler: problem, data, løsningsskisse, kompleksitet, risiko og alternativer. Hver del bruker kapitlene i dette kompendiet.
> - Skill det som er enkelt (kjente verktøy og standardmetoder) fra det som er vanskelig (datakvalitet, tilgang, drift, personvern, vurdering av KI-resultater).
> - Bygg en liten prototype av den risikable delen, med åpne eller syntetiske data. Den viser hva du faktisk vet.

Dette kapittelet samler kompendiet i en metode du kan bruke når du skal initiere, bestille eller følge opp et geografisk IT- eller KI-prosjekt. Du skal ikke gjennomføre prosjektet, bare vise hvordan det kan planlegges og hvor det er vanskelig.

## 19.1 Problem, brukere og behov

Beskriv problemstillingen slik at en som kan geografisk IT, men ikke kjenner virksomheten din, forstår den: Hvem er brukerne? Hva gjør de i dag? Hva er behovet, og hva er vanskelig? Forklar fagbegreper, aktører og data fra virksomheten, og bruk gjerne et konkret eksempel. Plasser problemet: er det *nærhet, tetthet eller dekning* (kapittel 12), *ruting* (kapittel 11), *visualisering* (kapittel 3), *dataforvaltning* (kapittel 6–8) eller en kombinasjon?

## 19.2 Data og datakilder

Gå gjennom spørsmålene i [kapittel 6.1](k06-datakvalitet-metadata-og-lisens.md) for hvert datasett: eier, lisens, ferskhet, nøyaktighet, dekning, koordinatsystem og format. Oppgi konkrete kilder ([kapittel 5](k05-datakilder.md)) og drøft hva som må *produseres* fordi det ikke finnes. Vurder om dataene kan deles med en KI-leverandør ([kapittel 18.5](k18-kritisk-vurdering-og-ansvar.md)).

## 19.3 Løsningsskisse

Lag en overordnet figur som viser hvordan teknologiene henger sammen: konseptskisse, arkitekturdiagram eller flytskisse. Velg mønster etter [kapittel 15.2](k15-arkitekturer-og-stack-valg.md) (frontend-only, API + database, 3-lags med kartserver, caching), og forklar valget i ett steg om gangen. Skisser hvor KI kommer inn: som verktøy som skriver kode og analyser ([kapittel 16](k16-ki-agenter-og-geografisk-it.md)), eller som en del av selve løsningen. Figurene er det sentrale i skissen, så kommenter hva som er viktig å tenke på i hvert steg.

## 19.4 Kompleksitet: hva er enkelt, hva er vanskelig?

| Ofte enkelt | Ofte vanskelig |
|---|---|
| Vise data på kart med et bakgrunnskart (kap. 3, 5, 9) | Få tilgang til og vedlikeholde riktige, ferske data (kap. 5, 6) |
| Standardoperasjoner: buffer, kobling, aggregering (kap. 10) | Velge og forsvare metode og parametere: terskel, avstandsmål, aggregeringsenhet (kap. 12.4) |
| Konvertere og lagre i åpne formater (kap. 7, 14) | Datakvalitet, ugyldige geometrier, koordinatsystem som stemmer (kap. 2, 6) |
| La en agent skrive første utkast til kode og spørringer (kap. 16–17) | Vurdere om resultatet er riktig, og hvem som står ansvarlig (kap. 18) |
| Prototype som én HTML-fil (kap. 15) | Drift, tilgangsstyring, personvern og skalering (kap. 8, 15) |

Begrunn vurderingene dine med teorien: *hvorfor* er det enkelt eller vanskelig akkurat her?

## 19.5 Risiko, begrensninger og omfang

| Risiko | Spørsmål | Se |
|---|---|---|
| Datakvalitet | Er dataene gode nok til formålet, og for hvem? | Kap. 6 |
| Personvern og sikkerhet | Kan posisjoner knyttes til personer? Hva avslører visualiseringen? | Kap. 1, 18 |
| KI-feil | Stille feil, hallusinering, utdatert kunnskap. Hvordan kontrolleres svaret? | Kap. 16, 18 |
| Avhengighet av andre | Hva skjer hvis en tjeneste går ned eller endrer vilkår? | Kap. 5, 15 |
| Kostnad og kompetanse | Hva koster drift og lisenser, og hvem kan vedlikeholde løsningen? | Kap. 13 |

Vurder hver risiko etter sannsynlighet, omfang og konsekvens. Si også hvilke begrensninger løsningen har og hvor stort prosjektet er (omfang: noen dager, uker eller måneder, og hvilke kompetanser som trengs).

## 19.6 Alternative løsninger

Beskriv minst ett alternativ og vurder fordeler og ulemper: ulike teknologivalg (åpen kildekode eller kommersiell plattform, [kapittel 13.5](k13-verktoylandskapet.md)), *bygge selv eller kjøpe*, *trinnvis eller samlet innføring*, og luftlinje mot vegnett i analysen. Den enkleste løsningen som oppfyller kravene vinner ([kapittel 15.3](k15-arkitekturer-og-stack-valg.md)).

## 19.7 Prototype og proof of concept

- Velg den delen som er mest risikabel eller mest lærerik, ikke nødvendigvis den enkleste.
- Bruk en KI-agent til å lage den, og beskriv hva prototypen viser, hva som er forenklet, og hva du måtte korrigere underveis.
- Bruk åpne eller syntetiske data. Ikke legg konfidensielle data eller personopplysninger i prototypen eller i KI-verktøy.
- Velg et format som viser prototypen best: notebook (for eksempel Colab), HTML-artifact, kart, video eller skjermbilder. Test at lenker virker for andre enn deg.

## 19.8 Fra skisse til kravspesifikasjon

Når skissen er på plass, kan den gjøres om til krav. En kort kravspesifikasjon har typisk disse delene:

| Del | Innhold |
|---|---|
| Mål og brukere | Hva skal bli bedre, for hvem, og hvordan måles det? |
| Funksjonelle krav | Hva skal løsningen gjøre? Spørsmål den skal kunne svare på, kartlag, analyser, eksport. |
| Data | Kilder, format, koordinatsystem, oppdateringsfrekvens, lisens og kvalitetskrav. |
| Kvalitet og validering | Hvordan avgjør vi at resultatet er riktig nok? Testdata, fasit, stikkprøver. |
| Arkitektur og drift | Mønster, hosting, tilgangsstyring, sikkerhetskopi, hvem drifter. |
| Personvern og KI | Hva sendes hvor? Hvilke KI-verktøy brukes, og hvordan dokumenteres bruken? |
| Avgrensning | Hva er *ikke* med? Trinn, omfang og beslutningspunkter. |

> **Oppgaver:** skriv en prosjektskisse for en problemstilling fra din egen virksomhet, se [vedlegg A, kapittel 19](vedlegg-a-oppgaver.md).

> **Kilder:** Kapittelet bygger på de øvrige kapitlene i kompendiet. Se særlig [6](k06-datakvalitet-metadata-og-lisens.md), [12](k12-naerhet-tetthet-og-dekning.md), [15](k15-arkitekturer-og-stack-valg.md) og [18](k18-kritisk-vurdering-og-ansvar.md).
