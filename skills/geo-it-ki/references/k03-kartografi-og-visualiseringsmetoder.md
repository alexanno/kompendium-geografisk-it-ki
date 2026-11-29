<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 3. Kartografi og visualiseringsmetoder

> **Kort sagt:**
> - Metode, klasser og farger bestemmer hva kartet forteller. Velg metode ut fra datatypen.
> - Choropleth for rater/tettheter, proporsjonale sirkler for totaler, dot density for konsentrasjon, kartogram når geografien kan forlates, heatmap for tetthetsflate.
> - Fargeskala følger dataene: sekvensiell, divergerende eller kvalitativ. Unngå regnbue; test for fargesynsavvik.

## 3.1 Fem tematiske kartmetoder

| Metode | Hvordan | Passer for | Fallgruve |
|---|---|---|---|
| Choropleth | Flater farget etter klasser | Rater og tettheter (f.eks. innbyggere per km²) | Ikke for absolutte totaler: store flater dominerer visuelt |
| Proporsjonale sirkler | Sirkelens *areal* viser verdien | Totaler og mengder | Overlappende sirkler i tette områder |
| Dot density | Hver prikk = et fast antall enheter | Konsentrasjon og spredning | Prikkplassering innen flaten er tilfeldig, ikke faktisk |
| Kartogram (Dorling) | Geografien forlates, størrelsen viser verdien | Sammenligne enheter uavhengig av flatestørrelse | Stedsgjenkjenning svekkes |
| Heatmap | Glatt tetthetsflate (kernel density) fra punkter | Hvor punkter samler seg | Valg av radius/bånd påvirker bildet kraftig; kan lyse opp sensitive steder (jf. Strava) |

> **Demo/eksempel:** [Tematisk kartografi: visualiseringsmetoder](https://alexanno.github.io/is930-demoer/Tematisk%20kartografi/index.html) viser alle fem metodene med ekte data (fylker og Agder-kommuner). Bildene lages av `generer_eksempler.py`.

> *[Figur utelatt i tekstutgaven]* **Figur 6.** Fem metoder for tematiske kart, med ekte data fra Geonorge og SSB (fra demoen «Tematisk kartografi»). Metoden bestemmer hva kartet forteller. Figuren viser: Choropleth over befolkningstetthet per fylke; Proporsjonale sirkler for folketall per fylke; Dot density for befolkning i Agder; Dorling-kartogram over folketall per fylke; Heatmap av befolkningspunkter i Agder.

## 3.2 Klassifisering

For choropleth må kontinuerlige verdier deles i klasser, og valget av klassemetode endrer kartet. Hvorfor ville klassene sett annerledes ut med Jenks natural breaks enn med kvantiler?

> **Utdypning fra nett (ikke fra grunnmaterialet):**
> - **Like intervaller (equal interval):** verdiområdet deles i like brede bånd. Lett å lese og viser absolutt størrelse, men gir nesten tomme eller overfylte klasser ved skjev fordeling.
> - **Kvantiler:** like mange enheter i hver klasse. Bra for rangering, men to nesten like verdier kan havne i hver sin klasse, og en ekstremverdi kan grupperes med vanlige.
> - **Jenks natural breaks:** algoritmen legger grensene der det er naturlige gap, ved å minimere varians innen klassene. Avslører grupperinger i dataene, men klassegrensene er spesifikke for datasettet, så kart er vanskelige å sammenligne.
>
> God praksis: vis klassegrensene i tegnforklaringen og velg metode ut fra formålet.

## 3.3 Fargebruk

- **Sekvensiell:** ordnede verdier fra lav til høy (lys til mørk).
- **Divergerende:** avvik fra et meningsfullt midtpunkt (f.eks. endring, null eller gjennomsnitt).
- **Kvalitativ:** kategorier uten rekkefølge.

God praksis er å vurdere hvor mange klasser leseren klarer å skille (typisk 5–7), hvorfor «regnbuen» er et dårlig valg (ikke perseptuelt jevn, ingen naturlig rekkefølge) og hvordan kartet kan fungere for dem med fargesynsavvik. Kjente kilder er ColorBrewer (Brewer og Harrower), CARTOColors, Viridis-familien (viridis, magma, inferno, plasma, cividis) og Okabe–Ito-paletten (åtte farger laget for å være skillbare ved vanlige fargesynsavvik).

> *[Figur utelatt i tekstutgaven]* **Figur 7.** **Fargeskalaer følger dataene.** Eksemplene er ColorBrewer (Blues, RdBu, Dark2) og viridis.

> **Demo/eksempel:** [Fargeskalaer for tematiske kart](https://alexanno.github.io/is930-demoer/Fargeskalaer%20for%20tematiske%20kart/index.html): live forhåndsvisning på et sekskantrutenett, justerbart klassetall, simulering av protanopi/deuteranopi/tritanopi og eksport som HEX, CSS, JSON eller matplotlib-colormap. Mappen inneholder også en nedlastbar `Skill.md` (se [kapittel 17](k17-agenten-i-praksis-oppsett-instruksjoner-og-skills.md)).

> *[Figur utelatt i tekstutgaven]* **Figur 8.** Verktøyet «Fargeskalaer for tematiske kart»: velg skala, antall klasser og simuler fargesynsavvik mot et sekskantkart. Figuren viser: Verktøyet Fargeskalaer for tematiske kart med sekskantkart.

## 3.4 Bakgrunnskart er ikke nøytrale

Et bakgrunnskart er ferdig visualisert (raster) eller bygget av vektordata som nettleseren tegner (vector tiles). Detaljnivå, presisjon, kompletthet og stil varierer med hvem som har laget kartet. Se kapittel 5 for kilder.

> **Demo/eksempel:** [Ulike bakgrunnskart](https://alexanno.github.io/is930-demoer/Ulike%20bakgrunnskart/index.html): ni tjenester side om side med synkronisert zoom. Overture-kartet er et «x-ray» der alle datalag vises i egne farger uten kartografi.

> *[Figur utelatt i tekstutgaven]* **Figur 9.** Samme utsnitt (Kristiansand) i ni bakgrunnskart: OpenStreetMap, OpenFreeMap Liberty, Overture x-ray, Kartverket Topo (vektor og raster), Gråtone, Esri World Imagery og World Topo, og Norkart. Detaljer, stedsnavn og stil varierer. Figuren viser: Ni bakgrunnskart av Kristiansand side om side.

> **Oppgaver:** se [vedlegg A, kapittel 3](vedlegg-a-oppgaver.md) (EPSG-guessr, klassifisering, fargeskalaer).

> **Kilder:**
> - [Atlas GIS Basics: Classification Methods](https://atlas.co/courses/gis-basics/classification-methods/)
>
> Videre: [ColorBrewer 2.0](https://colorbrewer2.org) (Brewer og Harrower, Penn State), Axis Maps: [Data Classification](https://www.axismaps.com/guide/data-classification), [Choropleth Maps](https://www.axismaps.com/guide/choropleth), [Proportional Symbols](https://www.axismaps.com/guide/proportional-symbols) og [Cartograms](https://www.axismaps.com/guide/cartograms), [CARTOColors](https://carto.com/carto-colors), [Viridis/BIDS](https://bids.github.io/colormap/), Fabio Crameris vitenskapelige fargekart. Rød (2023), kap. 4, 16 og 17.
