<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 6. Datakvalitet, metadata og lisens

> **Kort sagt:**
> - Et datasett som ser riktig ut kan likevel være gammelt, unøyaktig, ufullstendig eller ha en lisens du ikke kan bruke.
> - Metadata (data om data) følger ISO 19115. Kvalitet beskrives med fem elementer fra ISO 19157.
> - Det som teller mest: er dataene *egnet til formålet*?
> - Metadata forteller hva dataene skal være. Egne tester viser hva de faktisk er.

## 6.1 Sjekkliste før du tar i bruk et datasett

Eksempelet er [FKB-Bygning i Geonorge kartkatalog](https://kartkatalog.geonorge.no/metadata/fkb-bygning/8b4304ea-4fb0-479c-a24d-fa225e2c6e97).

| Spørsmål | Hva du ser etter | Eksempel: FKB-Bygning |
|---|---|---|
| Hva er det? | Innhold, objekttyper, formål, avgrensninger (produktspesifikasjon) | Bygningsdata i Felles kartdatabase |
| Hvem eier det, og hva får jeg bruke det til? | Eier, lisens, tilgangsrestriksjoner | «Norge digitalt begrenset»: ikke åpne data, selv om en WMS finnes |
| Hvor ferskt er det? | Oppdateringsfrekvens, siste oppdatering | Kontinuerlig; sjekk likevel dato |
| Hvor nøyaktig er det? | Kilde, målemetode, detaljnivå, posisjonsnøyaktighet | Fotogrammetri fra flybilder; FKB-A (mest detaljert) til FKB-D |
| Er det komplett? | Dekning og kjente hull | Dekningskart i metadata |
| Hvilket koordinatsystem? | Horisontalt og vertikalt referansesystem | EUREF89 UTM, sone 32, 33 eller 35 etter område, og NN2000 |
| Henger dataene sammen? | Gyldige geometrier, kodelister, manglende verdier | Ikke i metadata, må testes |

## 6.2 Fem kvalitetselementer (ISO 19157)

| Element | Spørsmål | Eksempel |
|---|---|---|
| Fullstendighet | Mangler noe, eller er noe med som ikke skal være der? | Nye bygg mangler; revne bygg ligger igjen |
| Logisk konsistens | Følger dataene reglene for format, kodelister, geometri? | Polygon med selvkryss; bygningstype utenfor kodelisten |
| Posisjonsnøyaktighet | Hvor nær er posisjonen den sanne? | Felt-målte mot digitaliserte grenser |
| Tematisk nøyaktighet | Er attributtene riktige? | Feil bygningstype eller bruksareal |
| Tidsmessig kvalitet | Hvor aktuelle er dataene? | Flybilder fra 2019 sier lite om 2026 |

Kvalitet er ikke absolutt: et datasett kan være godt nok til et oversiktskart, men for dårlig til en byggesak.

## 6.3 Metadata i praksis

Metadata følger ISO 19115, og i Norge brukes en norsk profil. Du finner dem som beskrivelsen av hvert datasett i [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), og Kartverket har en [oversikt over standarder](https://www.kartverket.no/geodataarbeid/standarder). Lager du data selv, bør du beskrive innhold, opphav, tidspunkt og lisens like grundig. Virksomheter som publiserer i Geonorge bruker [metadataeditoren](https://editor.geonorge.no/).

## 6.4 Enkle tekniske kontroller

```
INSTALL spatial; LOAD spatial;

-- Antall objekter, manglende og ugyldige geometrier
SELECT count(*) AS antall,
       count(*) FILTER (WHERE geom IS NULL) AS uten_geometri,
       count(*) FILTER (WHERE NOT ST_IsValid(geom)) AS ugyldige
FROM st_read('bygg.gpkg');

-- Manglende verdier
SELECT count(*) FILTER (WHERE bruksareal IS NULL) AS mangler_areal FROM st_read('bygg.gpkg');

-- Duplikater på identifikator
SELECT bygg_id, count(*) FROM st_read('bygg.gpkg') GROUP BY bygg_id HAVING count(*) > 1;

-- Utstrekning: ligger koordinatene der de skal?
SELECT min(ST_X(geom)), max(ST_X(geom)), min(ST_Y(geom)), max(ST_Y(geom)) FROM st_read('bygg.gpkg');
```

I QGIS finnes tilsvarende verktøy, for eksempel [*Check validity*](https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#check-validity). Koordinatsystemet bør også kontrolleres: feil CRS gir stille feil i alle senere beregninger ([kapittel 10](k10-geografiske-operasjoner.md)). Spørringene antar en tabell `bygg.gpkg` med kolonnene `bygg_id` og `bruksareal`; eksempeldata finnes i [repoet](https://github.com/alexanno/IS930-forelesningsdev/tree/main/eksempeldata) (se kapittel 10.3).

## 6.5 Lisens

Lisensen avgjør hva du kan gjøre: Norsk lisens for offentlige data (NLOD 2.0) er den vanlige åpne lisensen for offentlige norske data, mens OpenStreetMap bruker ODbL (krever kildehenvisning og deling på like vilkår for avledede databaser). Kommersielle API-er begrenser ofte lagring og gjenbruk. Sjekk lisens per datasett, ikke per leverandør.

> **Oppgaver:** se [vedlegg A, kapittel 6](vedlegg-a-oppgaver.md) (sjekkliste og kvalitetsspørringer på egne data).

> **Kilder:** [Geonorge kartkatalog](https://kartkatalog.geonorge.no/), [Kartverket: Standarder](https://www.kartverket.no/geodataarbeid/standarder), [NLOD 2.0](https://data.norge.no/nlod/no/2.0), [FKB-datasettbeskrivelse](https://data.norge.no/en/datasets/92df56fb-0625-30bc-9305-f8cad94db1a0/felles-kartdatabase-fkb), Essentials of Geographic Information Systems: [Data about data (metadata)](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s07-02-data-about-data.html) og [Data quality](https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s09-04-data-quality.html).
