# L1 · La cadena de confiança

!!! abstract "En 1 minut"
    El teu equip no coneix el servidor. Coneix unes quantes **arrels**. Si hi ha un camí de signatures des del certificat fins a una arrel seva, se'l creu.

[![La CA arrel signa la intermèdia, la intermèdia els servidors, i el client només té l'arrel](assets/images/cadena-certificats.svg){ width="800" loading=lazy }](assets/images/cadena-certificats.svg)

## Tres pisos

```text
Arrel            al magatzem del client. Clau fora de línia.
  └─ Intermèdia  l'envia el servidor. Signa cada dia.
       └─ Servidor   web01.empresa.lab
```

**Per què una intermèdia?** Si te la roben, la revoques i en fas una altra. Si et roben l'arrel, has de passar per **tots** els equips a canviar-la.

## L'error número u: oblidar la intermèdia

El servidor ha d'enviar el seu certificat **i la intermèdia**. Si no:

```text
unable to get local issuer certificate
```

I enganya, perquè **alguns navegadors ho arreglen sols**: la baixen o la tenien guardada d'un altre web. Al teu ordinador funciona. A `curl`, a Python i al mòbil, no.

```bash
openssl s_client -connect web01.empresa.lab:443 -servername web01.empresa.lab -showcerts </dev/null | grep -E '^ *[0-9] s:|^ *i:'
```

Has de veure el 0 (servidor) i l'1 (intermèdia). L'arrel no cal enviar-la.

!!! tip "L'ordre al fitxer"
    Primer el servidor, després la intermèdia: `cat web01.crt inter.crt > cadena.crt`.

## Què comprova el client

1. Hi ha cadena fins a una arrel meva?
2. Totes les signatures són bones?
3. **Tots** els de la cadena estan en data?
4. El nom que he escrit és al SAN?
5. Serveix per a servidor?
6. L'han revocat? (amb matisos: [L6](l6-revocar.md))

Si falla **una**, falla tot. El [lab 2](labs/lab2.md) en trenca una cada vegada.

## Instal·lar una arrel pròpia

=== "Ubuntu"
    ```bash
    sudo cp arrel.crt /usr/local/share/ca-certificates/empresa-lab.crt
    sudo update-ca-certificates
    ```
=== "AlmaLinux"
    ```bash
    sudo cp arrel.crt /etc/pki/ca-trust/source/anchors/
    sudo update-ca-trust
    ```
=== "Windows"
    ```powershell
    Import-Certificate -FilePath arrel.crt -CertStoreLocation Cert:\LocalMachine\Root
    ```
    En un domini, per directiva de grup.

Firefox, Java i alguns contenidors tenen magatzem propi.

!!! danger "🔒 Instal·lar una arrel és donar molt de poder"
    Qui tingui la clau d'aquella arrel pot fer-se passar per **qualsevol** web davant dels teus equips. Instal·la'n només de teves, i mai la d'un desconegut.

## Per què `--insecure` no és una solució

`curl -k`, `verify=False`, «accepta el risc»: totes desactiven les sis comprovacions **alhora**. Continues xifrant, però no saps amb qui. La solució és una línia:

```bash
curl --cacert arrel.crt https://web01.empresa.lab/
```

## Comprova què has après

??? question "Al navegador va i a l'script no. Què mires primer?"
    Si el servidor envia la intermèdia. És la causa més habitual.

??? question "L'arrel caduca d'aquí a deu anys i el certificat d'aquí a noranta dies. La intermèdia va caducar ahir. Funciona?"
    No. S'ha de complir a tota la cadena.
