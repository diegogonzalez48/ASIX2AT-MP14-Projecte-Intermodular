# 📘 Estructura Completa de la Memòria Tècnica (`RA1 – RA4` + Annexos)

!!! tip "Format i premis"
    **Format de la memòria:** Arial 11, interlineat 1,5, marges de 2,5 cm i pàgines numerades. És el format que demanen els premis, i així no cal tornar-la a maquetar.

    Aquesta estructura cobreix els criteris dels concursos de projectes (Terrassa, Premi UPC, Premi Argó). Per fer-ne la versió de 60 pàgines o la versió anònima, seguiu la [guia de documentació per a premis](../01-GUIA-METODOLOGICA/04-documentacio-per-a-premis.md).

## Portada i Dades del Projecte
- Títol del projecte, autor/a, cicle formatiu (`CFGS ASIX · Perfil Ciberseguretat`), centre (`Institut Nicolau Copèrnic`), curs acadèmic i data.
- Resum executiu en català i **Abstract en anglès** (200–300 paraules cadascun) i paraules clau / *keywords* (`CA 2.10 (*)`).
- Índex general, índex de taules i índex de figures.

---

## Capítol 1 · Anàlisi del Sector i Necessitats de l'Organització (`RA1`)
- **1.1. Classificació i caracterització de l'empresa client** (`CA 1.1`, `CA 1.2`): Sector, activitat, organigrama i fluxos d'informació departamentals.
- **1.2. Anàlisi de necessitats i oportunitats tecnològiques** (`CA 1.3`, `CA 1.4`): Diagnòstic de la situació inicial a partir de l'estudi de mercat (entrevistes i enquesta, [plantilla](06-estudi-de-mercat.md)), anàlisi DAFO, detecció de punts crítics de negoci i ciberseguretat, i valoració de l'oportunitat de negoci amb una proposta de valor o un model *Lean Canvas* del servei.
- **1.3. Definició i abast del projecte** (`CA 1.5`, `CA 1.6`): Justificació del tipus de projecte escollit, objectius generals/específics i delimitació de l'abast.
- **1.4. Marc normatiu, fiscal, laboral i subvencions** (`CA 1.7`, `CA 1.8`): Compliment legal (RGPD, ENS, LSSI, seguretat industrial/PRL) i estudi d'ajuts o bonificacions aplicables.
- **1.5. Guió metodològic de treball** (`CA 1.9`): Metodologia de gestió del projecte i estructura documental.
- **1.6. Model de negoci i estratègia comercial** (`CA 1.4`, `CA 1.7`): Proposta de valor validada amb clients potencials (entrevistes o enquesta), segment de clients, competència, preus, canals de promoció, forma jurídica de l'empresa que ofereix el servei i escalabilitat (com es replica en altres pimes).
- **1.7. Responsabilitat social empresarial** (`CA 1.7`): Condicions laborals i tipus de contractació, pla d'igualtat i llenguatge no sexista, teletreball i conciliació, i possible contractació de col·lectius amb poca ocupabilitat o cooperació amb entitats d'economia social del territori.
- **1.8. Equip, interdisciplinarietat i col·laboracions** (`CA 1.9`): Rols de l'equip, mòduls i cicles que hi intervenen (p. ex. DAM, DAW, Administració i finances) i empreses o entitats que han col·laborat (entrevistes, validació o lliurament).

---

## Capítol 2 · Disseny de la Solució i Estudi de Viabilitat (`RA2`)
- **2.1. Recopilació de requisits tècnics i funcionals** (`CA 2.1`): Requisits d'usuari, rendiment, disponibilitat, escalabilitat i seguretat.
- **2.2. Estudi de viabilitat tècnica i comparativa d'alternatives** (`CA 2.2`):
  - Arquitectura física i lògica de xarxa (VLANs, adreçament IP, encaminament, WiFi, VPN).
  - Plataforma de virtualització i maquinari de servidor.
  - Sistemes operatius, serveis centrals (AD/LDAP, DNS, DHCP, Web, Fitxers) i contenidors.
  - Arquitectura de ciberseguretat (tallafocs perimetral, segmentació, IDS/IPS, bastionat, còpies de seguretat) i monitoratge.
- **2.3. Objectius tècnics i descomposició en fases (EDT / WBS)** (`CA 2.3`, `CA 2.4`).
- **2.4. Recursos materials, humans i pressupost econòmic** (`CA 2.5`, `CA 2.6`):
  - Llistat detallat de maquinari, programari/llicències i costos d'enginyeria/mà d'obra.
- **2.5. Pla de finançament i anàlisi de rendibilitat** (`CA 2.7`): Fonts de finançament, amortització i retorn de la inversió (ROI / estalvi operatiu).
- **2.6. Documentació de disseny i criteris de qualitat** (`CA 2.8`, `CA 2.9`): Plànols de xarxa, esquemes lògics i estàndards aplicats.
- **2.7. Sostenibilitat de la solució: ambiental, social i ètica** (`CA 2.2`, `CA 2.9`):
    - **Ambiental:** consum elèctric estimat (servidors, xarxa, SAI) i comparativa amb l'alternativa descartada; mesures d'eficiència (virtualització i consolidació, apagada programada, maquinari reacondicionat); cicle de vida i gestió de residus RAEE; petjada de carboni si és possible (p. ex. calculadora de CO₂ de la Cecot).
    - **Social i ètica:** protecció de la privadesa i de les dades personals, accessibilitat per a totes les persones usuàries, bretxa digital, dependència de proveïdors (*vendor lock-in*) i ús responsable de la monitorització i dels registres dels treballadors.
    - **Llarg termini:** vida útil prevista, escalabilitat, mantenibilitat i què passa amb la solució d'aquí a 5–10 anys.
    - **Visió integrada:** com es relacionen les tres dimensions i quins ODS se'n beneficien. El Premi UPC valora explícitament aquests quatre punts.
- **2.8. Fonts tècniques en anglès** (`CA 2.10 (*)`): La comparativa d'alternatives es basa en documentació oficial dels fabricants, RFC o guies internacionals, citades en APA 7.

---

## Capítol 3 · Planificació de l'Execució i Prevenció de Riscos (`RA3`)
- **3.1. Seqüenciació de tasques i diagrama de Gantt** (`CA 3.1`, `CA 3.6`): Dependències entre tasques, camí crític i assignació de recursos per fase.
- **3.2. Logística, permisos i autoritzacions** (`CA 3.2`, `CA 3.3`): Aprovisionament d'equips, finestres de manteniment, talls de servei programats i autoritzacions de direcció/RGPD.
- **3.3. Procediments operatius d'execució (SOP)** (`CA 3.4`, `CA 3.8`): Protocols pas a pas per al muntatge, configuració base, migració de dades i proves de posada en marxa.
- **3.4. Pla de Prevenció de Riscos Laborals (PRL) i gestió ambiental** (`CA 3.5`): Avaluació de riscos específics de la intervenció TIC (risc elèctric, manipulació de càrregues en racks, treball en alçada/fals sostre, PVD, residus RAEE) i EPIs necessaris.
- **3.5. Pressupost d'execució material i control de costos** (`CA 3.7`).
- **3.6. Execució d'una part del projecte al laboratori** (`CA 3.9*`): Part executada i per què s'ha triat, entorn utilitzat i diferències amb la producció, resum de la implantació (xarxa, sistemes, serveis) i comparació entre el temps estimat i el real. El detall va a l'Annex A.

---

## Capítol 4 · Seguiment, Control i Garantia de Qualitat (`RA4`)
- **4.1. Sistema d'avaluació i indicadors de qualitat (KPIs i SLAs)** (`CA 4.1`, `CA 4.2`): Mètriques de disponibilitat, latència, temps de recuperació (RTO/RPO) i seguretat.
- **4.2. Protocol de gestió i registre d'incidències** (`CA 4.3`): Classificació per severitat, flux d'escalat, registre de tiquets, solució i accions correctives.
- **4.3. Procediment de gestió de canvis en recursos i tasques** (`CA 4.4`): Sol·licitud de canvi (RFC), anàlisi d'impacte, aprovació, registre i pla de marxa enrere (*rollback*).
- **4.4. Documentació per a l'avaluació de les tasques i del projecte** (`CA 4.5`): Fulls de seguiment, informes de proves, actes de reunió i informe final.
- **4.5. Participació i avaluació de l'usuari final** (`CA 4.6`): Proves d'acceptació d'usuari (UAT), enquestes de satisfacció i acta de lliurament.
- **4.6. Verificació del compliment del plec de condicions** (`CA 4.7`).
- **4.7. Configuració segura, monitoratge i verificació del sistema implantat** (`CA 4.8*`): Línia de base de seguretat aplicada, mesures de fiabilitat (còpies amb restauració provada), mètriques i llindars del monitoratge amb registres reals, i resultats del pla de proves (funcionals, segmentació, seguretat, recuperació i rendiment).

---

## Capítol 5 · Conclusions
- **5.1. Grau d'assoliment dels objectius:** taula amb cada objectiu de l'apartat 1.3, l'evidència que en demostra l'assoliment (prova, KPI, captura, annex) i l'estat (assolit, parcial o no assolit).
- **5.2. Valoració crítica i limitacions:** què ha funcionat, què no, quines desviacions hi ha hagut respecte al pla (temps, costos, abast) i per què.
- **5.3. Línies de futur:** millores i ampliacions possibles, i com es podria escalar o comercialitzar la solució.
- **5.4. Aprenentatges de l'equip** (opcional): competències adquirides i què es faria diferent.

---

## Bibliografia (Format APA 7a edició)
- Llistat ordenat alfabèticament de totes les fonts citades.

---

## Annexos Tècnics (Execució i Operació al Laboratori)
- **Annex A:** Manual d'implantació i configuració, amb les evidències del desplegament real al taller i els casos de prova (`CA 3.9*`, `CA 3.10*`, `CA 4.8*`).
- **Annex B:** Manual d'administració i manteniment del sistema (`CA 3.10*`).
- **Annex C:** Guia ràpida per a l'usuari final (`CA 3.10*`).
- **Annex D:** Estudi de mercat: registre d'entrevistes i resultats de l'enquesta, sense dades personals ([plantilla](06-estudi-de-mercat.md)).
- **Annex E** *(opcional, per a premis)*: Pla d'empresa autònom, segons el guió de les bases ([com fer-lo](../01-GUIA-METODOLOGICA/04-documentacio-per-a-premis.md#3-del-guio-del-pla-dempresa-de-les-bases-a-la-memoria)).
- **Annex F** *(opcional)*: Vídeo de presentació de 2–3 minuts (enllaç o fitxer).
