<!-- Generert fra docs/index.html. Ikke rediger her. -->
# 1. Hvorfor geografiske data og visualisering?

*Del I · Grunnlag*

> **Kort sagt:**
> - Nesten alt vi måler skjer et sted. Med posisjon blir mønstre, sammenhenger og avvik synlige som tabeller skjuler.
> - Samme data kan se helt ulike ut avhengig av representasjonen, og kartet kan avsløre mer enn tiltenkt (personvern, sikkerhet).
> - Fravær av data er også informasjon, men først når data vises i tid og rom.

Kartvisualisering gjør data tilgjengelig for visuell og umiddelbar analyse. Fire eksempler viser hvorfor:

## 1.1 Data versus kartvisualisering

Et datasett med 59 punkter vist som tabell er nesten umulig å tolke: koordinatene er bare tekst og tall. Vist på kart danner punktene tydelig en smiley. Ingenting i dataene er endret, bare representasjonen. Lærdommen er at tabeller skjuler romlige mønstre, mens kartet utnytter det menneskelige synet.

> **Demo/eksempel:** [Tabell eller kart?](https://alexanno.github.io/is930-demoer/Tabell%20eller%20kart/index.html) viser smiley-datasettet (`smiley.geojson`) som WKT-tabell (*Well-Known Text*, geometri skrevet som tekst, for eksempel `POINT(10 59)`) som kan «snus» til kart.

> *[Figur utelatt i tekstutgaven]* **Figur 1.** Samme datasett, to representasjoner (skjermbilder fra demoen «Tabell eller kart?»). Ingenting i dataene er endret. Figuren viser: Tabell med 59 punkter som WKT-tekst; De samme 59 punktene på kart danner en smiley.

## 1.2 New York Times: The Privacy Project

I 2019 fikk journalister en datafil med over 50 milliarder posisjonsmålinger fra mer enn 12 millioner amerikanske mobiltelefoner. Dataene var «anonyme», men når de vises som bevegelige prikker er det enkelt å knytte bevegelsesmønstre til enkeltpersoner. Presis posisjon er sensitiv informasjon, og kart gjør dette tydelig.

> *[Figur utelatt i tekstutgaven]* **Figur 2.** Mobilposisjoner rundt og inne i Pentagon, fra New York Times’ Privacy Project. Opphavsrett: The New York Times. Se [*Twelve Million Phones, One Dataset, Zero Privacy*](https://www.nytimes.com/interactive/2019/12/19/opinion/location-tracking-cell-phone.html) (kan kreve abonnement). Figuren viser: Satellittbilde av Pentagon med grønne prikker fra mobilposisjoner.

## 1.3 Strava og militærbaser

Strava publiserte et globalt «heatmap» over brukernes løpe- og sykkelruter. I områder der få bruker appen, som Syria og Afghanistan, lyste utenlandske militærbaser opp, og man kunne se ruter inne på basene. Dataene var aggregerte og anonymiserte, men visualiseringen avslørte likevel sensitiv informasjon. Hvem eier dataene, hvem kan se dem, og hvem har ansvaret når en visualisering avslører mer enn tiltenkt? Se saken hos [BBC](https://www.bbc.com/news/technology-42853072).

## 1.4 AIS-data: fiskebåt som slår av AIS

AIS er sendere skip bruker til å melde posisjon, fart og kurs. I en animasjon av signalene time for time vises det som et hull i sporet når en fiskebåt slår av AIS. Fraværet av data forteller noe, men først når data vises i tid og rom.

> **Demo/eksempel:** [AIS-animasjon](https://alexanno.github.io/is930-demoer/AIS-eksempel/ais_animasjon.html) (data i `ais_points.geojson` og `ais_hourly.geojson`).

> *[Figur utelatt i tekstutgaven]* **Figur 3.** AIS-animasjonen. Søylene nederst viser antall mottatte signaler per time; de grå strekene uten søyle er timer uten signal – hullet i sporet. Figuren viser: AIS-animasjon med kart og søylediagram over mottatte signaler per time.

> **Oppgaver:** refleksjonsspørsmål om dataene i din egen virksomhet, AIS-animasjonen og ansvar for visualiseringer står i [vedlegg A, kapittel 1](vedlegg-a-oppgaver.md).

> **Kilder:** [NYT: Twelve Million Phones, One Dataset, Zero Privacy](https://www.nytimes.com/interactive/2019/12/19/opinion/location-tracking-cell-phone.html), [BBC: Fitness tracking app Strava gives away location of secret US army bases](https://www.bbc.com/news/technology-42853072). Litteratur: Rød (2023), kap. 1, 2.1, 3, 4, 7.1–7.2 og 16.
