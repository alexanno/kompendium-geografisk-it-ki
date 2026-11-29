<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 12. Nærhet, tetthet og dekning

> **Kort sagt:**
> - Tre analysetyper svarer på de fleste «hvor»-spørsmål: hvor langt er det til nærmeste (nærhet), hvor er det mest av noe (tetthet og klynger), og hvor mange nås av en tjeneste (dekning).
> - Analysene er enkle å kjøre, særlig med en agent, men svaret styres av valg som ofte tas uten at noen merker det: avstandsmål, terskel, aggregeringsenhet og hvem som telles.
> - Metoden og parameterne må følge med kartet. Vis alltid antall per areal eller per innbygger, ikke bare antall.
> - Sjekk metoden, ikke bare svaret: samme tall kan komme fra feil metode.

## 12.1 Nærhet

Nærhet handler om avstand til nærmeste, eller om noe ligger innenfor en terskel. Avstanden kan være luftlinje, avstand langs vegnett eller reisetid, og forskjellen kan være stor i en fjordkommune. Operasjonene er beskrevet i [kapittel 10](k10-geografiske-operasjoner.md), og nettverksberegning i [kapittel 11](k11-ruteberegning-og-nettverksanalyse.md).

| Avstandsmål | Verktøy |
|---|---|
| Luftlinje | `sjoin_nearest` i geopandas; `ST_DWithin` i PostGIS og DuckDB; `<->` i PostGIS (i DuckDB: `ORDER BY ST_Distance(…) LIMIT k`); `NearestNeighbors` (kNN, «de k nærmeste naboene») i scikit-learn |
| Vegnett og reisetid | osmnx og r5py i Python; OpenRouteService (se [kapittel 11](k11-ruteberegning-og-nettverksanalyse.md)) |

«Raskeste vei» er mer enn a-til-b. En rutemotor bygger en graf av vegnettet ([kapittel 11](k11-ruteberegning-og-nettverksanalyse.md)), og samme graf kan brukes til å regne ut avstand fra ett punkt til alle andre, eller hvilke områder som nås innen en gitt tid. Byer og regioner kan kjøres lokalt med vanlige grafer og algoritmer. Store land og kontinenter krever mer avanserte datastrukturer og tilpassede algoritmer.

## 12.2 Tetthet og klynger

Tetthet viser hvor det er mest av noe. Klynger viser hvor ting ligger i grupper. Tetthet kan telles på fire måter:

- per **sone** (grunnkrets, kommune),
- per **rute** (SSB 250 m),
- per **heksagon** (H3),
- glattes med **kernel density estimation (KDE)**, der du velger bandwidth.

**Klyngeanalyse** er en familie av metoder som grupperer objekter etter likhet eller nærhet. Algoritmene er effektive, og de kan gruppere etter avstand eller etter egenskaper. Resultatet avhenger av parametrene og, for k-means, av tilfeldige startpunkter.

| Metode | Hvordan | Du må velge |
|---|---|---|
| DBSCAN | Grupperer etter tetthet, finner klynger i vilkårlig form og markerer enkeltpunkter som støy | `eps` (maks avstand mellom naboer) og minste antall punkter |
| K-means | Deler punktene i et gitt antall grupper | Antall klynger på forhånd |

DBSCAN finner grupper av punkter uten at du må velge soner eller ruter. Samme data gir likevel ulike kart med ulik cellestørrelse, bandwidth eller `eps`. **Normaliser:** vis antall per areal eller per innbygger, aldri bare antall. Og husk at `eps` må regnes i meter (projisert CRS), ikke i grader.

> *[Figur utelatt i tekstutgaven]* **Figur 19.** Samme punkter (serveringssteder fra OpenStreetMap i Kristiansand), tre tetthetskart: antall per 250 m-rute, per 500 m-rute og KDE med bandwidth 150 m. Rutenettet gir blokker som avhenger av cellestørrelse og hvor rutenettet starter. KDE glatter ut grensene, men krever et valg av bandwidth. Fra notebooken «klyngeanalyse». Figuren viser: Tre kart over serveringssteder i Kristiansand: antall per 250 m-rute, per 500 m-rute og kernel density med bandwidth 150 m.

### DBSCAN steg for steg

1. **Kjernepunkt:** har minst `min_samples` punkter (inkludert seg selv) innen avstanden `eps`.
2. **Klynge:** kjernepunkter som ligger innen `eps` av hverandre henger sammen. Kjeder av kjernepunkter gir klynger i vilkårlig form.
3. **Randpunkt:** er ikke kjernepunkt selv, men ligger innen `eps` av ett. Tilhører klyngen.
4. **Støy:** alle andre. Får etikett −1 i scikit-learn og `NULL` i PostGIS (`ST_ClusterDBSCAN`).

Å velge `eps` er ofte det vanskeligste. En tommelfingerregel: velg `min_samples` ut fra hva som er «en gruppe» i problemet ditt, sorter avstanden til nabo nr. `min_samples` for alle punkter (et *k-distance-plott*), og velg `eps` der kurven knekker. Knekken er ofte tvetydig, så se alltid på kartet og forklar valget. Små `eps` gir mange små klynger og mye støy, store `eps` slår alt sammen til én klynge.

> *[Figur utelatt i tekstutgaven]* **Figur 20.** DBSCAN på samme data med tre innstillinger: `eps` = 75 m (7 klynger, 32 støypunkter), 150 m (3 klynger, 29 støy) og 300 m (2 klynger, 16 støy). Grå punkter er støy. Parametrene må følge med kartet. Fra «klyngeanalyse». Figuren viser: Tre kart med DBSCAN-klynger for eps 75, 150 og 300 meter.

**K-means** er kontrasten: du velger antall klynger *k* på forhånd, og alle punkter havner i en klynge (ingen støy), gjerne runde og jevnt store. Det passer for «del opp i k distrikter», mens DBSCAN passer for «finn de tette områdene». Ikke bland sammen *k* i k-means med *k* i kNN. I PostGIS finnes også `ST_ClusterKMeans` og `ST_ClusterWithin` (alt som henger sammen innen en avstand). Sjekk at `minpoints` teller punktet selv på samme måte som `min_samples` i din versjon.

> **Demo/eksempel:** Notebooken [klyngeanalyse](https://github.com/alexanno/IS930-forelesningsdev/tree/main/klyngeanalyse) viser kNN, rutetelling, KDE, DBSCAN (med k-distance-plott) og k-means på serveringssteder i Kristiansand, med PostGIS-ekvivalenter som kodeblokker. Kjøres med `uv run`.

## 12.3 Dekning

Dekning handler om hvor stor andel av befolkningen eller arealet som nås av en tjeneste. Serviceområder og isokroner (område som nås på en gitt kjøretid) kombineres med befolkning på rutenett. Terskelen du velger (5, 10 eller 15 minutter) avgjør svaret. **Lokaliseringsanalyse** går ett steg videre: hvor bør neste enhet ligge for å øke dekningen mest?

Husk at SSBs rutenett for befolkning (250 m) bare har med bebodde ruter. Ruter uten innbyggere finnes ikke i filen, og det må du ta hensyn til når du regner areal, tetthet eller andeler.

## 12.4 Valgene som styrer svaret

Disse valgene gjelder for alle tre analysetypene, og de er det en kritisk leser (eller en agent) må spørre om:

| Valg | Eksempler |
|---|---|
| Avstandsmål | Luftlinje, veg eller reisetid |
| Terskel | 5 eller 10 km; 10 eller 20 minutter |
| Aggregeringsenhet | Sone, rute, heksagon eller kontinuerlig flate |
| Hvem som telles | Befolkning på bosted teller ikke hytteturister og pendlere |
| Datakildens dekning | OpenStreetMap er tettere i by enn i distrikt |

## 12.5 Casestudier

| Case | Sektor | Analysetype | Data |
|---|---|---|---|
| Responstid for brann og redning | Forvaltning | Nærhet og dekning | Brannstasjoner, vegnett, befolkning på rutenett |
| Skolevei og skyss | Kommune | Nærhet (nettverk) | Skoler, adresser, vegnett (NVDB) |
| Legevakt og fastlege i distriktet | Helse | Dekning | Helseinstitusjoner, SSB rutenett |
| Ny butikk eller ladestasjon | Næringsliv | Tetthet og dekning | Befolkning, konkurrenter (OSM), trafikk (NVDB) |
| Mobil- og bredbåndsdekning | Næringsliv og Nkom | Dekning | Nkom dekningskart, befolkning |
| Hytter og fritidsboliger | Plan | Tetthet og klynger | Matrikkelen (bygningstype), kommuneplan |

For hvert case: hvilket spørsmål stilles, hvilke valg ligger bak, og hvordan kan svaret misforstås eller misbrukes?

## 12.6 Eksempel: samme spørsmål, ulike modeller

Samme nærhetsanalyse kan kjøres med flere ulike modeller og agentverktøy. Se for deg spørsmålet «Hvor mange husstander bor innenfor 15 minutters kjøring fra et sted i Agder?», med Matrikkelens bygningspunkter fra Geonorge og en ferdig isokron. Erfaringen er at ulike modeller og agentverktøy (*harnesser*, se kapittel 16) kan gjøre ulike ting, og at svaret må vurderes mot fem spørsmål:

- **Nedlasting:** fant den riktig datasett, fylke og format?
- **CRS:** håndterte den 4326 (isokronen) mot 25832/25833 (bygningspunktene)?
- **Bolig-filter:** brukte den bygningstype 111–159, eller tok den med fritidsbygg (16x) og garasjer (18x)?
- **Husstand versus bygning:** husstander finnes ikke i åpne data, bare bygningstype. Et korrekt svar sier at tallet er bygninger.
- **Svar og metode:** hvor langt fra fasit, og var metoden riktig?

Hovedbudskapet: **sjekk metoden, ikke bare svaret.** Samme tall kan komme fra feil metode. Skriv gjerne ned et eget anslag før du ser svaret (se [kapittel 18.2](k18-kritisk-vurdering-og-ansvar.md)).

> **Oppgaver:** anslag og nærhetsanalyse på ekte data ([A.17.1](vedlegg-a-oppgaver.md)), tetthet og klynger, dekningsanalyse og Gran Canaria-CTF står i [vedlegg A, kapittel 12](vedlegg-a-oppgaver.md).

> **Kilder:** [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) og [DBSCAN](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html), [scikit-learn: klyngeeksempler](https://scikit-learn.org/stable/auto_examples/cluster/index.html), [Wikipedia: DBSCAN](https://en.wikipedia.org/wiki/DBSCAN), [H3](https://h3geo.org/docs), [osmnx](https://osmnx.readthedocs.io/) og [r5py](https://r5py.readthedocs.io/), [SSB: Befolkning på rutenett](https://kartkatalog.geonorge.no/metadata/befolkning-paa-rutenett-250-m/0c0ad0ce-55e8-4d73-9c12-0eb0e2454acb), DSB: dimensjoneringsforskriften.
