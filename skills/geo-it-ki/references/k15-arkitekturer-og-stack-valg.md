<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 15. Arkitekturer og stack-valg

> **Kort sagt:**
> - Fire mønstre: frontend-only, frontend + backend-API (+ PostGIS), 3-lags med kartserver, og caching/tile-pyramider.
> - Hovedregel: velg det enkleste mønsteret som løser oppgaven. Mønstrene kan kombineres.
> - Frontend-only er ikke «uten backend»: du er klient i andres 3-lags arkitektur. Alt er offentlig, så aldri hemmelige nøkler.
> - Én HTML-fil eller kompilert løsning? Behov for å skrive data, skjule noe eller styre tilgang krever backend.

## 15.1 Fire mønstre

| Mønster | Skisse | Passer når | Passer ikke når | Eksempel |
|---|---|---|---|---|
| 1. Frontend-only | Nettleser → andres tjenester / egne statiske filer | Åpne data, prototyper, enkel publisering uten drift | Du må skrive data, holde noe hemmelig, styre tilgang | Frontend-only kartapp |
| 2. Frontend + API (+ PostGIS) | Nettleser → API → database | Data som endres, egne spørringer, skjule nøkler/passord | Statiske filer holder | [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) |
| 3. 3-lags med kartserver | Klient → kartserver → database/filer | Mange ulike klienter via standardtjenester | Liten app for få brukere | Geonorge, GeoServer + PostGIS |
| 4. Caching og tile-pyramider | Nettleser → cache/CDN → kartserver/fliser | Mange brukere, tunge kart, data endres sjelden | Data endres hele tiden / unike spørringer | Kartverkets fliser, PMTiles |

### 1. Frontend-only

**Variant a:** appen bruker andres tjenester (Kartverket, Geonorge, OSM) – du er klient i deres 3-lags arkitektur. **Variant b (cloud native):** egne filer (PMTiles, COG, GeoParquet) på statisk lagring leses direkte. *Pris:* alt er offentlig (nøkler i kode kan leses av alle), og i variant a er du avhengig av at andre holder tjenestene oppe og beholder vilkårene.

> **Demo/eksempel:** [Frontend-only kartapp](https://alexanno.github.io/is930-demoer/Frontend-only%20kartapp/index.html): én HTML-fil med kartfliser, et WMS-lag og oppslag på stedsnavn, kommune og høyde fra Kartverket, Miljødirektoratet, OSM og Geonorge. Bruker ES-moduler, så åpnes via lokal server.

> *[Figur utelatt i tekstutgaven]* **Figur 21.** Frontend-only kartapp etter et klikk i kartet. Panelet viser URL-ene appen kalte (Geonorges høydedata og kommuneinfo): nettleseren er klient i andres tjenester. Figuren viser: Frontend-only kartapp med Kartverket-kart og oppslag etter klikk.

### 2. Frontend + backend-API + PostGIS

Et API tar imot forespørsler, spør PostGIS og returnerer f.eks. GeoJSON. Nettleseren får aldri databasepassordet. I virkelige løsninger lages faste endepunkter (`/skoler?kommune=4204`) eller ferdige verktøy som [pg_featureserv](https://github.com/CrunchyData/pg_featureserv) eller Supabase (se også [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi)). Å sende fri SQL fra nettleseren er kun egnet i undervisning med en lesebruker.

### 3. 3-lags med kartserver

Presentasjon, logikk og data i hvert sitt lag. Standardtjenester (WMS, WFS, OGC API) lar mange klienter (nettleser, QGIS, andre systemer) bruke samme tjeneste. Slik er Geonorges tjenester bygget. Kostnad: du må selv drifte, oppdatere og sikre serveren.

### 4. Caching og tile-pyramider

Ferdige fliser for alle zoomnivåer (en pyramide) i cache eller CDN slipper serveren å tegne på nytt. Raskt og billig, men best når dataene sjelden endres. Legges som regel oppå mønster 2 eller 3.

> *[Figur utelatt i tekstutgaven]* **Figur 22.** **Fire arkitekturmønstre.** Pilene viser hvem som spør hvem. Mønstrene kan kombineres, for eksempel frontend + API + PostGIS med cache foran.

## 15.2 Velg arkitektur

| Spørsmål | Peker mot |
|---|---|
| Åpne data som sjelden endres? | Frontend-only (evt. cloud native) |
| Må noen endre data, eller noe holdes hemmelig? | Frontend + backend-API |
| Skal mange ulike systemer bruke tjenesten? | 3-lags med standardtjenester |
| Mange brukere eller tunge kart? | Legg til caching |

## 15.3 Stack-valg når en agent skal bygge

| Kriterium | Frontend + backend (kompilert) | Én HTML-fil |
|---|---|---|
| Deploy | Bygg-steg og server/container | Kopier filen til statisk vert |
| Vedlikehold | Mange avhengigheter | Få avhengigheter, all kode i én fil |
| Sikkerhet | Nøkler/passord kan holdes på server | Alt synlig; aldri hemmelige nøkler |
| Datamengde | Store data via database | Små data eller skybaserte formater |
| Hvem kan endre koden? | Utviklere | Alle som kan lese HTML, også agenten |

Den enkleste løsningen som oppfyller kravene vinner. Så snart du trenger å skrive data, skjule en nøkkel eller styre tilgang, trenger du backend.

> **Oppgaver:** se [vedlegg A, kapittel 15](vedlegg-a-oppgaver.md) (tegn en arkitektur, avhengighet av andres tjenester, velg stack).

> **Kilder:** [MapLibre: Add a WMS source](https://maplibre.org/maplibre-gl-js/docs/examples/add-a-wms-source/), [Cloud-Native Geospatial: guide](https://guide.cloudnativegeo.org/), [postgis-sql-api](https://github.com/alexanno/postgis-sql-api) og [supabase_geojson_sqlapi](https://github.com/alexanno/supabase_geojson_sqlapi) (GitHub), [PMTiles-dokumentasjon](https://docs.protomaps.com/pmtiles/), [OSM: bruksregler for fliser](https://operations.osmfoundation.org/policies/tiles/), [Kartverkets WMTS GetCapabilities](https://cache.kartverket.no/v1/wmts/1.0.0/WMTSCapabilities.xml), [AGENTS.md](https://agents.md/), [Claude Code: Best practices](https://code.claude.com/docs/en/best-practices).
