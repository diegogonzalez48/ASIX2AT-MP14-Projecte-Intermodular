# RA4. Defineix els procediments per al seguiment i control en l'execució del projecte, justificant la selecció de variables i instruments emprats

> **On s'aplica:** capítol 4 de la [memòria](../02-PLANTILLES-PROJECTE/01-memoria-tecnica.md) i plantilla del [pla de qualitat i SLA](../02-PLANTILLES-PROJECTE/04-pla-qualitat-i-sla.md).

Cap projecte no s'executa exactament com es va planificar. El **seguiment i control** consisteix a mesurar contínuament què passa, comparar-ho amb el pla, detectar desviacions i corregir-les. Aquest RA demana definir **com** es farà: quins procediments, quines variables es mesuraran, amb quins instruments i per què s'han triat. Inclou la gestió de les incidències i dels canvis, la documentació de l'avaluació, la participació de les persones usuàries i el compliment del plec de condicions.

---

## 4.1 Defineix el procediment d'avaluació de les tasques o intervencions

### El cicle de seguiment

El seguiment és periòdic i segueix sempre els mateixos passos:

1. **Recollir dades** de l'avanç real: tasques acabades, hores dedicades, costos, incidències.
2. **Comparar** amb la línia de base (el pla aprovat de calendari, cost i abast).
3. **Analitzar** les desviacions: quines són, per què s'han produït i quin efecte tindran.
4. **Decidir** accions correctives (tornar al pla) o preventives (evitar que es repeteixin).
5. **Informar** les persones interessades.

### Criteris per avaluar una tasca

Una tasca es considera acabada quan compleix la seva **definició de fet**: un conjunt de condicions verificables acordades abans de començar. Per exemple, per a «configurar el servidor de fitxers»:

- [ ] El servei funciona segons el procediment i els casos de prova s'han superat.
- [ ] Els permisos s'han comprovat amb usuaris de prova de cada grup.
- [ ] La còpia de seguretat del servidor s'ha fet i s'ha restaurat amb èxit.
- [ ] La configuració està documentada i desada al repositori.
- [ ] El responsable n'ha fet la revisió.

### Mètode del valor guanyat (EVM)

El **valor guanyat** combina abast, calendari i cost en una sola mesura. Fa servir tres valors en una data de control:

| Valor | Significat |
| :--- | :--- |
| **PV** (valor planificat) | Cost pressupostat del treball que **s'hauria** d'haver fet fins ara |
| **EV** (valor guanyat) | Cost pressupostat del treball que **realment** s'ha fet |
| **AC** (cost real) | El que **realment** s'ha gastat |

| Indicador | Fórmula | Interpretació |
| :--- | :--- | :--- |
| Desviació de calendari (SV) | EV − PV | Negativa: anem endarrerits |
| Desviació de cost (CV) | EV − AC | Negativa: gastem més del previst |
| Índex de rendiment del calendari (SPI) | EV / PV | Menor que 1: endarrerits |
| Índex de rendiment del cost (CPI) | EV / AC | Menor que 1: per sobre del pressupost |

Exemple: a la meitat del projecte, PV = 10.000 €, EV = 8.000 € i AC = 9.000 €. SPI = 0,8 (s'ha fet el 80 % del que tocava) i CPI = 0,89 (cada euro gastat ha produït 0,89 € de feina). El projecte va endarrerit i per sobre del pressupost.

[![Corbes de valor planificat, cost real i valor guanyat fins avui](../assets/images/valor-guanyat.svg){ width="800" loading=lazy }](../assets/images/valor-guanyat.svg)

---

## 4.2 Defineix els indicadors de qualitat per realitzar l'avaluació

### Indicadors (KPI)

Un **indicador clau de rendiment** (KPI) és una variable mesurable que mostra si s'està assolint un objectiu. Un bon indicador té:

| Element | Exemple |
| :--- | :--- |
| **Nom i definició** | Disponibilitat del servei de fitxers |
| **Fórmula** | (Temps total − temps d'aturada no planificada) / temps total × 100 |
| **Font i instrument de mesura** | Eina de monitoratge amb comprovacions cada minut |
| **Freqüència** | Mensual |
| **Valor objectiu** i **llindar d'alerta** | ≥ 99,5 %; alerta per sota del 99,7 % |
| **Responsable** | Responsable de sistemes |

### Tipus d'indicadors en un projecte de sistemes

| Categoria | Indicadors |
| :--- | :--- |
| **Del projecte** | Compliment del calendari (SPI), del pressupost (CPI), percentatge de tasques acabades, nombre de canvis aprovats |
| **Del servei** | Disponibilitat, temps de resposta, capacitat utilitzada |
| **De suport** | Temps de resposta i de resolució d'incidències, incidències resoltes al primer contacte |
| **De continuïtat** | RPO (pèrdua màxima de dades acceptable) i RTO (temps màxim de recuperació), percentatge de restauracions de prova correctes |
| **De seguretat** | Vulnerabilitats crítiques pendents, temps d'aplicació de pegats, equips amb protecció actualitzada, comptes amb MFA |
| **De satisfacció** | Puntuació d'enquestes, queixes |

### Disponibilitat i el que significa

| Disponibilitat | Aturada màxima per any | Per mes (30 dies) |
| :---: | :---: | :---: |
| 99 % | 3,65 dies | 7,2 hores |
| 99,5 % | 1,83 dies | 3,6 hores |
| 99,9 % | 8,76 hores | 43,2 minuts |
| 99,99 % | 52,6 minuts | 4,3 minuts |

### Acords de nivell de servei (SLA)

Un **SLA** és el compromís formal entre el proveïdor i el client sobre els nivells que es garanteixen: servei cobert, horari de servei, indicadors i objectius, temps de resposta per prioritat, responsabilitats de cada part, com es mesura i s'informa, i **penalitzacions** si no es compleix. Internament, els compromisos entre equips del proveïdor s'anomenen **OLA** (acords de nivell operatiu).

### Justificar la selecció de variables

El RA demana **justificar** les variables. Un indicador es justifica si:

- **Respon a un objectiu** del projecte (RA2, 2.4) o a un requeriment del client.
- **Es pot mesurar** de manera objectiva i fiable amb un instrument disponible.
- **És accionable:** si empitjora, se sap què cal fer.
- **No és redundant** amb un altre indicador.

Pocs indicadors ben triats són més útils que molts que ningú no revisa.

---

## 4.3 Defineix el procediment per a l'avaluació de les incidències que puguin presentar-se durant la realització de les activitats, la seva possible solució i registre

### Incidència, problema i esdeveniment (ITIL 4)

| Concepte | Definició |
| :--- | :--- |
| **Esdeveniment** | Qualsevol canvi d'estat significatiu (p. ex. una alerta de monitoratge) |
| **Incidència** | Interrupció no planificada o reducció de la qualitat d'un servei |
| **Problema** | Causa, real o possible, d'una o més incidències |
| **Error conegut** | Problema analitzat amb causa identificada i, sovint, una solució temporal |

L'objectiu de la **gestió d'incidències** és restablir el servei com més aviat millor; el de la **gestió de problemes** és trobar i eliminar la causa perquè no es repeteixi.

### Prioritat

La prioritat es calcula a partir de l'**impacte** (quanta gent o quants serveis afecta) i de la **urgència** (com de ràpid cal resoldre-ho):

| | Urgència alta | Urgència mitjana | Urgència baixa |
| :--- | :---: | :---: | :---: |
| **Impacte alt** | P1 Crítica | P2 Alta | P3 Mitjana |
| **Impacte mitjà** | P2 Alta | P3 Mitjana | P4 Baixa |
| **Impacte baix** | P3 Mitjana | P4 Baixa | P4 Baixa |

Cada prioritat té un **temps de resposta** i un **temps de resolució** objectiu, que són els que fixa l'SLA.

### Cicle de vida d'una incidència

1. **Detecció i registre:** per una alerta o per una persona usuària; s'assigna un identificador únic.
2. **Classificació i priorització:** categoria (xarxa, servidor, aplicació…) i prioritat.
3. **Diagnòstic:** primer nivell; si no es resol, **escalat** funcional (a un especialista) o jeràrquic (a un responsable).
4. **Resolució i recuperació:** s'aplica la solució o una solució temporal.
5. **Tancament:** es comprova amb la persona usuària que el servei funciona i es documenta la solució.

### Registre

Cada incidència es registra en un **sistema de tiquets** amb: identificador, data i hora, qui la comunica, descripció, sistemes afectats, prioritat, persona assignada, accions fetes, solució, temps de resposta i de resolució, i causa (si es coneix). El registre permet calcular els indicadors de suport i detectar **problemes** recurrents.

### Incidències de seguretat

Les incidències que afecten la confidencialitat, la integritat o la disponibilitat de la informació tenen un procediment específic: contenció, preservació d'evidències, erradicació, recuperació i lliçons apreses. Si afecten dades personals, poden obligar a **notificar** l'autoritat de protecció de dades en un termini de 72 hores (RGPD, article 33). Les entitats subjectes a NIS2 tenen obligacions de notificació pròpies.

---

## 4.4 Defineix el procediment per gestionar i registrar els possibles canvis en els recursos i en les tasques

### Per què cal gestionar els canvis

Durant l'execució sorgeixen peticions de canvi: un requeriment nou, un equip que no arriba, una persona que no està disponible, una tasca que no es pot fer com estava previst. Si s'accepten sense control, el projecte creix sense límit (**desviació de l'abast**) i en perd el control de cost i de calendari.

### Procediment de control de canvis

1. **Sol·licitud de canvi (RFC):** qui el demana, què, per què.
2. **Registre** amb un identificador únic.
3. **Anàlisi d'impacte:** efecte sobre l'abast, el calendari, el cost, la qualitat, els riscos i els recursos.
4. **Decisió:** aprovar, rebutjar o ajornar. Els canvis importants els aprova un **comitè de canvis** (CAB) o el patrocinador del projecte.
5. **Planificació i implementació:** amb finestra, procediment i pla de marxa enrere.
6. **Verificació** del resultat.
7. **Actualització** de la línia de base i de la documentació.
8. **Comunicació** a les persones afectades.

### Tipus de canvis (ITIL 4)

| Tipus | Característiques | Aprovació |
| :--- | :--- | :--- |
| **Estàndard** | De baix risc, freqüent, amb un procediment provat | Preaprovat |
| **Normal** | Cal avaluar-lo | Segons el nivell de risc, responsable o comitè |
| **D'emergència** | Cal fer-lo immediatament per resoldre una incidència greu | Aprovació ràpida i documentació posterior |

### Canvis en recursos i tasques

Els canvis de **recursos** (una persona substituïda, un equip diferent) i de **tasques** (una tasca afegida, eliminada o reordenada) segueixen el mateix procediment. Un canvi de recurs pot afectar el calendari (la persona nova ha de conèixer el projecte) i un canvi de tasca, el camí crític.

---

## 4.5 Defineix i elabora la documentació necessària per a l'avaluació de les tasques i del projecte

| Document | Contingut | Quan |
| :--- | :--- | :--- |
| **Fulls de seguiment** o **diari de projecte** | Tasques fetes, hores, problemes | Diari o setmanal |
| **Informe d'estat** | Avanç, indicadors (semàfor verd/groc/vermell), riscos, incidències, canvis, propers passos | Setmanal o quinzenal |
| **Actes de reunió** | Assistents, temes, acords, responsables i terminis | Cada reunió |
| **Registres** | De riscos, d'incidències, de canvis | Continu |
| **Informes de proves** | Casos de prova, resultat, evidències | En acabar cada fase de proves |
| **Acta d'acceptació** | Conformitat del client amb el que s'ha lliurat | Al tancament de cada fita o del projecte |
| **Informe final** | Objectius assolits, desviacions finals de cost i calendari, incidències rellevants, estat de la documentació | Tancament |
| **Lliçons apreses** | Què ha funcionat, què no, què es faria diferent | Tancament (i durant el projecte) |

Un **informe d'estat** útil és breu (una o dues pàgines), comença per un resum de l'estat general i destaca les decisions que cal prendre.

---

## 4.6 Estableix el procediment per a la participació en l'avaluació dels usuaris o clients i elabora documents específics

### Proves d'acceptació d'usuari (UAT)

Les **proves d'acceptació** les fan les persones usuàries o el client, no l'equip tècnic. Comproven que el sistema serveix per a la feina real. Procediment:

1. Definir els **escenaris** a partir dels requeriments, en llenguatge de l'usuari («Un treballador de comptabilitat pot obrir la carpeta del seu departament des de casa»).
2. Fixar els **criteris d'acceptació** de cada escenari.
3. Preparar l'entorn i els usuaris de prova.
4. Executar les proves amb les persones usuàries i **registrar** el resultat i les observacions.
5. Corregir els defectes i tornar a provar.
6. Signar l'**acta d'acceptació**, amb les possibles reserves.

### Enquestes de satisfacció

| Mètode | Pregunta típica | Ús |
| :--- | :--- | :--- |
| **Escala de Likert** | Grau d'acord de l'1 al 5 amb una afirmació | Aspectes concrets (facilitat d'ús, rapidesa del suport) |
| **CSAT** (satisfacció del client) | Com de satisfet estàs amb…? | Després d'una interacció o d'un lliurament |
| **NPS** (índex de recomanació) | Amb quina probabilitat ens recomanaries (0–10)? | Fidelitat global |
| **Preguntes obertes** | Què milloraries? | Informació qualitativa |

Les enquestes han de ser **breus**, **anònimes** si es pregunta per persones, i amb preguntes **neutres** (que no indueixin la resposta). Els resultats s'analitzen i es fan servir per millorar: preguntar sense fer res amb les respostes reté la participació futura.

### Altres formes de participació

- **Reunions de revisió** al final de cada fase.
- **Pilot** amb un grup reduït d'usuaris abans del desplegament general.
- **Canal de suggeriments** durant el període de garantia.
- **Formació** amb una avaluació final de la comprensió.

---

## 4.7 Estableix un sistema per garantir el compliment del plec de condicions del projecte quan aquest existeix

### El plec de condicions

El **plec de condicions** és el document que fixa les condicions que ha de complir el projecte i la seva execució. Segons la UNE 157001 té diverses parts: condicions **generals**, **facultatives** (funcions de cada part), **econòmiques** (pagaments, garanties, penalitzacions), **legals** i **tècniques** (característiques dels materials i de l'execució, proves de recepció).

### Contractació pública

Quan el client és una administració pública, la contractació es regeix per la **Llei 9/2017 de contractes del sector públic**. La licitació es publica amb dos plecs:

- **Plec de clàusules administratives particulars (PCAP):** requisits dels licitadors, criteris d'adjudicació, terminis, garanties, penalitzacions.
- **Plec de prescripcions tècniques (PPT):** què s'ha de lliurar i amb quines característiques.

L'oferta s'ha d'ajustar exactament a tots dos: un incompliment pot suposar l'exclusió de la licitació o penalitzacions durant l'execució.

### Sistema de compliment

| Element | Funció |
| :--- | :--- |
| **Matriu de compliment** | Cada requisit del plec, amb la part del projecte que el compleix, l'evidència i l'estat |
| **Pla de proves de recepció** | Les proves que el plec exigeix per acceptar el treball |
| **Revisions periòdiques** | Comprovar la matriu en cada fita, no només al final |
| **Gestió de les desviacions** | Si un requisit no es pot complir, comunicar-ho i acordar-ne l'alternativa per escrit (control de canvis) |
| **Acta de recepció** | Document signat pel client que certifica el compliment |

Si **no hi ha plec de condicions** (habitual en projectes petits), el document de referència és la proposta acceptada o el contracte, i la matriu de compliment es fa amb els requeriments acordats.

---

## 4.8\* Configura el sistema implantat segons criteris de seguretat, fiabilitat i rendiment, n'estableix mecanismes de monitoratge i en verifica el funcionament

!!! info "Criteri afegit (*) a partir de l'antic RA5"
    Recull els antics criteris 5.3 i 5.4 del currículum del 2013. Vegeu la [correspondència](index.md#lantic-ra5-execucio-duna-part-del-projecte).

### Configuració segons criteris de seguretat, fiabilitat i rendiment

| Criteri | Què vol dir | Com es demostra |
| :--- | :--- | :--- |
| **Seguretat** | El sistema resisteix els usos no autoritzats | Configuració comparada amb una **línia de base** reconeguda (CIS Benchmarks, guies CCN-STIC), mínim privilegi, actualitzacions aplicades, serveis innecessaris desactivats, segmentació, autenticació forta, registres activats |
| **Fiabilitat** | El sistema continua funcionant o es recupera quan alguna cosa falla | Redundància on calgui, còpies de seguretat amb **restauració provada**, procediment de recuperació amb RTO i RPO mesurats |
| **Rendiment** | El sistema respon dins dels valors acordats amb la càrrega prevista | Proves de càrrega, mesura de temps de resposta i d'ús de recursos (CPU, memòria, disc, xarxa) |

### Mecanismes de monitoratge

El monitoratge és el que alimenta els indicadors de 4.2 i detecta les incidències de 4.3. Un sistema de monitoratge defineix:

1. **Què es mesura:** disponibilitat (el servei respon), recursos (CPU, memòria, disc), xarxa (trànsit, errors d'interfície), serveis (estat, temps de resposta), seguretat (inicis de sessió fallits, canvis de configuració) i còpies (èxit o error).
2. **Com es recull:** agents instal·lats, protocols estàndard (SNMPv3 per als dispositius de xarxa, syslog per als registres) o comprovacions externes.
3. **Llindars:** a partir de quin valor hi ha avís i a partir de quin hi ha problema (p. ex. disc al 80 % avís, al 90 % alerta).
4. **Alertes:** qui les rep, per quin canal i amb quina prioritat, sense generar tantes alertes que ningú les llegeixi.
5. **Conservació i visualització:** quant temps es guarden les dades i quins taulers les mostren.

!!! tip "Monitorar també el monitoratge"
    Si el sistema de monitoratge cau, ningú no rep cap alerta. Cal una comprovació externa que avisi si el monitoratge deixa de funcionar.

### Verificació del funcionament

La verificació demostra, amb **evidències**, que el sistema implantat fa el que s'esperava. Es basa en un **pla de proves** preparat abans d'executar (RA2, 2.9):

| Tipus de prova | Comprova | Exemple d'evidència |
| :--- | :--- | :--- |
| **Funcional** | Cada requeriment funcional | Un usuari de prova de cada grup accedeix només als seus recursos |
| **De connectivitat i segmentació** | Comunicacions permeses i bloquejades | Proves des de cada zona cap a les altres, amb el resultat esperat i l'obtingut |
| **De seguretat** | Línia de base i vulnerabilitats | Informe d'una eina d'auditoria de configuració o d'escaneig autoritzat |
| **De fiabilitat** | Recuperació davant fallades | Aturada controlada d'un element i restauració d'una còpia, amb el temps mesurat |
| **De rendiment** | Temps de resposta amb càrrega | Mesures abans i durant una prova de càrrega |
| **De regressió** | Que un canvi no ha espatllat res | Repetició de les proves bàsiques després de cada canvi |

Cada cas de prova té un identificador, el requeriment que cobreix, els passos, el **resultat esperat**, el **resultat obtingut**, l'evidència (captura, registre, sortida d'ordre) i l'estat (correcte o error). Si una prova falla, es registra com a incidència (4.3) i es torna a provar després de corregir-la.

---

## Aprofundiment

### Valor guanyat: de la mesura a la previsió

Projecte de 24.000 € (pressupost total, **BAC**). A meitat del calendari: PV = 12.000 €, EV = 10.200 € i AC = 11.900 €.

| Càlcul | Resultat | Lectura |
| :--- | :---: | :--- |
| SPI = 10.200 / 12.000 | 0,85 | S'ha fet el 85 % del que tocava |
| CPI = 10.200 / 11.900 | 0,857 | Cada euro gastat produeix 86 cèntims de feina |
| **EAC** = BAC / CPI | **28.000 €** | Cost final si es continua igual |
| **ETC** = EAC − AC | 16.100 € | El que falta per gastar |
| **VAC** = BAC − EAC | −4.000 € | Sobrecost previst |
| **TCPI** = (BAC − EV) / (BAC − AC) | 1,14 | Rendiment necessari a partir d'ara per acabar amb el pressupost |

El TCPI és la dada més incòmoda. Si fins ara s'ha rendit a 0,86, passar a 1,14 no és creïble **sense canviar res**. Les opcions són reduir l'abast, negociar més pressupost o canviar la manera de treballar, i s'han de presentar al client **ara**, no al final.

El perill de l'EV és com es mesura l'avanç. «Està al 90 %» no vol dir res. Regles objectives: **0/100** (només compta quan està acabat) o **50/50** (meitat en començar i meitat en acabar).

### L'informe d'estat, en una pàgina

| Apartat | Exemple |
| :--- | :--- |
| Situació | 🟡 En risc |
| Avanç | SPI 0,85 · CPI 0,86 |
| Fet aquest període | Segmentació acabada i provada (12 de 12 proves) |
| Proper període | Migració de fitxers, dia 14 |
| Problemes | Els punts d'accés arriben una setmana tard |
| **Decisions que us demanem** | Autoritzar un model equivalent abans de dijous (sense sobrecost) |

Primer la conclusió i **què es necessita del lector**. El semàfor té criteri: verd, SPI i CPI ≥ 0,95; groc, entre 0,85 i 0,95; vermell, per sota de 0,85.

### Un SLA que es pugui complir

[![Tres elements en sèrie donen un 99,2 %; dues línies en paral·lel, un 99,99 %](../assets/images/sla-serie.svg){ width="800" loading=lazy }](../assets/images/sla-serie.svg)

Quan un servei depèn de diversos elements **en sèrie**, les disponibilitats es multipliquen:

> Línia 99,5 % × tallafoc 99,9 % × servidor 99,8 % = **99,2 %** → 345 minuts d'aturada en un mes de 30 dies.

Encara que cap element baixi del 99,5 %, el conjunt no arriba al 99,5 %. Comprometre un 99,9 % seria signar una penalització segura. Amb **redundància**, dos elements del 99 % en paral·lel donen 1 − 0,01² = **99,99 %**, però només si fallen de manera **independent**: dues línies pel mateix tub no ho són.

Al text de l'SLA hi ha de constar: com es mesura i **des d'on**, l'horari, si el manteniment planificat compta, i què passa si no es compleix.

### Llindars que no cansin

| Mètrica | Avís | Crític | Per què |
| :--- | :--- | :--- | :--- |
| Disc | 80 % | 90 % | Cal temps per reaccionar; millor encara, **dies fins a omplir-se** |
| CPU | > 85 % durant 15 min | > 95 % durant 15 min | Un pic curt és normal |
| Còpia de seguretat | Més de 26 h sense cap de correcta | Més de 50 h | Detecta també la còpia que **no s'ha executat** |
| Certificat | 21 dies | 7 dies | Amb certificats curts, la renovació automàtica ja hauria d'haver actuat |
| Servei | 2 errors seguits | 5 errors seguits | Evita falses alarmes per un paquet perdut |

Regla: **cada alerta ha de tenir una acció**. Si algú la rep i no ha de fer res, no és una alerta sinó una gràfica. Massa alertes fan que s'ignorin totes.

**Previsió simple:** un disc d'1 TB té 640 GB ocupats i creix 9 GB per setmana. Arribarà al 80 % en (800 − 640) / 9 = **17,8 setmanes**. Aquesta dada justifica una compra abans que hi hagi cap urgència.

### Un canvi, de principi a fi

| Pas | Exemple |
| :--- | :--- |
| Petició | El client vol Wi-Fi per a visitants |
| Anàlisi d'impacte | +14 h, +620 € de material, +3 dies; nova VLAN i regles; informació legal per als usuaris |
| Alternatives | a) Ara, amb ampliació. b) Al tancament, com a segona fase |
| Decisió | El client aprova la **b** per escrit |
| Actualització | Registre de canvis; abast sense modificar; annex amb l'oferta |
| Comunicació | A l'equip i a l'acta de seguiment |

Acceptar petits canvis «de paraula» és la causa habitual que un projecte acabi tard sense que ningú sàpiga per què (**corrupció de l'abast**).

### Anàlisi de causa: els cinc perquès

> El servidor de fitxers es va aturar. **Per què?** El disc estava ple. **Per què?** Els registres no es rotaven. **Per què?** El servei es va instal·lar a mà i no seguia la plantilla. **Per què?** La plantilla no és obligatòria. **Per què?** No hi ha cap revisió abans de passar a producció.

Reiniciar resol la **incidència**. Buidar el disc evita la repetició immediata. Afegir la revisió prèvia resol el **problema**. L'informe posterior ha de buscar causes del **sistema**, no culpables: si la gent té por d'explicar què ha passat, no se n'aprèn res.

## Glossari

| Terme | Definició |
| :--- | :--- |
| **CAB** | Comitè assessor de canvis |
| **CPI / SPI** | Índex de rendiment del cost / del calendari |
| **Definició de fet** | Condicions verificables que ha de complir una tasca per considerar-la acabada |
| **EVM** | Mètode del valor guanyat |
| **KPI** | Indicador clau de rendiment |
| **Línia de base** | Configuració de referència amb què es compara un sistema per verificar-ne la seguretat |
| **Llindar** | Valor a partir del qual el monitoratge genera un avís o una alerta |
| **NPS / CSAT** | Índex de recomanació / de satisfacció del client |
| **PCAP / PPT** | Plec de clàusules administratives particulars / de prescripcions tècniques |
| **RFC** | Sol·licitud de canvi |
| **RPO / RTO** | Pèrdua màxima de dades acceptable / temps màxim de recuperació |
| **SLA / OLA** | Acord de nivell de servei / acord de nivell operatiu |
| **UAT** | Proves d'acceptació d'usuari |

## Autoavaluació

Intenteu respondre abans d'obrir la resposta. En les preguntes obertes, la resposta és un **model**: n'hi pot haver d'altres d'igual de bones.

??? question "1. En una data de control, PV = 20.000 €, EV = 22.000 € i AC = 25.000 €. Calcula SV, CV, SPI i CPI i interpreta'ls."
    - SV = 22.000 − 20.000 = **+2.000 €** i SPI = **1,10**: va **avançat**, s'ha fet un 10 % més del previst.
    - CV = 22.000 − 25.000 = **−3.000 €** i CPI = **0,88**: va **per sobre del cost**.

    Lectura: possiblement s'ha accelerat amb hores extra o subcontractació. Cal veure si l'avantatge de calendari val els 3.000 € i revisar la previsió final.

??? question "2. Defineix completament (fórmula, instrument, freqüència, objectiu i justificació) un indicador per a un servei de còpies de seguretat."
    **Èxit de les còpies** = còpies correctes / còpies programades × 100.

    - **Instrument:** informe del programa de còpies, recollit pel monitoratge.
    - **Freqüència:** diària; valor mensual a l'informe.
    - **Objectiu:** ≥ 98 % mensual i mai dos dies seguits sense còpia d'un servidor.
    - **Justificació:** detecta errors silenciosos. Es complementa amb el resultat de la **prova trimestral de restauració**, perquè una còpia «correcta» pot no ser restaurable.

??? question "3. Quants minuts d'aturada al mes permet un SLA del 99,9 %?"
    En un mes de 30 dies: 30 × 24 × 60 = 43.200 minuts; el 0,1 % són **43,2 minuts**. En un mes de 31 dies, 44,6.

??? question "4. Classifica per prioritat: «la impressora d'una planta no funciona» i «el correu de tota l'empresa no envia missatges». Justifica-ho amb impacte i urgència."
    - **Correu de tota l'empresa:** impacte **alt** (tothom) i urgència **alta** (atura la feina i els clients) → prioritat **crítica (P1)**.
    - **Impressora d'una planta:** impacte **mitjà o baix** (una planta) i urgència **baixa o mitjana** si hi ha una altra impressora a prop → **P3 o P4**.

    La prioritat pot canviar amb el context: si la impressora fa els albarans i sense albarans no surten els camions, la urgència puja.

??? question "5. Un client demana a mig projecte afegir una xarxa Wi-Fi per a visitants. Descriu els passos que seguiries abans de fer-ho."
    1. Registrar la petició per escrit i no dir que sí de seguida.
    2. Comprovar que no era dins de l'abast.
    3. Analitzar-ne l'impacte: hores, material, calendari, seguretat (VLAN aïllada) i aspectes legals.
    4. Presentar alternatives amb cost i termini.
    5. Obtenir la decisió **signada** del client.
    6. Actualitzar abast, calendari, pressupost i proves, i comunicar-ho a l'equip.

??? question "6. Redacta tres escenaris de prova d'acceptació, en llenguatge d'usuari, per a un servei d'accés remot."
    1. «Des de casa, entro amb el meu usuari i el codi del mòbil i obro el document *Pressupost.xlsx* de la carpeta del meu departament. Espero veure'l en menys de 10 segons.»
    2. «Intento entrar posant malament el codi. Espero un missatge clar i no poder accedir.»
    3. «Estic connectat i em cau la Wi-Fi un minut. Espero poder continuar sense perdre el que havia escrit.»

    Cada escenari porta espai per a resultat, observacions, data i signatura.

??? question "7. Quina diferència hi ha entre el PCAP i el PPT d'una licitació pública?"
    El **PCAP** (plec de clàusules administratives particulars) fixa les condicions **jurídiques i econòmiques**: procediment, solvència, criteris d'adjudicació, pagaments i penalitats. El **PPT** (plec de prescripcions tècniques) diu **què** s'ha de fer i amb quines característiques. Una oferta pot quedar exclosa per incomplir qualsevol dels dos.

??? question "8. Defineix què monitoraries, amb quins llindars i a qui alertaries per a un servidor de fitxers."
    | Què | Avís / crític | A qui |
    | :--- | :--- | :--- |
    | Espai de disc | 80 % / 90 % | Administració de sistemes, per correu; crític, per missatge |
    | Servei de fitxers accessible | 2 errors / 5 errors | Guàrdia |
    | Latència del disc | > 20 ms / > 50 ms durant 10 min | Administració |
    | Salut del RAID | — / qualsevol disc degradat | Administració, immediat |
    | Còpia de seguretat | > 26 h / > 50 h | Administració i responsable del servei |
    | Molts fitxers modificats de cop | Segons el comportament habitual | Responsable de seguretat (possible segrest) |

    Els valors s'ajusten després d'unes setmanes de mesures reals.

??? question "9. Escriu tres casos de prova (amb resultat esperat i evidència) per verificar la segmentació d'una xarxa en tres zones."
    Zones: usuaris, servidors i convidats.

    | Cas | Acció | Resultat esperat | Evidència |
    | :--- | :--- | :--- | :--- |
    | 1 | Des d'usuaris, obrir la web interna per HTTPS | **Funciona** | Captura i registre del tallafoc: permès |
    | 2 | Des d'usuaris, connectar per SSH a un servidor | **Es bloqueja** | `nc -vz` amb temps esgotat i registre: denegat |
    | 3 | Des de convidats, provar tots els servidors i navegar per Internet | Interns **bloquejats**, Internet **funciona** | Sortida de l'escaneig i registre |

    Hi ha d'haver casos **positius i negatius**: si només es prova el que ha de funcionar, una xarxa sense cap filtre també passaria.

## Relació amb el projecte

| Criteri | On es treballa |
| :--- | :--- |
| 4.1 – 4.2 | Memòria 4.1 · Pla de qualitat, apartat 1 (KPI i SLA) |
| 4.3 | Memòria 4.2 · Pla de qualitat, apartat 2 (incidències) |
| 4.4 | Memòria 4.3 · Pla de qualitat, apartat 3 (RFC) |
| 4.5 | Memòria 4.4 |
| 4.6 | Memòria 4.5 · Pla de qualitat, apartat 4 (enquesta i acta) |
| 4.7 | Memòria 4.6 · Pla de qualitat, apartat 5 (matriu del plec) |
| 4.8\* | Memòria 4.7 · Annex A (proves i evidències) · registres reals de monitoratge |
