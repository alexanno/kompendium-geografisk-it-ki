---
name: geo-it-ki
description: Oppslagsverk i geografisk IT og KI (kompendium v1.0, norsk). Bruk når oppgaven gjelder geodata, kart eller romlig analyse, spesielt norske data (Geonorge, Kartverket, SSB, FKB, Matrikkelen), koordinatsystemer og projeksjoner (EPSG 4326/25832/25833), vektor/raster, GeoPackage/GeoParquet/GeoJSON/Shapefile, spatial SQL (DuckDB, PostGIS), geopandas, ogr2ogr/GDAL, WMS/WFS/OGC API, buffer/klipp/overlay/spatial join, ruteberegning og isokroner (osmnx, OpenRouteService), nærhet/tetthet/klynger/dekning (kNN, KDE, DBSCAN, H3), kartløsningers arkitektur, eller når en KI-agent skal brukes på geografiske data og resultatet må vurderes kritisk. Use for GIS, geospatial, CRS, maps and spatial analysis questions.
metadata:
  kilde: docs/index.html (versjon 1.0, november 2026)
  forfattere: Claude (Anthropic) i samarbeid med Alexander S. Nossum
---

# Geografisk IT og KI: oppslag

Dette er en LLM-utgave av kompendiet «Geografisk IT og kunstig intelligens». Innholdet ligger i `references/`. **Les bare filen eller seksjonen du trenger**, ikke alt.

## Slik bruker du skillen

1. Finn emnet i tabellen under og les den ene filen. Bruk `grep` på seksjonsnummer (for eksempel `## 10.3`) eller nøkkelord når filen er lang.
2. Bruk reglene nedenfor først, uansett oppgave. De er de vanligste kildene til stille feil.
3. Oppgi kapittel eller seksjon når du viser til kompendiet («se 2.2»).
4. Stoff i blokker merket «Utdypning fra nett» er hentet fra eksterne kilder. Lenker i filene er absolutte og kan sjekkes. Priser, versjoner og stjernetall endrer seg, så sjekk dem ved behov.
5. Er du usikker, eller svaret avhenger av data du ikke har sett, si det og foreslå hvordan det kan kontrolleres. Ikke gjett URL-er, datasett eller kolonnenavn.

## Grunnregler (gjelder alltid)

- **Sjekk koordinatsystemet (CRS) før du måler.** Avstand og areal regnes i CRS-ets enhet: en buffer på 100 i EPSG:4326 er 100 grader. Bruk et projisert CRS i meter, for norske data EUREF89 UTM (EPSG:25832/25833, sone 35 i Øst-Finnmark). Bruk ett felles CRS i hele analysen (2.2, 10).
- **Rekkefølge:** GeoJSON og de fleste nettkart bruker [lengde, bredde]. EPSG:4326 er formelt bredde først, og noen OGC-tjenester følger det. Blandet rekkefølge gir stille feil (2.2).
- **Stille feil** kjører uten feilmelding og ser riktige ut. Kontroller antall objekter, areal, CRS og se på kartet før du presenterer et resultat (16.4, 18).
- **Luftlinje er ikke veilengde.** Si fra hvilket avstandsmål som er brukt, og at valg av terskel, cellestørrelse, bandwidth og `eps` påvirker resultatet (11, 12).
- **Kontroller datakvalitet, lisens og ferskhet** per datasett: eier, lisens (NLOD 2.0, ODbL), nøyaktighet, dekning, format (6).
- **Velg den enkleste løsningen som oppfyller kravene** (15.3, 13).
- **Ikke send konfidensielle data eller personopplysninger** til eksterne KI-tjenester. Posisjoner kan knyttes til personer (1, 18).
- **Du kan ta feil, spesielt om små steder og norske forhold.** Modeller er dårligere på distrikts-Norge. Verifiser mot kartdata (16.2, 18.3).

## Hvor finner jeg hva

| Emne | Fil i `references/` |
|---|---|
| Hvorfor kart, personvern, eksempler (Strava, AIS) | `k01-hvorfor-geografiske-data-og-visualisering.md` |
| CRS, EPSG, projeksjoner, vektor/raster, geometrityper | `k02-grunnbegreper-koordinater-projeksjoner-og-datamodeller.md` |
| Tematiske kart, klassifisering, farger, bakgrunnskart | `k03-kartografi-og-visualiseringsmetoder.md` |
| Norske aktører: Kartverket, Geonorge, Norge digitalt, SSB | `k04-norges-geografiske-okosystem.md` |
| Datakilder: Geonorge, OSM, Overture, satellitt, priser/lisens | `k05-datakilder.md` |
| Datakvalitet, metadata, ISO 19157, lisens, kvalitetsspørringer | `k06-datakvalitet-metadata-og-lisens.md` |
| Formater: Shapefile, GeoJSON, GeoPackage, GeoParquet, COG | `k07-lagringsformater.md` |
| PostGIS, DuckDB, spatial SQL, indekser, cloud native | `k08-databaser-og-lagringsstrukturer.md` |
| WMS/WMTS/WFS/WCS, OGC API, STAC, XYZ/MVT | `k09-api-standarder-og-tjenester.md` |
| Buffer, klipp, kobling, nærhet, aggregering, overlay, kodeeksempler | `k10-geografiske-operasjoner.md` |
| Ruter, grafer, Dijkstra, isokroner, osmnx, TSP, betweenness | `k11-ruteberegning-og-nettverksanalyse.md` |
| kNN, tetthet (KDE, H3), DBSCAN, k-means, dekningsanalyse | `k12-naerhet-tetthet-og-dekning.md` |
| QGIS, ArcGIS, kartservere, verktøykategorier | `k13-verktoylandskapet.md` |
| ogr2ogr/GDAL, geopandas, Turf, uv | `k14-kommandolinje-og-biblioteker.md` |
| Arkitekturmønstre og stack-valg for kartløsninger | `k15-arkitekturer-og-stack-valg.md` |
| KI-agenter: løkke, MCP, skills, hva går galt | `k16-ki-agenter-og-geografisk-it.md` |
| Oppsett av agent, AGENTS.md/CLAUDE.md, skills, eksempelsesjoner | `k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md` |
| Kritisk vurdering, skjevheter, ansvar, åpenhet | `k18-kritisk-vurdering-og-ansvar.md` |
| Fra problem til prosjektskisse og kravspesifikasjon | `k19-fra-problemstilling-til-prosjektskisse.md` |
| Øvingsoppgaver og datagrunnlag | `vedlegg-a-oppgaver.md` |
| Demoer og eksperimenter (notebooks, eksempeldata) | `vedlegg-b-eksperimenter-og-eksempler.md` |
| Begreper og forkortelser | `glossar.md` |
| Litteratur og standarder | `litteratur.md` |
| Alle kapitler med «kort sagt» og seksjonsliste | `00-oversikt.md` |

`forord.md` forklarer oppbyggingen. `vedlegg-c-om-kurset-og-endringslogg.md` gjelder bakgrunn og versjonslogg.

## Vanlige oppgaver

- **«Hvilket format/hvilken tjeneste?»** → 7 og 9, deretter 15.
- **«Gjør analysen X på disse dataene»** → 10 (operasjonene med kode), 11 eller 12, og sjekk CRS (2.2).
- **«Finn data om Y i Norge»** → 4, 5 og 6.
- **«Sett opp prosjekt/instruksjoner for en agent»** → 17.1–17.3.
- **«Vurder dette resultatet»** → 16.2, 18 og sjekklisten i 16.4.
- **«Skisser et prosjekt»** → 19.

Ber studenten om quiz, repetisjon eller «dagens luke»/julekalender, bruk skillene `geo-quiz` og `geo-julekalender` i samme plugin.

Kodeeksemplene i kompendiet er korte og illustrerende. Kjør og test dem mot de faktiske dataene før du stoler på dem, og sjekk versjonene av bibliotekene (geopandas, osmnx, DuckDB) mot gjeldende dokumentasjon.
