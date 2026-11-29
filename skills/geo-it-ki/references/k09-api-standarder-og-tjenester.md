<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 9. API-standarder og tjenester

> **Kort sagt:**
> - Data deles stadig oftere som tjenester. Standarder gjør at QGIS, nettkart og skript kan bruke ulike servere likt.
> - Velg ut fra behov: *vise* (WMS/WMTS), *hente data* (WFS/WCS), *finne data* (CSW/STAC), *kjøre analyse* (WPS).
> - OGC API-ene (Features, Tiles, Maps, Coverages, Processes, Records, EDR) er moderne REST/JSON-etterfølgere til de klassiske tjenestene.
> - De-facto-standarder (XYZ, MVT, ArcGIS REST, STAC) er ikke OGC, men utbredt.

## 9.1 Klassiske OGC-standarder

| Standard | Gir deg | Bruk når |
|---|---|---|
| WMS – Web Map Service | Ferdige kartbilder (PNG/JPEG); GetFeatureInfo for info om objekt | Du bare skal vise et lag og ikke trenger dataene |
| WMTS – Web Map Tile Service | Forhåndslagde fliser i faste målestokknivåer | Bakgrunnskart og lag mange bruker raskt (Topografisk Norgeskart) |
| WFS – Web Feature Service | Vektorobjekter med geometri og attributter (f.eks. GML) | Analyse, filtrering, egen visualisering (Vegvesen, Geonorge) |
| WCS – Web Coverage Service | Rasterdata (coverages), utsnitt | Rå rasterverdier, f.eks. høydedata |
| CSW – Catalogue Service for the Web | Søk i metadatakataloger | Finne ut hvilke datasett og tjenester som finnes |

Tjenestene spørres med URL-parametere, f.eks. `?service=WMS&request=GetCapabilities`, som returnerer en beskrivelse av hva tjenesten tilbyr. Geonorge tilbyr i tillegg nedlasting via Atom-feed (ikke OGC). Tjenester finnes i Geonorges kartkatalog.

> *[Figur utelatt i tekstutgaven]* **Figur 13.** **WMS gir deg et bilde, WFS gir deg dataene.** Det samme skillet som mellom bakgrunnskart og vektordata, og mellom WMTS og vektortiler.

## 9.2 Nyere OGC API-standarder

| Standard | Etterfølger til | Gir deg |
|---|---|---|
| OGC API – Features | WFS | Vektorobjekter som GeoJSON via enkle URL-er, f.eks. `/collections/lag/items` |
| OGC API – Tiles | WMTS | Alle typer tiles, særlig vektortiler |
| OGC API – Maps | WMS | Kartbilder og rasterinnhold |
| OGC API – Coverages | WCS | Rasterdata, f.eks. GeoTIFF |
| OGC API – Processes | WPS (Web Processing Service) | Prosesseringsverktøy kalt via API |
| OGC API – Records | CSW | Søkbar metadata/datakatalog |
| OGC API – EDR | (ny) | Spørringsmønstre for miljø- og værdata per posisjon/område |

De bruker REST, JSON og OpenAPI og er bygget av gjenbrukbare byggeklosser.

## 9.3 De-facto-standarder

| Praksis | Hva | Bruk når |
|---|---|---|
| XYZ-tiles / TMS | URL-maler som `/{z}/{x}/{y}.png` | Bakgrunnskart i Leaflet, OpenLayers, MapLibre |
| TileJSON | JSON-beskrivelse av et tilesett | Peke klient til tilesett |
| Mapbox Vector Tiles (MVT) | Mest brukte vektortile-format | Raske, stilbare vektorkart |
| ArcGIS REST API | Esris REST-grensesnitt | Data i ArcGIS Online/Enterprise |
| STAC | SpatioTemporal Asset Catalog for satellitt-/jordobservasjonsdata | Finne og hente satellittbilder fra katalog |

> **Utdypning fra nett (ikke fra grunnmaterialet):** Tommelfingerregel for «WMS eller WFS?»: WMS gir deg et *bilde* (du kan se, ikke analysere), WFS gir deg *dataene* (du kan filtrere, måle og style selv). Samme forskjell som mellom bakgrunnskart og vektordata i kapittel 5. Det samme gjelder WMTS (bilder i fliser) mot vektortiler (MVT/PMTiles).

> **Oppgaver:** se [vedlegg A, kapittel 9](vedlegg-a-oppgaver.md) (GetCapabilities, WMS mot WFS i QGIS).

> **Kilder:** [ogcapi.ogc.org](https://ogcapi.ogc.org/), [OGC Standards](https://www.ogc.org/standards/), [OGC API Workshop](https://ogcapi-workshop.ogc.org/overview-and-main-concepts/), [OGC API – Tiles](https://tiles.developer.ogc.org/), [GIS Basics: OGC Services](https://atlas.co/courses/gis-basics/ogc-services-wms-wfs-wmts/), [pygeoapi](https://pygeoapi.io/), [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), [OSM: Slippy map tilenames](https://wiki.openstreetmap.org/wiki/Slippy_map_tilenames), [STAC](https://stacspec.org/), [ArcGIS REST API](https://developers.arcgis.com/rest/).
