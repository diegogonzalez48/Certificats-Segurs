# L7 · Windows, públics i quàntica

!!! abstract "En 1 minut"
    Tres coses que trobaràs a la feina: la CA de Microsoft, les públiques i la migració a algorismes que resisteixin un ordinador quàntic.

## La CA de Windows (AD CS)

En un domini, reparteix certificats a equips i usuaris **per directiva**, sense que ningú demani res. És molt còmode i, mal configurada, molt perillosa.

| Què revisar | Per què |
| --- | --- |
| Plantilles que deixen **triar el nom** a qui demana, amb ús de client | Un usuari normal podria demanar un certificat «d'administrador» |
| Qui pot **modificar** plantilles | És com donar permís per fer l'anterior |
| La inscripció per web, sense HTTPS ni protecció contra reenviament | Permet robar identitats |
| Qui és administrador de la CA | És tant com administrador del domini |

!!! danger "🔒 Tracta-la com un controlador de domini"
    Qui controla la CA es pot fer passar per qualsevol. Mateix nivell de protecció, mateixes persones, mateixa còpia. A C038 es veuen aquests atacs amb el nom d'**ESC1, ESC2…**; aquí, com a defensa, n'hi ha prou amb la taula.

## Públic o propi?

| | CA pública | CA pròpia |
| --- | --- | --- |
| Web per a tothom | ✔ | ✘ |
| Nom intern (`empresa.lab`) | ✘ | ✔ |
| Certificats de client | ✘ | ✔ |
| Instal·lar l'arrel | No cal | A tots els equips |

Tres coses de les públiques:

- **Tot és públic.** Cada certificat queda als registres de *Certificate Transparency*. Si en demanes un per a `prova-erp-2027.empresa.cat`, el món sap que existeix. També és una eina teva: vigila si algú n'ha tret un amb el teu nom.
- **Registre CAA** al DNS: diu quines CA poden emetre per al teu domini.

    ```text
    empresa.cat.  IN CAA 0 issue "letsencrypt.org"
    ```

- **La durada baixa**: mira la taula de la [portada](index.md).

## Criptografia postquàntica

Un ordinador quàntic prou gran trencaria RSA i les corbes el·líptiques. No n'hi ha cap, encara. Però hi ha dos problemes **diferents**:

| | Xifratge (intercanvi de claus) | Signatures (certificats) |
| --- | --- | --- |
| Risc avui | **Sí**: guardar ara el trànsit i desxifrar-lo d'aquí a anys | No: no es pot falsificar el passat |
| Solució | `X25519MLKEM768` | ML-DSA, encara poc desplegat |
| Estat | **Actiu per defecte** des d'OpenSSL 3.5 | Les CA públiques s'hi preparen |

Amb Ubuntu 26.04, el primer ja el tens sense fer res. Comprova-ho:

```bash
openssl s_client -connect web01.empresa.lab:443 </dev/null 2>/dev/null | grep -i 'group\|Temp Key'
```

El que pots fer avui: **inventari**. Saber on hi ha certificats, amb quin algorisme i qui els renova. Qui ho tingui automatitzat ho canviarà en una tarda.

## Comprova què has après

??? question "Vols HTTPS per a la intranet, amb nom intern i 200 equips. Quina CA?"
    Pròpia, repartint l'arrel per directiva. Una alternativa és un subdomini real (`intranet.empresa.cat`) amb CA pública i repte DNS; llavors el nom queda publicat.

??? question "Per què corre més pressa el xifratge que les signatures?"
    Perquè el que es captura avui es pot desxifrar en el futur. En canvi, falsificar una signatura només serveix en el moment de connectar-se.
