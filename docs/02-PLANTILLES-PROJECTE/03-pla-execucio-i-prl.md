# 🛡️ Plantilla del Pla d'Execució i de Prevenció de Riscos Laborals (`RA3`)

## 1. Seqüenciació de tasques i assignació de recursos (`CA 3.1`, `CA 3.2`, `CA 3.6`)

Construeix el diagrama de Gantt a partir d'aquesta taula (GanttProject, ProjectLibre, Mermaid o full de càlcul). Marca les tasques del camí crític.

| ID | Tasca | Depèn de | Durada (h) | Recursos humans | Recursos materials i logística | Permisos / autoritzacions (`CA 3.3`) |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **T01** | *(Ex. Muntatge del rack i cablejat)* | — | | *(Rol i persona)* | *(Equips, eines, transport)* | *(Ex. Accés a la sala tècnica)* |
| **T02** | *(Ex. Instal·lació de Proxmox VE)* | T01 | | | | |
| **T03** | *(Ex. Migració de dades)* | T02 | | | | *(Ex. Finestra de tall autoritzada per direcció)* |

[![Diagrama de Gantt d'exemple: T01, T02 i T03 en cadena, totes tres crítiques, sense treballar el cap de setmana](../assets/images/gantt-exemple.svg){ width="800" loading=lazy }](../assets/images/gantt-exemple.svg)

??? example "Codi Mermaid del diagrama"
    Podeu enganxar-lo a [Mermaid Live](https://mermaid.live/) o a la memòria si l'editor admet Mermaid.

    ```text
    gantt
        title Pla d'execució (exemple)
        dateFormat  YYYY-MM-DD
        axisFormat  %d/%m
        tickInterval 1day
        excludes    weekends
        section Infraestructura
        T01 Rack i cablejat      :crit, t01, 2027-01-11, 3d
        T02 Proxmox VE           :crit, t02, after t01, 2d
        section Serveis
        T03 Migració de dades    :crit, t03, after t02, 2d
    ```

## 2. Procediments d'execució (`CA 3.4`, `CA 3.8`)

Per a cada tasca crítica, redacta un procediment operatiu (SOP) amb: objectiu, prerequisits, passos numerats, verificació final i marxa enrere.

## 3. Matriu de Prevenció de Riscos Laborals (`CA 3.5`)

Utilitza aquesta matriu com a base per redactar l'apartat de **Prevenció de Riscos Laborals** del Capítol 3, adaptant-la a les tasques reals del teu projecte.

| Tasca / Fase del projecte | Risc identificat | Probabilitat / Severitat | Mesures preventives i protecció col·lectiva | Equips de Protecció Individual (EPI) |
| :--- | :--- | :--- | :--- | :--- |
| **Cablejat estructurat i instal·lació de rosetes/canaletes** | Talls, punxades, caigudes al mateix nivell o des d'escales manuals. | Mitjana / Moderada | Ús d'escales de tisora homologades (EN 131), ordre i neteja a la zona de pas, eines aïllades. | Guants de protecció mecànica (EN 388), calçat de seguretat. |
| **Muntatge d'armaris rack, servidors i SAI (UPS)** | Sobreesforços per manipulació manual de càrregues pesants; atrapament de dits en guies. | Mitjana / Greu | Manipulació entre dues persones per a equips > 25 kg, ús d'elevadors o plataformes, guies telescòpiques amb bloqueig. | Calçat de seguretat amb puntera reforçada, guants mecànics. |
| **Connexió elèctrica de PDUs, SAIs i quadres** | Contacte elèctric directe o indirecte; curtcircuit. | Baixa / Molt greu | Desconnexió prèvia de l'alimentació (consignació), verificació d'absència de tensió, presa de terra del rack. Les intervencions en quadres elèctrics les fa només personal qualificat (RD 614/2001). | Eines aïllades 1000 V (IEC 60900), calçat aïllant. |
| **Configuració i administració prolongada en estació de treball** | Fatiga visual, trastorns musculoesquelètics (ergonomia PVD). | Alta / Lleu | Pantalla a l'alçada dels ulls (50–70 cm), cadira ergonòmica regulable, pauses visuals de 5 min cada hora. | No aplica (mesures ergonòmiques del lloc de treball). |
| **Retirada d'equips obsolets i bateries de SAI** | Contaminació ambiental per residus electrònics (RAEE) i plom/liti. | Baixa / Moderada | Segregació selectiva i lliurament a gestor autoritzat de residus (certificat de destrucció). | Guants de protecció química/mecànica en manipulació de bateries. |
