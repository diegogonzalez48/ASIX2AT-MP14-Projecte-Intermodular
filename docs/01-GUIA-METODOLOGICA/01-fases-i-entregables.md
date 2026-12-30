# 📅 Fases de Desenvolupament, Calendari i Entregables (198 hores)

El mòdul té una durada total de **198 hores (6 hores setmanals × 33 setmanes)** distribuïdes en **4 fites progressives** que s'alineen amb el desplegament pràctic dels mòduls tècnics de 2n d'ASIX dins de l'ABP sincronitzat.

> **Calendari proposat per al curs 2026–2027.** Les setmanes es compten des de l'inici de curs (T1: setmanes 1–12; T2: 13–23; T3: 24–33). Les dates concretes de lliurament es publiquen a l'aula virtual.

## Modalitat de treball

- **Equips de 2 o 3 persones** amb rols definits a l'avantprojecte (xarxa, sistemes i serveis, seguretat i qualitat). Amb el vistiplau del professorat, es pot treballar individualment.
- **Origen del repte:** l'organització simulada de l'ABP de 2n curs, o bé una proposta d'una empresa o entitat de l'entorn (amb un interlocutor que validi les necessitats i rebi el lliurament final).
- Cada membre manté un **diari de projecte** setmanal (vegeu la [graella de seguiment individual](../03-AVALUACIO-I-RUBRIQUES/rubrica-seguiment-individual.md)).

## Calendari de fites

[![Les quatre fites del curs sobre les 33 setmanes, amb els lliuraments E1 a E4, la memòria i la defensa](../assets/images/fites-curs.svg){ width="800" loading=lazy }](../assets/images/fites-curs.svg)

| Fita | Setmanes | Hores | RA | Lliurament | Connexió amb l'ABP |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **1 · Avantprojecte i anàlisi** | 1 – 5 | 30 h | RA1 | Avantprojecte + Capítol 1 (setm. 5) | Presentació de l'organització simulada; xarxa d'aula i Proxmox en marxa (0370, 0374). |
| **2 · Disseny i estudi econòmic** | 6 – 12 | 42 h | RA2 | Capítol 2 + pressupost (setm. 12) | Pla d'adreçament i commutadors (0370), directori i DNS (0374, 0375). |
| **3 · Planificació, PRL i qualitat** | 13 – 23 | 66 h | RA3 + RA4 | Capítols 3 i 4 (setm. 23) | VLAN, encaminament, DHCP amb relay i correu (0370, 0375); bastionat (C037). |
| **4 · Validació, documentació i defensa** | 24 – 33 | 60 h | RA1–RA4 | Memòria definitiva i annexos (setm. 31) · Defensa (setm. 32–33) | OSPF, NAT i perímetre, monitoratge (0370); auditoria i forense (C038). |

## Fita 1 · Avantprojecte i Anàlisi del Sector (`RA1`)
- **Objectiu:** Definir l'organització client, identificar-ne les mancances tecnològiques i de ciberseguretat, valorar l'oportunitat de negoci i determinar el marc legal, fiscal i d'ajuts aplicables.
- **Entregable:** Fitxa d'avantprojecte ([plantilla](../02-PLANTILLES-PROJECTE/00-avantprojecte-proposta.md)) + Capítol 1 de la memòria.
- **Criteris d'avaluació coberts:** `CA 1.1` a `CA 1.9`.

## Fita 2 · Disseny Arquitectònic i Estudi Econòmic (`RA2`)
- **Objectiu:** Dissenyar la solució tècnica completa (topologia de xarxa, virtualització, sistemes operatius, serveis, seguretat perimetral i monitoratge), justificant-ne la viabilitat tècnica, econòmica i ambiental.
- **Entregable:** Capítol 2 de la memòria + Full de càlcul de pressupost i finançament ([plantilla](../02-PLANTILLES-PROJECTE/02-pressupost-i-financament.md)).
- **Criteris d'avaluació coberts:** `CA 2.1` a `CA 2.9` i `CA 2.10 (*)` (documentació en anglès).

## Fita 3 · Planificació d'Execució, PRL i Qualitat (`RA3` + `RA4`)
- **Objectiu:** Establir el pla d'intervenció detallat (diagrama de Gantt, procediments operatius, permisos i Prevenció de Riscos Laborals) i els mecanismes de seguiment, qualitat (KPI/SLA), gestió d'incidències i control de canvis.
- **Entregable:** Capítols 3 i 4 de la memòria ([pla d'execució i PRL](../02-PLANTILLES-PROJECTE/03-pla-execucio-i-prl.md) · [pla de qualitat](../02-PLANTILLES-PROJECTE/04-pla-qualitat-i-sla.md)).
- **Criteris d'avaluació coberts:** `CA 3.1` a `CA 3.8` i `CA 4.1` a `CA 4.7`.

## Fita 4 · Validació Tècnica, Documentació Final i Defensa Oral (`RA1–RA4` + Annexos)
- **Objectiu:** Consolidar la memòria definitiva amb els annexos d'implantació real al taller (manual d'administrador, guia d'usuari i evidències de funcionament: registres de monitoratge, tiquets i RFC reals) i defensar el projecte davant el tribunal docent.
- **Entregable:** Memòria definitiva en format PDF + Presentació visual + Defensa oral (15 minuts + 5 minuts de preguntes tècniques).

## Premis i concursos (opcional)

Els equips que ho vulguin poden presentar el projecte a concursos externs, com els Premis Noves i Nous Professionals de Terrassa (termini habitual al maig). La versió per al concurs es prepara a les setmanes 31–32, a partir de la memòria definitiva. Vegeu [Premis i concursos](../04-RECURSOS-I-EXEMPLES/premis-i-concursos.md) i la [guia de documentació per a premis](04-documentacio-per-a-premis.md).

La qualificació de cada lliurament i del mòdul es descriu a [Avaluació i qualificació](../03-AVALUACIO-I-RUBRIQUES/qualificacio.md).
