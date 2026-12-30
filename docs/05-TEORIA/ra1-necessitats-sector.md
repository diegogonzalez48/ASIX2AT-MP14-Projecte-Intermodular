# RA1. Identifica necessitats del sector productiu, relacionant-les amb projectes tipus que puguin satisfer-les

> **On s'aplica:** [Avantprojecte](../02-PLANTILLES-PROJECTE/00-avantprojecte-proposta.md), [Estudi de mercat](../02-PLANTILLES-PROJECTE/06-estudi-de-mercat.md) i capítol 1 de la [memòria](../02-PLANTILLES-PROJECTE/01-memoria-tecnica.md).

Tot projecte neix d'una necessitat. Abans de dissenyar res, cal saber **per a qui** es fa, **quin problema** resol i **per què** aquell problema val la pena resoldre'l. Aquest RA tracta d'aquesta primera fase: conèixer el sector, les empreses que el formen, què necessiten, quines oportunitats hi ha, quin tipus de projecte respon a cada necessitat i quines obligacions legals i quins ajuts l'envolten.

---

## 1.1 Classifica les empreses del sector per les seves característiques organitzatives i el tipus de producte o servei que ofereixen

### El sector de les tecnologies de la informació

En un projecte d'administració de sistemes hi ha dos «sectors» que cal distingir:

- **El sector del client:** l'activitat de l'empresa on es farà el projecte (indústria, comerç, salut, administració pública, educació…). Determina les necessitats, la normativa i el pressupost.
- **El sector del proveïdor:** les empreses de serveis TIC que fan projectes com el vostre (integradors, consultores, proveïdors de serveis gestionats). És el sector on treballareu i amb el qual competireu.

### Criteris de classificació

| Criteri | Classes | Per què importa al projecte |
| :--- | :--- | :--- |
| **Mida** (Recomanació 2003/361/CE) | Microempresa (menys de 10 persones i fins a 2 M€ de facturació o balanç), petita (menys de 50 i fins a 10 M€), mitjana (menys de 250 i fins a 50 M€ de facturació o 43 M€ de balanç), gran | Pressupost disponible, personal TIC propi, ajuts als quals pot optar |
| **Activitat econòmica** (CNAE-2025) | Sector primari, indústria, construcció, serveis | Normativa específica i criticitat dels sistemes |
| **Forma jurídica** | Persona autònoma, societat limitada, societat anònima, cooperativa, societat laboral, entitat sense ànim de lucre, administració pública | Com contracta, qui decideix i quines obligacions té |
| **Àmbit** | Local, nacional, internacional | Sedes remotes, connectivitat, idiomes, normativa de diversos països |
| **Producte o servei** | Béns físics, serveis, producte digital | Quins sistemes són crítics per al negoci |
| **Dependència tecnològica** | Baixa, mitjana, alta (el negoci és digital) | Impacte d'una aturada i prioritat de la seguretat |

### Tipus d'empreses del sector TIC (proveïdors)

| Tipus | Què ofereix | Exemple de projecte |
| :--- | :--- | :--- |
| **Integrador de sistemes** | Disseny i implantació d'infraestructures (xarxa, servidors, virtualització) | Renovació de la xarxa d'una pime |
| **Proveïdor de serveis gestionats (MSP)** | Manteniment continuat amb quota mensual i SLA | Supervisió 24×7 i còpies de seguretat |
| **Proveïdor de serveis de seguretat gestionats (MSSP)** | Monitoratge de seguretat, resposta a incidents, SOC | SIEM i resposta a incidents per a diverses empreses |
| **Consultoria** | Diagnosi, auditoria, plans directors | Auditoria de ciberseguretat i pla d'adequació a l'ENS |
| **Proveïdor de núvol i allotjament** | Infraestructura i plataformes com a servei | Migració de servidors al núvol |
| **Distribuïdor o revenedor** | Venda de maquinari i llicències, sovint amb instal·lació | Subministrament i posada en marxa d'equips |

---

## 1.2 Caracteritza les empreses tipus indicant-ne l'estructura organitzativa i les funcions de cada departament

### Estructures organitzatives

| Estructura | Com és | Avantatges | Inconvenients |
| :--- | :--- | :--- | :--- |
| **Simple** | La direcció ho decideix tot; pocs nivells | Àgil, comunicació directa | Depèn d'una persona; no escala |
| **Funcional** | Departaments per funció (comercial, producció, administració, TIC) | Especialització | Comunicació lenta entre departaments |
| **Divisional** | Divisions per producte, client o territori | Cada divisió és autònoma | Duplicació de recursos |
| **Matricial** | Les persones depenen d'un departament i d'un projecte alhora | Bona per a projectes | Dos caps; conflictes de prioritats |
| **Per projectes** | L'organització s'agrupa al voltant dels projectes | Focalització en el client | Inestabilitat quan acaba el projecte |

L'**organigrama** representa aquesta estructura: caixes per als càrrecs o departaments i línies per a les relacions de dependència. A la memòria serveix per mostrar **qui decideix** (qui aprovarà el projecte), **qui fa servir** els sistemes (usuaris) i **qui els manté** (personal TIC o proveïdor extern).

### Funcions dels departaments i necessitats TIC

| Departament | Funcions | Necessitats TIC típiques | Dades sensibles |
| :--- | :--- | :--- | :--- |
| **Direcció** | Estratègia, decisions, relació amb socis | Informes, accés remot segur, mòbil | Estratègia, finances |
| **Administració i finances** | Comptabilitat, facturació, impostos, tresoreria | ERP, banca electrònica, factura electrònica | Dades bancàries i fiscals |
| **Recursos humans** | Selecció, nòmines, formació, PRL | Portal de l'empleat, nòmines | Dades personals i de salut |
| **Comercial i màrqueting** | Vendes, clients, comunicació | CRM, web, comerç electrònic, correu | Dades de clients |
| **Producció o operacions** | Fabricació o prestació del servei | Sistemes de planta (OT), control de qualitat, logística | Secrets industrials |
| **Sistemes d'informació (TIC)** | Infraestructura, suport, seguretat | Monitoratge, còpies, gestió d'incidències | Credencials, configuracions |

### Fluxos d'informació

A més de l'organigrama, cal entendre **com circula la informació**: qui genera cada dada, on es desa, qui la consulta i qui la modifica. Un diagrama de fluxos senzill (departament → sistema → departament) permet detectar punts únics de fallada, dades duplicades i accessos que no caldrien.

---

## 1.3 Identifica les necessitats més demandades a les empreses

### Fonts per conèixer les necessitats

| Font | Què aporta |
| :--- | :--- |
| **Entrevistes** amb la direcció i els usuaris | Problemes reals, prioritats i pressupost |
| **Observació** i **inventari** dels sistemes | Situació objectiva: equips, versions, configuracions |
| **Enquestes** | Dades de moltes persones, comparables |
| **Estudis sectorials** (observatoris, agències de ciberseguretat, instituts d'estadística) | Context del sector i tendències |
| **Normativa** que afecta el client | Necessitats obligatòries (no opcionals) |

### Necessitats més habituals en administració de sistemes

- **Continuïtat del servei:** reduir aturades (redundància, alta disponibilitat, monitoratge).
- **Protecció de les dades:** còpies de seguretat verificades i pla de recuperació.
- **Ciberseguretat:** protecció davant de programari de segrest (*ransomware*), pesca (*phishing*) i accessos no autoritzats; autenticació multifactor; segmentació.
- **Treball remot segur:** VPN, accés a aplicacions des de fora.
- **Centralització:** directori d'usuaris únic, gestió centralitzada d'equips.
- **Compliment normatiu:** protecció de dades, seguretat de la informació.
- **Renovació tecnològica:** sistemes fora de suport que ja no reben actualitzacions de seguretat.
- **Reducció de costos:** consolidació de servidors amb virtualització, pas al núvol, eficiència energètica.

### Diagnosi de la situació inicial

La necessitat es formula a partir de la **diferència entre la situació actual i la desitjada**. Una manera ordenada de fer-ho és l'**anàlisi DAFO**:

| | Positiu | Negatiu |
| :--- | :--- | :--- |
| **Intern** (de l'empresa) | **Fortaleses** | **Debilitats** |
| **Extern** (de l'entorn) | **Oportunitats** | **Amenaces** |

!!! tip "Necessitat, no solució"
    Una necessitat es formula sense dir com es resoldrà: «el personal no pot treballar quan cau el servidor» és una necessitat; «instal·lar un clúster» ja és una solució. Separar-les evita escollir la tecnologia abans d'entendre el problema.

---

## 1.4 Valora les oportunitats de negoci previsibles al sector

### Què és una oportunitat de negoci

Una oportunitat és una **necessitat que encara no està ben resolta** i per la qual algú està disposat a pagar. Per valorar-la cal respondre:

1. **Hi ha prou clients?** Quantes empreses tenen aquesta necessitat (mida del mercat).
2. **Pagaran?** Disposició a pagar i pressupost habitual.
3. **Qui més ho ofereix?** Competència i què la diferencia.
4. **Durarà?** Si la necessitat és creixent (p. ex. per una normativa nova) o passatgera.

### Eines per analitzar l'entorn

| Eina | Què analitza |
| :--- | :--- |
| **PESTEL** | Entorn general: factors polítics, econòmics, socials, tecnològics, ecològics i legals |
| **Cinc forces de Porter** | Competència al sector: rivals, nous competidors, substituts, poder de clients i de proveïdors |
| **Lean Canvas / Business Model Canvas** | Model de negoci en una pàgina: problema, segment de clients, proposta de valor, solució, canals, ingressos, costos, mètriques i avantatge |
| **Entrevistes de problema** | Valida que la necessitat existeix abans de construir la solució |

### Tendències que generen oportunitats en sistemes i ciberseguretat

- **Normativa de ciberseguretat** més exigent (directiva europea NIS2, que a finals de 2026 Espanya encara no havia transposat; Esquema Nacional de Seguretat per al sector públic i els seus proveïdors).
- **Serveis gestionats:** moltes pimes no poden tenir personal TIC propi i prefereixen pagar una quota.
- **Núvol híbrid** i migracions.
- **Fi de suport** de sistemes operatius i aplicacions, que obliga a renovar.
- **Intel·ligència artificial** aplicada a la detecció d'amenaces i a l'automatització.
- **Sostenibilitat:** eficiència energètica dels CPD i allargament de la vida útil dels equips.

---

## 1.5 Identifica el tipus de projecte requerit per donar resposta a les demandes previstes

### Tipologia de projectes TIC

| Tipus de projecte | Respon a | Resultat |
| :--- | :--- | :--- |
| **Implantació** (nova infraestructura) | Empresa nova, ampliació, sistemes inexistents | Sistema en funcionament i documentat |
| **Migració** | Sistemes obsolets, canvi de plataforma, pas al núvol | Dades i serveis traslladats sense pèrdues |
| **Consolidació i virtualització** | Molts servidors, costos alts | Menys equips, més eficiència |
| **Bastionatge (*hardening*)** i seguretat | Riscos de ciberseguretat | Sistemes configurats segons guies de referència |
| **Alta disponibilitat i continuïtat** | Aturades que costen diners | Redundància, pla de recuperació provat |
| **Auditoria i consultoria** | Desconeixement de l'estat real, compliment normatiu | Informe amb troballes i pla d'acció |
| **Servei gestionat** | Falta de personal TIC | Contracte de manteniment amb SLA |
| **Automatització** | Tasques repetitives, errors humans | Guions, infraestructura com a codi |

### Relacionar necessitat i projecte

[![De la queixa a la necessitat, el requeriment, la solució i la prova](../assets/images/necessitat-prova.svg){ width="800" loading=lazy }](../assets/images/necessitat-prova.svg)

Una **matriu de traçabilitat** relaciona cada necessitat detectada amb la part del projecte que la resol. Permet comprovar que **no queda cap necessitat sense resposta** i que **no hi ha cap part del projecte que no respongui a cap necessitat** (sobredimensionament).

| Necessitat | Part del projecte que la resol | Com es comprovarà |
| :--- | :--- | :--- |
| *N1: aturades quan cau el servidor* | *Virtualització amb alta disponibilitat* | *Prova d'aturada controlada d'un node* |
| *N2: còpies no provades* | *Pla de còpies 3-2-1 amb restauració trimestral* | *Registre de restauracions* |

---

## 1.6 Determina les característiques específiques del projecte segons els requeriments

### Requeriments

Els **requeriments** són les condicions que ha de complir la solució. Es classifiquen en:

| Tipus | Descripció | Exemple |
| :--- | :--- | :--- |
| **Funcionals** | Què ha de fer el sistema | «Els usuaris han d'accedir als fitxers des de casa» |
| **No funcionals** | Com ho ha de fer: rendiment, disponibilitat, seguretat, escalabilitat, mantenibilitat | «Disponibilitat mensual del 99,5 %», «autenticació multifactor» |
| **Restriccions** | Límits que no es poden canviar | Pressupost màxim, data límit, maquinari existent, normativa |

### Bons requeriments

Un requeriment ben escrit és **clar** (una sola interpretació), **verificable** (es pot comprovar amb una prova), **necessari** (respon a una necessitat) i **assolible** (amb els recursos disponibles). «El sistema ha de ser ràpid» no és verificable; «la càrrega de la intranet ha de durar menys de 2 segons amb 50 usuaris simultanis» sí que ho és.

### Priorització

El mètode **MoSCoW** classifica els requeriments en: **Must** (imprescindibles), **Should** (importants), **Could** (desitjables si hi ha temps) i **Won't** (fora d'aquest projecte). Ajuda a definir l'abast i a negociar quan el pressupost no arriba.

---

## 1.7 Determina les obligacions fiscals, laborals i de prevenció de riscos i les seves condicions d'aplicació

### Obligacions fiscals

| Obligació | En què consisteix | Qui hi està obligat |
| :--- | :--- | :--- |
| **Alta censal** (model 036; el 037 simplificat es va suprimir el febrer de 2025) | Declarar l'inici de l'activitat a l'Agència Tributària | Tota persona o empresa que comença una activitat |
| **Impost sobre activitats econòmiques (IAE)** | Impost municipal per exercir una activitat | Alta obligatòria; n'estan exemptes les persones físiques i les empreses que facturen menys d'1 milió d'euros |
| **IVA** | Impost sobre el consum que es repercuteix a les factures (tipus general del 21 %) i es liquida trimestralment | Empreses i professionals |
| **IRPF** | Impost sobre la renda de les persones físiques; les empreses hi practiquen retencions (nòmines, professionals) | Persones autònomes; retencions, totes les empreses |
| **Impost sobre societats** | Impost sobre els beneficis de les societats | Societats (SL, SA, cooperatives…) |
| **Facturació** | Requisits de les factures, **factura electrònica** entre empreses (RD 238/2026) i programes adaptats a **VERI\*FACTU** (RD 1007/2023); vegeu el calendari a sota | Empreses i professionals |

!!! info "Calendari de facturació (desembre de 2026)"
    - **Factura electrònica entre empreses:** obligatòria des del 6 d'octubre de 2027 per a les que facturen més de 8 milions d'euros, i des del 6 d'octubre de 2028 per a la resta.
    - **Programes adaptats a VERI\*FACTU:** abans del 6 d'octubre de 2028. Ho fixa el Reial decret llei 43/2026 (BOE del 25 de novembre), convalidat pel Congrés el 22 de desembre de 2026.

    Aquests terminis s'han ajornat diverses vegades: **comproveu-los al BOE** abans de citar-los a la memòria.

### Obligacions laborals

- **Seguretat Social:** inscripció de l'empresa, alta de les persones treballadores abans que comencin i cotització mensual. Les persones autònomes cotitzen al règim especial (RETA) segons els seus rendiments.
- **Contracte de treball** per escrit amb la modalitat adequada (indefinit, temporal per circumstàncies de la producció o per substitució, formatiu).
- **Conveni col·lectiu aplicable:** fixa salaris mínims, jornada, categories i drets. Per a les empreses de serveis TIC, és habitual el **XIX Conveni col·lectiu estatal d'empreses de consultoria, tecnologies de la informació i estudis de mercat i de l'opinió pública** (vigent del 2025 al 2027), que inclou una àrea professional específica de ciberseguretat.
- **Registre de jornada**, **pla d'igualtat** (obligatori a partir de 50 persones treballadores) i **protocol contra l'assetjament**.

### Obligacions de prevenció de riscos laborals

La **Llei 31/1995 de prevenció de riscos laborals** obliga l'empresa a **avaluar els riscos**, **planificar la prevenció**, **formar i informar** les persones treballadores, proporcionar **equips de protecció** i fer **vigilància de la salut**. En projectes TIC són especialment rellevants:

| Norma | Àmbit |
| :--- | :--- |
| **RD 39/1997** (Reglament dels serveis de prevenció) | Modalitats d'organització de la prevenció |
| **RD 488/1997** | Treball amb pantalles de visualització de dades |
| **RD 486/1997** | Llocs de treball (il·luminació, temperatura, espai) |
| **RD 487/1997** | Manipulació manual de càrregues (racks, servidors, SAI) |
| **RD 614/2001** | Risc elèctric (les intervencions en instal·lacions elèctriques només les pot fer personal qualificat) |
| **RD 171/2004** | Coordinació d'activitats empresarials (quan treballeu a les instal·lacions del client) |

### Altres obligacions que afecten els projectes de sistemes

- **Protecció de dades:** Reglament general de protecció de dades (RGPD) i Llei orgànica 3/2018 (LOPDGDD). Si el projecte accedeix a dades personals del client, cal un **contracte d'encàrrec del tractament**.
- **Ciberseguretat:** Esquema Nacional de Seguretat (Reial decret 311/2022) per al sector públic i els seus proveïdors; directiva NIS2 per a entitats essencials i importants (pendent de llei de transposició a finals de 2026: comproveu-ne l'estat).
- **Serveis de la societat de la informació:** Llei 34/2002 (LSSI), si el projecte inclou serveis web o comerç electrònic.
- **Residus d'aparells elèctrics i electrònics (RAEE):** els equips retirats s'han de gestionar per un gestor autoritzat.

---

## 1.8 Identifica possibles ajuts o subvencions per a la incorporació de les noves tecnologies de producció o de servei proposades

### Tipus d'ajuts

| Tipus | Característiques |
| :--- | :--- |
| **Subvenció a fons perdut** | No es retorna; sol exigir justificar la despesa |
| **Préstec bonificat o participatiu** | Es retorna, amb interès baix o vinculat als resultats |
| **Deduccions fiscals** | Rebaixa d'impostos per inversions en R+D+I o digitalització |
| **Bonificacions a la contractació** | Rebaixa de les cotitzacions per contractar determinats col·lectius |
| **Bons o vals tecnològics** | Import per contractar serveis a proveïdors adherits |

### Organismes que convoquen ajuts de digitalització i ciberseguretat

- **Unió Europea:** fons de recuperació i fons FEDER, que gestionen el govern i les comunitats autònomes.
- **Administració General de l'Estat:** programes de Red.es (com el **Kit Digital**, les convocatòries originals del qual es van tancar el 31 d'octubre de 2025, i el **Kit Consulting**), ENISA (préstecs participatius) i CDTI (innovació).
- **Generalitat de Catalunya:** ACCIÓ (agència per a la competitivitat de l'empresa) i Agència de Ciberseguretat de Catalunya.
- **Administració local:** ajuntaments i diputacions, sovint amb programes d'emprenedoria.

### Com valorar un ajut

1. **Requisits:** mida de l'empresa, sector, territori, que no tingui deutes amb Hisenda ni amb la Seguretat Social.
2. **Despeses subvencionables:** què cobreix (maquinari, programari, consultoria) i què no.
3. **Terminis:** de sol·licitud, d'execució i de justificació.
4. **Règim de *minimis*:** límit d'ajuts públics que pot rebre una empresa: amb caràcter general, 300.000 € en tres anys (Reglament UE 2023/2831).
5. **Vigència:** els programes canvien cada any. Cal citar la **convocatòria concreta** i comprovar que és oberta.

---

## 1.9 Elabora el guió de treball que es seguirà per l'elaboració del projecte

### Què és el guió de treball

El guió de treball és el **pla per fer el projecte** (no el pla d'execució al client, que es veu al RA3). Defineix les fases d'elaboració, els lliuraments, les eines i com s'organitza l'equip.

### Metodologies de gestió de projectes

| Metodologia | Com funciona | Quan és adequada |
| :--- | :--- | :--- |
| **Predictiva (en cascada)** | Fases seqüencials: anàlisi, disseny, execució, tancament; tot es planifica al principi | Abast clar i estable, com la majoria d'implantacions d'infraestructura |
| **Àgil (Scrum, Kanban)** | Iteracions curtes amb lliuraments parcials i revisió constant | Abast canviant, molta incertesa |
| **Híbrida** | Planificació general predictiva i execució per iteracions | Projectes educatius i molts projectes reals |

### Contingut mínim d'un guió de treball

1. **Fases i lliuraments** amb dates (fites).
2. **Estructura documental:** quins documents es faran i amb quina plantilla.
3. **Organització de l'equip:** rols, responsabilitats i com es prenen decisions.
4. **Eines:** control de versions (Git), gestió de tasques (taulers Kanban, gestors de tiquets), documentació compartida.
5. **Comunicació:** reunions de seguiment, actes i canals.
6. **Gestió de riscos del propi projecte:** retards, absències, pèrdua de fitxers.

---

## Aprofundiment

### De la queixa a la necessitat

El client gairebé mai no formula una necessitat: es queixa o demana un producte. La feina és **preguntar fins a arribar a la necessitat**.

| El que diu el client | Què és | Pregunta útil | Necessitat |
| :--- | :--- | :--- | :--- |
| «Volem un servidor nou» | Solució | Què no podeu fer ara? | Els fitxers compartits han d'estar disponibles tota la jornada |
| «Internet va fatal» | Símptoma | Quan, a qui i fent què? | Les videotrucades amb clients no s'han de tallar |
| «Necessitem estar al núvol» | Moda | Què espereu guanyar-hi? | El personal comercial ha de treballar des de fora |
| «Fem còpies, crec» | Risc | Quan vau restaurar per última vegada? | Poder recuperar la feina d'ahir en menys de 4 hores |

Una necessitat ben escrita **no anomena cap tecnologia**. Si la frase conté un producte, encara és una solució.

### Guió per a l'entrevista de diagnosi

1. **Negoci:** què fa l'empresa? Què passa si s'aturen els sistemes una hora? I un dia?
2. **Actius:** quins equips, serveis i dades hi ha? Qui els administra?
3. **Dolor:** quines tres coses us fan perdre més temps?
4. **Seguretat:** hi ha hagut incidents? Qui té accés a què? Què passa quan algú plega?
5. **Futur:** quanta gent sereu d'aquí a tres anys? Obrireu seus?
6. **Límits:** pressupost, terminis, normativa, coses que no es poden tocar.

S'entrevista com a mínim **qui decideix, qui administra i qui fa servir** els sistemes: solen explicar tres realitats diferents.

### Posar xifres a la necessitat

Un problema amb un cost convenç; una opinió, no. **Cost d'una aturada:**

> Persones afectades × cost horari × hores + marge perdut + cost de recuperació

Una distribuïdora de 22 persones es queda sis hores sense ERP: 22 × 24 €/h × 6 h = 3.168 €, més 1.800 € de marge de comandes perdudes: **4.968 €** per incident. Amb dos incidents l'any, uns 9.900 €. Això dona un ordre de magnitud del que és raonable invertir per evitar-ho.

Cal dir d'on surt cada xifra (dada del client, registre d'incidències, estimació pròpia) i ser prudent: potser no tothom està aturat del tot. Amb un 60 % d'afectació, el cost laboral baixa a 1.901 €.

### Cas complet: de la necessitat al projecte

| Pas | Exemple |
| :--- | :--- |
| Empresa | Clínica veterinària, 14 persones, dues seus |
| Símptoma | «A la segona seu no veiem les fitxes fins a l'endemà» |
| Necessitat | Consultar i actualitzar la història clínica des de les dues seus en temps real |
| Requeriments funcionals | Accés simultani; registre de qui modifica què |
| Requeriments no funcionals | Disponibilitat del 99,5 % en horari d'obertura; recuperació en menys de 4 h; trànsit xifrat |
| Restriccions | 12.000 € i sense aturar la consulta |
| Tipus de projecte | Integració i seguretat: interconnexió de seus, servidor central i còpies |
| Normativa | RGPD (dades dels propietaris), contracte d'encàrrec del tractament, coordinació preventiva |
| **Fora de l'abast** | Canviar el programa de gestió |

### Requeriments: de vague a verificable

| Vague | Verificable |
| :--- | :--- |
| «Ha d'anar ràpid» | Obrir una fitxa triga menys de 2 s amb 15 usuaris simultanis |
| «Ha de ser segur» | Tots els accessos remots exigeixen doble factor; es comprova amb un compte de prova |
| «Que no es perdin dades» | RPO d'1 hora i RTO de 4 hores, demostrats amb una restauració trimestral |
| «Fàcil de fer servir» | Una persona nova crea una fitxa en menys de 5 minuts amb la guia |

Prova ràpida: **si no sabeu quina prova faríeu per demostrar-ho, el requeriment encara és vague.**

### DAFO que serveix per a alguna cosa

El DAFO acaba amb el **CAME**: què es fa amb cada element.

| Element | Acció | Exemple (equip de quatre estudiants) |
| :--- | :--- | :--- |
| Debilitat | **Corregir** | Poca experiència en atenció al client → assajar les entrevistes |
| Amenaça | **Afrontar** | Grans proveïdors amb preus baixos → oferir proximitat i servei en català |
| Fortalesa | **Mantenir** | Coneixement de programari lliure → documentar-lo com a valor |
| Oportunitat | **Explotar** | Pimes que han de millorar la seguretat → oferta tancada i entenedora |

Debilitats i fortaleses són **internes** (hi podem influir); amenaces i oportunitats, **externes**.

## Glossari

| Terme | Definició |
| :--- | :--- |
| **CNAE** | Classificació nacional d'activitats econòmiques |
| **DAFO** | Anàlisi de debilitats, amenaces, fortaleses i oportunitats |
| **MSP / MSSP** | Proveïdor de serveis gestionats / de serveis de seguretat gestionats |
| **MoSCoW** | Mètode de priorització de requeriments (*must*, *should*, *could*, *won't*) |
| **PESTEL** | Anàlisi de l'entorn general (polític, econòmic, social, tecnològic, ecològic i legal) |
| **Proposta de valor** | Benefici concret que obté el client i que el diferencia de les alternatives |
| **Requeriment no funcional** | Condició sobre com funciona el sistema (rendiment, seguretat, disponibilitat) |
| ***Minimis*** | Límit d'ajuts públics que pot rebre una empresa en un període de tres anys |
| **Matriu de traçabilitat** | Taula que relaciona necessitats, requeriments i parts del projecte |

## Autoavaluació

Intenteu respondre abans d'obrir la resposta. En les preguntes obertes, la resposta és un **model**: n'hi pot haver d'altres d'igual de bones.

??? question "1. Classifica una empresa de 35 persones que fabrica envasos i factura 8 M€ l'any. Quin tipus de pime és i quines necessitats TIC és probable que tingui?"
    És una empresa **petita**: menys de 50 persones i fins a 10 M€ de facturació (la mitjana arriba a 250 persones). És industrial, del sector secundari.

    Necessitats probables: ERP amb gestió d'estocs i producció, xarxa segmentada entre oficina i planta, còpies i recuperació, accés remot segur per a comercials i per al fabricant de la maquinària, factura electrònica i protecció contra el programari de segrest. Cal **confirmar-les** amb l'entrevista.

??? question "2. Escriu una necessitat i, a continuació, dues solucions diferents que la podrien resoldre. Per què és important separar-les?"
    **Necessitat:** «Si s'espatlla el servidor, hem de recuperar la feina en menys de quatre hores.»

    **Solució 1:** còpies d'imatge a un equip local i a un segon lloc, amb un servidor de reserva. **Solució 2:** traslladar el servei a un proveïdor de núvol amb rèplica.

    Separar-les permet comparar alternatives amb els mateixos criteris. Si es comença per la solució, no es pot demostrar que és la millor.

??? question "3. Fes l'anàlisi DAFO d'una gestoria amb 12 persones que encara fa còpies de seguretat en un disc USB."
    - **Debilitats:** còpies manuals, en un sol suport, connectat a l'equip; cap prova de restauració; dependència d'una persona.
    - **Amenaces:** programari de segrest, robatori o incendi, obligacions del RGPD, terminis fiscals que no es poden ajornar.
    - **Fortaleses:** plantilla petita, fàcil de formar; clientela fidel; volum de dades moderat.
    - **Oportunitats:** ajuts a la digitalització; factura electrònica com a servei nou per als clients.

    Acció prioritària: còpies automàtiques amb una còpia fora de l'oficina i una de desconnectada, i una prova de restauració.

??? question "4. Converteix el requeriment «el correu ha de ser segur» en dos requeriments verificables."
    1. «Tots els usuaris accedeixen al correu amb un segon factor. Es comprova intentant entrar només amb la contrasenya: l'accés s'ha de denegar.»
    2. «El domini publica SPF, DKIM i una política DMARC de quarantena o rebuig. Es comprova amb una consulta DNS i enviant un missatge falsificat de prova, que no ha d'arribar a la safata d'entrada.»

??? question "5. Quines obligacions de prevenció de riscos s'apliquen quan el vostre equip treballa al CPD d'un client? Quina norma regula la coordinació amb el client?"
    Avaluar els riscos i planificar la prevenció, formar i informar qui hi intervé, i donar equips de protecció (Llei 31/1995). Al CPD: risc elèctric (RD 614/2001), càrregues (RD 487/1997), soroll, fred i sistema d'extinció per gas.

    La **coordinació amb el client** la regula el **RD 171/2004**: les dues empreses s'intercanvien informació sobre riscos i mesures **abans** de començar.

??? question "6. On buscaries si hi ha ajuts vigents per a la ciberseguretat d'una pime a Catalunya? Quines quatre coses comprovaries d'un ajut abans de proposar-lo?"
    A la web d'**ACCIÓ** i de l'Agència de Ciberseguretat de Catalunya, a **INCIBE** i Red.es, i a la Base de Dades Nacional de Subvencions.

    Quatre comprovacions: que la convocatòria estigui **oberta**; que l'empresa compleixi els **requisits** (mida, sector, territori, sense deutes); que les despeses siguin **subvencionables** i no s'hagin fet abans del permès; i els **terminis i la compatibilitat** amb altres ajuts (*minimis*).

## Relació amb el projecte

| Criteri | On es treballa |
| :--- | :--- |
| 1.1 – 1.2 | Avantprojecte, apartat 2 · Memòria 1.1 |
| 1.3 – 1.4 | Estudi de mercat · Avantprojecte, apartat 3 · Memòria 1.2 i 1.6 |
| 1.5 – 1.6 | Avantprojecte, apartats 3–4 · Memòria 1.3 |
| 1.7 – 1.8 | Avantprojecte, apartat 5 · Memòria 1.4 i 1.7 |
| 1.9 | Avantprojecte, apartat 6 · Memòria 1.5 |
