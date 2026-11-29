<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 11. Ruteberegning og nettverksanalyse

> **Kort sagt:**
> - Luftlinje er sjelden nok. Ruteberegning regner på et nettverk (graf) av noder og kanter, der hver kant har en kostnad.
> - «Best» finnes ikke i seg selv: en rute er best *relativt til en kostnadsfunksjon* (lengde, tid, komfort, sol). Samme graf og samme algoritme gir ulike ruter når vektene endres.
> - Samme graf gir mer enn a-til-b: rekkefølge på flere stopp, isokroner, tilgjengelighet til nærmeste tjeneste og hvilke strekninger som er kritiske.
> - Norsk vegdata: NVDB. De fleste åpne rutemotorer bruker OpenStreetMap. Start gjerne med OpenRouteService, og bruk osmnx når du vil forstå hva som skjer.

## 11.1 Grafen og kostnadsfunksjonen

Et vegnett blir en **graf**: kryss er *noder*, veistrekninger er *kanter*, og hver kant har attributter som lengde, veitype og fartsgrense. En rutemotor velger en vei gjennom grafen som gir lavest samlet kostnad. Hva «kostnad» betyr, bestemmer du selv.

| Begrep | Betyr |
|---|---|
| Graf | Vegnettet som noder (kryss) og kanter (veistrekninger) med kostnad (tid/lengde) |
| Korteste vei | Rute med lavest samlet kostnad (Dijkstra, A*). Raskeste og korteste er ikke alltid samme rute. |
| Isokron | Området du rekker innen f.eks. 15 minutter fra et punkt |
| Avstandsmatrise | Reisetid/avstand mellom mange punkter samtidig |
| Ruteoptimalisering (VRP) | Beste rekkefølge på stopp for ett eller flere kjøretøy |

Med konstant fart er reisetid proporsjonal med lengde, så «korteste» og «raskeste» blir samme rute til fots og på sykkel. I bil gir fartsgrensene ulik `travel_time` for ulike veier, og da kan raskeste og korteste skille lag. Det er først når du endrer *vektene* at ruten endrer seg.

Kostnaden trenger ikke være tid. En sykkelrute kan ha kostnad = *lengde × faktor*, der faktoren er under 1 for veier du vil ha (sykkelveg, rolig gate), 1 for nøytrale og over 1 for veier du vil unngå (tunnel, grusdekke, stor vei). Da gir Dijkstra den ruten som «snakker deg til» å ta de hyggelige veiene, med samme algoritme og samme graf. Kostnader i slike modeller er *modellvalg*, ikke fakta, og må forklares sammen med resultatet (se [kapittel 12.4](k12-naerhet-tetthet-og-dekning.md)).

## 11.2 A-til-B og flere stopp

Korteste vei mellom to punkter løses med Dijkstra (eller A* når du har et anslag på gjenstående avstand). Skal du innom flere steder og tilbake, er det **handelsreisendes problem** (TSP). Fem stopp gir 5! = 120 rekkefølger, som du kan prøve alle av. Fremgangsmåten er alltid den samme: (1) beregn en *kostnadsmatrise* med korteste vei mellom alle stopp, (2) prøv rekkefølger, (3) velg den billigste og sett sammen de faktiske rutene. Mange stopp og flere kjøretøy gir ruteoptimalisering (VRP), som krever heuristikker eller egne løsere (for eksempel i OpenRouteService eller GraphHopper).

## 11.3 Isokroner

En **isokron** er området du rekker innen en gitt tid. Den lages av samme graf med tre steg:

1. Finn nærmeste node til startpunktet.
2. Kjør Dijkstra med en grense (*cutoff*) på kostnad, og få alle noder som nås.
3. Ta kantene mellom de nådde nodene, buffer dem litt og slå sammen til ett polygon. Å bruke kantene (ikke bare nodene eller en konveks omhylling) gjør at polygonet følger gatenettet.

```
import networkx as nx
import osmnx as ox

punkt = (58.1467, 7.9956)                      # (breddegrad, lengdegrad), Kristiansand
G = ox.graph_from_point(punkt, dist=2500, network_type="walk")

for _, _, d in G.edges(data=True):             # konstant gangfart: 4,8 km/t
    d["travel_time"] = d["length"] / (4.8 / 3.6)

start = ox.distance.nearest_nodes(G, X=punkt[1], Y=punkt[0])
nådd = nx.single_source_dijkstra_path_length(G, start, cutoff=10 * 60, weight="travel_time")

kanter = ox.graph_to_gdfs(G.subgraph(nådd), nodes=False)
utm = kanter.to_crs(kanter.estimate_utm_crs())  # buffer i meter, ikke grader
isokron = utm.buffer(60).union_all()            # 10 minutter til fots
```

Samme tid gir svært ulik rekkevidde til fots, på sykkel og i bil. Merk at bilnettet bare inneholder gater som er åpne for bil, og at et avgrenset nettverk kan kutte ytterkanten av en isokron. Isokroner er grunnlaget for dekningsanalyse i [kapittel 12.3](k12-naerhet-tetthet-og-dekning.md). Vil du ikke kjøre dette selv, gir [maps.openrouteservice.org](https://maps.openrouteservice.org/) isokroner i nettleseren.

## 11.4 Mer enn en rute

Fordi nettverket allerede er bygget, kan du stille andre spørsmål til det:

- **Tilgjengelighet:** hvor lang tid til *nærmeste* kafé, legevakt eller brannstasjon fra hver node? Én enkelt *multi-source* Dijkstra, kjørt fra alle tjenestestedene samtidig, gir svaret for hele nettet (`nx.multi_source_dijkstra_path_length`).
- **Kritiske strekninger:** *edge betweenness* teller hvor mange korteste veier mellom tilfeldige punktpar som går gjennom hver strekning. Høy verdi betyr at mange er avhengige av strekningen (broer, tunneler, flaskehalser). Bruk et utvalg av kilder for å spare tid på store nett.
- **Nettets form:** fordelingen av gateretninger viser om en by er planlagt som rutenett eller har vokst organisk. *Orientation entropy* er lav for ordnede rutenett og nærmer seg ca. 3,6 for tilfeldige retninger (med 36 sektorer).

> *[Figur utelatt i tekstutgaven]* **Figur 16.** Edge betweenness for sykkelnettet i Kristiansand. Tykk og mørk strekning betyr at mange korteste veier går der. Data © OpenStreetMap-bidragsytere (ODbL). Fra notebooken «osmnx-demo». Figuren viser: Sykkelnett i Kristiansand tegnet etter edge betweenness, med en kraftig svart hovedakse.

> *[Figur utelatt i tekstutgaven]* **Figur 17.** Gateretninger i seks byer, sortert etter hvor ordnet nettet er (høy Φ = mer rutenett). Kristiansand (Kvadraturen, planlagt 1641) og Lillehammer er tydelig rutenett, Oslo er mest uregelmessig. Data © OpenStreetMap-bidragsytere (ODbL). Fra «osmnx-demo». Figuren viser: Seks polardiagram over gateretninger for Kristiansand, Lillehammer, Paris, Roma, Trondheim og Oslo.

## 11.5 Case: løpetur med sol som kriterium

Når kostnadsfunksjonen kan regnes ut for hver kant, kan nesten alt bli en rute. Eksemplet *SunRun* foreslår rundturer fra sentrum av Kristiansand rangert etter hvor mye sol løperen får, enten i ansiktet, i ryggen eller bare mest mulig sol. Pipeline:

1. Hent gatenett og bygninger fra OpenStreetMap.
2. Beregn solens azimut og høyde hvert 15. minutt av løpet.
3. Beregn bygningsskygge (lengde = byggehøyde / tan(solhøyde), i retning bort fra sola) og andel sol per gatekant.
4. Gi hver kant en retningsavhengig *sol-kvalitet* q mellom 0 og 1 som avhenger av løperetningen og tidspunktet kanten passeres.
5. Lag mange kandidatsløyfer med vektet korteste vei, filtrer på lengde, og rangér.

Eksemplet er en god øvelse i å vurdere en modell: terreng og trær er ikke med, byggehøyder mangler ofte i OpenStreetMap, og skyggene er en forenkling (konvekst skrog). Resultatet ser ut som en fasit, men er en modell med antakelser du kan stille spørsmål ved.

> *[Figur utelatt i tekstutgaven]* **Figur 18.** «SunRun»: foreslått rundtur på 5,1 km med sol i ansiktet 24. november kl. 11:30. Fargen viser sol-kvalitet per strekning (lilla = skygge eller uheldig retning, gul = sol i ansiktet). Bakgrunnskart © Kartverket (CC BY 4.0), gatenett og bygninger © OpenStreetMap-bidragsytere. Figuren viser: Kart over en løperute i Kristiansand, fargelagt etter sol-kvalitet fra lilla til gul.

## 11.6 Data og verktøy

Norske vegnettsdata kommer fra Nasjonal vegdatabank (NVDB), bl.a. [Forenklet Elveg 2.0](https://data.norge.no/en/datasets/a6e26415-8cd5-30af-a39d-b545aed5bbea/forenklet-elveg-20) og [NVDB rutedatasett](https://data.norge.no/en/datasets/cbf42df2-e109-3412-9176-8d8d4d030645/nvdb-rutedatasett). OpenStreetMap er tettere i by enn i distrikt (se [kapittel 12.4](k12-naerhet-tetthet-og-dekning.md)).

| Tjeneste / bibliotek | Type og lisens | Passer til |
|---|---|---|
| [OpenRouteService](https://openrouteservice.org/) | Åpen web-API (HeiGIT), kan driftes selv; gratis plan med nøkkel | Ruter, isokroner, matriser, optimalisering; QGIS-plugin ([ORS Tools](https://plugins.qgis.org/plugins/ORStools/)) |
| [OSRM](https://project-osrm.org/) | Åpen, egen drift | Mange raske ruter og matriser på OSM |
| [Valhalla](https://valhalla.github.io/valhalla/) | Åpen | Mange transportmåter, isokroner |
| [GraphHopper](https://www.graphhopper.com/) | Åpen kjerne + betalt tjeneste | Ruter og optimalisering |
| [pgRouting](https://pgrouting.org/) | PostGIS-utvidelse | Ruting med SQL i databasen |
| [OSMnx](https://osmnx.readthedocs.io/) og NetworkX | Python | Nettverksanalyse i notebooks, egne kostnadsfunksjoner |
| [QGIS nettverksanalyse](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/network_analysis.html) | Innebygd | Engangsanalyser (korteste vei, serviceområde) |
| [OpenTripPlanner](https://www.opentripplanner.org/) | Åpen | Kollektivreiser (GTFS + OSM); [Entur](https://developer.entur.no/docs/open-services/journey-planner) har åpent API |
| Google, Mapbox, HERE, Esri | Kommersielle, betaling per forespørsel | Produksjon med trafikkdata og avtalt driftsnivå |

> **Demo/eksempel:** Notebooks for dette kapittelet ligger i repoet IS930-forelesningsdev: [osmnx-demo](https://github.com/alexanno/IS930-forelesningsdev/tree/main/osmnx-demo) (graf, vekter, A-til-B, flerstopp, isokroner, betweenness, gateorientering) og [SunRun](https://github.com/alexanno/IS930-forelesningsdev/tree/main/SunRun) (løpeturer med sol). Kjøres med `uv run` (se [kapittel 14.5](k14-kommandolinje-og-biblioteker.md)); første kjøring henter data fra OpenStreetMap og kan ta noen minutter.

> **Oppgaver:** se [vedlegg A, kapittel 11](vedlegg-a-oppgaver.md) (isokroner, kostnadsfunksjoner).

> **Kilder:** [OSMnx](https://osmnx.readthedocs.io/) ([brukerreferanse](https://osmnx.readthedocs.io/en/stable/user-reference.html), [eksempler](https://github.com/gboeing/osmnx-examples)), [NetworkX](https://networkx.org/documentation/stable/), [OpenRouteService: dokumentasjon](https://giscience.github.io/openrouteservice/), [QGIS Training Manual: Network analysis](https://docs.qgis.org/latest/en/docs/training_manual/vector_analysis/network_analysis.html). Boeing, G. (2019): *Urban spatial order: Street network orientation, configuration, and entropy*, Applied Network Science 4(67) (gateorientering og entropi).
