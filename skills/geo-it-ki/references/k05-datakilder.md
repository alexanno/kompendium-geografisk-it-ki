<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 5. Datakilder

> **Kort sagt:**
> - Hvilke data du bruker påvirker kvalitet, presisjon, kompletthet og hva du har lov til å gjøre.
> - Bakgrunnskart = ferdig stilt, for orientering. Vektordata = geometri og attributter, for analyse og egen stil.
> - Norske autoritative data: Geonorge. Globale åpne data: OpenStreetMap og Overture Maps. Statistikk: SSB.
> - Det meste fra Kartverket er gratis; unntakene er hovedsakelig ortofoto og detaljerte data (FKB). Laserdata og høydemodeller er gratis fra høydedata.no.

## 5.1 Bakgrunnskart

| Kilde | Pris / lisens | Levering | Bruk når |
|---|---|---|---|
| [Kartverket: Topografisk Norgeskart](https://kartkatalog.geonorge.no/) | Åpne data | Raster (WMS/WMTS) | Norske topografiske kart med offentlig kvalitet. Gråtoneversjonen egner seg når egne data skal fremheves. |
| [OpenStreetMap](https://www.openstreetmap.org/) | ODbL, krever kildehenvisning; se vilkår for tiles | Raster | Enkel, global bakgrunn drevet av et fellesskap. |
| [OpenFreeMap](https://openfreemap.org/) | Gratis og åpen, OSM-basert | Vektor | Egen stil, f.eks. med MapLibre, uten kostnad. |
| Esri World Imagery / World Topo | Gratis, se vilkår | Raster | Satellittbilder eller topografisk verdenskart. |
| [Overture Maps](https://docs.overturemaps.org/) | Åpne data, lisens varierer per tema | Vektor (rådata, f.eks. PMTiles) | Bygge egen kartstil fra rådata. |
| Kommersielle ([Google](https://mapsplatform.google.com/), [Mapbox](https://www.mapbox.com/), HERE, [MapTiler](https://www.maptiler.com/), [Norkart](https://www.norkart.no/), [Geodata Online](https://www.geodata.no/)) | Betalt eller gratis kvote, API-nøkkel; vilkårene begrenser ofte lagring og gjenbruk | Raster og vektor | Support, avtalt tilgjengelighet, søk og ruting. |

## 5.2 Vektordata

| Kilde | Innhold | Lisens | Bruk når |
|---|---|---|---|
| [Geonorge](https://www.geonorge.no/) | Kartverkets data (bl.a. N50) og data fra nasjonale fagetater. FKB er fritt for Norge digitalt-parter; private kjøper via forhandler. | Mange åpne (NLOD 2.0). Sjekk per datasett. | Autoritative, detaljerte og oppdaterte norske data. |
| [data.norge.no](https://data.norge.no/) | Felles datakatalog for offentlige data | Åpne data | Åpne offentlige datasett utover geodata. |
| OpenStreetMap | Globale data fra frivillige; i Norge delvis importert fra Kartverket | ODbL | Gratis global dekning. Kompletthet varierer. |
| Overture Maps | Ett felles skjema, seks temaer: addresses, base, buildings, divisions, places, transportation | Varierer per tema | Global, ensartet struktur i skyvennlige formater. |
| [Natural Earth](https://www.naturalearthdata.com/) | Verdensdata i små målestokker | Gratis | Oversiktskart. |
| [SSB](https://www.ssb.no/) | Offisiell norsk statistikk som kan kobles mot geometri | Åpne data | Tematiske kart med norsk statistikk. |
| Internasjonale betalte (HERE, TomTom, Google Places, satellittleverandører) | Vegnett, steder, høyoppløselige bilder | Betalt | Bestemt kvalitet, dekning eller support. |

## 5.3 Betalte data i Norge

Det meste av Kartverkets data er gratis. Unntakene er i hovedsak ortofoto og de mest detaljerte topografiske dataene (større målestokk enn 1:50 000, bl.a. Geovekst-produkter som FKB). Laserdata og høydemodeller (DTM/DOM) er derimot gratis fra [høydedata.no](https://hoydedata.no/)). Disse bestilles fra kommunen eller en forhandler (se [Kartverkets oversikt over forhandlere](https://www.kartverket.no/api-og-data/kjope-kartdata)). Matrikkel- og grunnboksdata videreformidles av forhandlere med avtale med Kartverket.

- **Norkart ([eTorg](https://www.e-torg.no/))**: kart, nabolister, eiendoms- og planinformasjon til bygge-, dele- og plansaker. Kommunen kan kreve at kartet ikke er eldre enn seks måneder.
- **Ambita ([Infoland](https://www.infoland.no/))**: grunnbok, matrikkel, kart, vei- og plandata og foto, også SOSI-format.
- **Geodata ([Geodata Online](https://www.geodata.no/))**: Esri-distributør i Norge, datavarehus med over 2 000 datasett.

## 5.4 Slik får du tak i OpenStreetMap-data

- **[Geofabrik](https://download.geofabrik.de/)**: ferdige utdrag for land og regioner.
- **[BBBike](https://extract.bbbike.org/)**: utdrag for et område du tegner selv.
- **[Overpass Turbo](https://overpass-turbo.eu/) / Overpass API**: spørringer etter bestemte tagger eller utsnitt.
- **[HOT Export](https://export.hotosm.org/)**: tilpassede utdrag i GeoPackage, GeoJSON og Shapefile.
- **[Planet.osm](https://planet.openstreetmap.org/)**: hele verden, svært store filer.

## 5.5 Bakgrunnskart versus vektordata

|  | Bakgrunnskart | Vektordata |
|---|---|---|
| Hva | Ferdig stilt kart, ofte raster | Geometri og attributter |
| Endre stil | Som regel ikke | Ja, du styler selv |
| Analyse og spørringer | Nei, bare visning | Ja: filtrere, måle, koble |
| Bruk når | Orientering og kontekst under egne data | Analyse, egen visualisering, videre deling |

> **Oppgaver:** se [vedlegg A, kapittel 5](vedlegg-a-oppgaver.md) (sammenlign bakgrunnskart og datakilder).

> **Kilder:** [Geonorge](https://www.geonorge.no/), [data.norge.no](https://data.norge.no/), [Kartverket: Kjøp kartdata](https://www.kartverket.no/api-og-data/kjope-kartdata), [OSM Wiki: Downloading data](https://wiki.openstreetmap.org/wiki/Download), [Overture Maps-dokumentasjon](https://docs.overturemaps.org/), [NLOD 2.0](https://data.norge.no/nlod/no/2.0), [Geonorge nedlastings-API](https://nedlasting.geonorge.no/api/capabilities/), [OSM Wiki: Importere data (Norge)](https://wiki.openstreetmap.org/wiki/No:Importere_data), [Copernicus Data Space Ecosystem](https://documentation.dataspace.copernicus.eu/).
