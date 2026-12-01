<!-- Generert fra docs/index.html. Ikke rediger her. -->
# Forord og slik bruker du kompendiet

Dette kompendiet er en samlet innføring i geografisk IT og i hvordan kunstig intelligens (KI) kan brukes på geografiske data. Det er skrevet for deg som har teknisk eller faglig bakgrunn, men ikke trenger å kunne GIS fra før: du skal komme fra «hva er egentlig et koordinatsystem?» til å kunne lede en KI-agent gjennom en geografisk analyse, og vurdere om svaret holder.

Kompendiet er *frittstående*. Det er utviklet i tilknytning til videreutdanningsemnet IS-930 *Introduksjon til geografisk IT og kunstig intelligens* (Universitetet i Agder, høst 2026), men kan leses uten kurset. Stoffet er ordnet *etter tema*, ikke etter undervisningsrekkefølge, i fem deler:

1. **Grunnlag** (kap. 1–3): hvorfor geografiske data, koordinater og datamodeller, kartografi.
2. **Data** (kap. 4–7): aktører i Norge, datakilder, datakvalitet og lagringsformater.
3. **Lagring, tjenester og analyse** (kap. 8–12): databaser, API-standarder, geografiske operasjoner, ruteberegning og analyse av nærhet, tetthet og dekning.
4. **Verktøy og arkitektur** (kap. 13–15): verktøylandskapet, kommandolinje og biblioteker, arkitekturer.
5. **KI-agenter og ansvar** (kap. 16–19): agenter, oppsett og skills, kritisk vurdering, og hvordan du skisserer et prosjekt.

| Du vil … | Start her |
|---|---|
| forstå grunnbegrepene (CRS, vektor, raster, kartmetoder) | [Kap. 1–3](k01-hvorfor-geografiske-data-og-visualisering.md) |
| finne og vurdere data | [Kap. 4–7](k04-norges-geografiske-okosystem.md) |
| gjøre analyser med SQL, Python eller kommandolinje | [Kap. 8](k08-databaser-og-lagringsstrukturer.md), [10–12](k10-geografiske-operasjoner.md) og [14](k14-kommandolinje-og-biblioteker.md) |
| velge verktøy og arkitektur for en løsning | [Kap. 13–15](k13-verktoylandskapet.md) |
| bruke en KI-agent på geodata, og stole riktig på den | [Kap. 16–18](k16-ki-agenter-og-geografisk-it.md) |
| planlegge et eget prosjekt | [Kap. 19](k19-fra-problemstilling-til-prosjektskisse.md) |
| øve | [Vedlegg A: oppgaver](vedlegg-a-oppgaver.md) |

Kompendiet er skrevet av Claude (KI) i samarbeid med Alexander S. Nossum, og det er en del av poenget: [kapittel 18.6](k18-kritisk-vurdering-og-ansvar.md) forklarer hvordan arbeidet ble delt.

> **Demo/eksempel:** Kompendiet finnes også som en *skill* og *plugin* som KI-agenter kan slå opp i (kapittel for kapittel, slik at agenten bare leser det den trenger). Alt ligger i repoet [kompendium-geografisk-it-ki](https://github.com/alexanno/kompendium-geografisk-it-ki). Kort oppskrift:
>
> - **Claude Code:** `/plugin marketplace add alexanno/kompendium-geografisk-it-ki`, deretter `/plugin install kompendium-geo-ki@kompendium-geografisk-it-ki`.
> - **Codex, Gemini CLI, Cursor, GitHub Copilot og andre agenter som støtter skills:** `npx skills add alexanno/kompendium-geografisk-it-ki`.
> - **ChatGPT:** last opp filene i mappen `chatgpt/kunnskap/` til en egen GPT eller et prosjekt, og lim inn `chatgpt/instruksjoner.md`. Skills i ChatGPT-appen og Codex er beskrevet i README.
> - **Andre:** gi agenten filen `AGENTS.md` og mappen `skills/geo-it-ki/`.
>
> Etterpå kan du skrive for eksempel «bruk skillen geo-it-ki» eller bare stille et spørsmål om geodata. Se README i repoet for detaljer og feilsøking.
>
> **To skills for deg som studerer:** pluginen har også `geo-quiz` og `geo-julekalender`. Begge henter stoffet fra kompendiet.
>
> - **Quiz:** skriv «lag en quiz» (eller `/kompendium-geo-ki:geo-quiz` i Claude Code). Tema og spørsmål trekkes tilfeldig, med både flervalg og fritekst. Du kan styre det selv, for eksempel «10 spørsmål om kapittel 12, bare fritekst, vanskelig, fasit til slutt».
> - **Adventskalender:** skriv «åpne dagens luke» (eller `/kompendium-geo-ki:geo-julekalender`). Hver dag i desember får du en ny fakta fra kompendiet og en teknisk oppgave med en vri, som du sender inn til vurdering hos Professor Kvist.

Hvert kapittel starter med en blå *kort sagt*-boks og slutter med kilder. Grå *demo*-bokser peker til interaktive demoer på [alexanno.github.io/is930-demoer](https://alexanno.github.io/is930-demoer/), og eksempelkode og notebooks ligger i [eksempelrepoet](https://github.com/alexanno/IS930-forelesningsdev/) (se [vedlegg B](vedlegg-b-eksperimenter-og-eksempler.md)). Der kapittelet har tilhørende øvelser, står det en stiplet *oppgave*-boks som peker til [vedlegg A](vedlegg-a-oppgaver.md). Til slutt finnes en [ordliste](glossar.md) og en [litteraturliste](litteratur.md).

Kompendiet er basert på kursmaterialet nevnt i vedlegg C. Der teksten går utover det, er den merket slik:

> **Utdypning fra nett (ikke fra grunnmaterialet):** Gult felt som dette inneholder stoff hentet fra eksterne kilder (som primærkilder, standarder og dokumentasjon) som ikke inngikk i grunnmaterialet. Kildene står i kapittelets kilder og i «Tilleggskilder fra nett» bakerst.

Siden er laget for å kunne skrives ut (Ctrl/Cmd+P): innholdsfortegnelsen skjules og hvert kapittel starter på ny side. Kompendiet følger Rød, J. K. (2023): *GIS – Verktøy for å forstå verden*, 2. utgave, Fagbokforlaget, som anbefalt lærebok. Priser, versjoner og funksjoner i programvare endrer seg raskt; kapitlene om verktøy og KI er sist kontrollert i november 2026.
