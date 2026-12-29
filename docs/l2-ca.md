# L2 · Una CA amb OpenSSL

!!! abstract "En 1 minut"
    Fer-ho un cop a mà ensenya què hi ha a dins. Després, per al dia a dia, millor [step-ca](l3-step.md).

## Crear-la

```bash
exemples/ca/ca.sh crea ca-lab
```

Deixa tres carpetes: `arrel/`, `inter/` i `emesos/`. Les claus surten només llegibles pel propietari (`umask 077`).

!!! danger "🔒 La clau de l'arrel"
    Al laboratori és al mateix disc. A l'empresa, l'arrel es fa en un equip **sense xarxa**, i la clau es guarda en un suport xifrat, en un calaix amb clau. Es fa servir un cop cada pocs anys, per signar una intermèdia o la seva llista de revocats.

## Emetre

```bash
exemples/ca/ca.sh emet ca-lab web01.empresa.lab servidor 90 www.empresa.lab
```

Per dins són tres passos:

| Pas | Ordre | Què surt |
| --- | --- | --- |
| 1. Clau, **al servidor** | `openssl genpkey` | `web01.key`. No en surt mai |
| 2. Petició | `openssl req -new` | `web01.csr`: clau pública i nom |
| 3. Signatura, **a la CA** | `openssl x509 -req` | `web01.crt` |

Al guió els tres es fan al mateix lloc per comoditat. A la realitat, el que viatja és el **CSR**, mai la clau.

??? example "El guió sencer"
    ```bash
    --8<-- "exemples/ca/ca.sh"
    ```

## Tres decisions que hi ha a dins

- **`pathlen:0` a la intermèdia**: pot signar servidors, però no crear altres CA.
- **`copy_extensions` no hi és**: si la CA copiés el que demana el CSR, algú podria demanar `CA:TRUE`. Els permisos els decideix la CA.
- **Un certificat de servidor no serveix de client**, ni al revés. Ho comprova la prova 3.

## Comprovar

```bash
openssl verify -x509_strict -purpose sslserver -verify_hostname web01.empresa.lab \
  -CAfile ca-lab/arrel/arrel.crt -untrusted ca-lab/inter/inter.crt ca-lab/emesos/web01.empresa.lab.crt
```

I que clau i certificat fan parella (les dues línies han de ser iguals):

```bash
openssl x509 -in ca-lab/emesos/web01.empresa.lab.crt -noout -pubkey | sha256sum
openssl pkey -in ca-lab/emesos/web01.empresa.lab.key -pubout | sha256sum
```

## Quin algorisme

| | EC P-256 | RSA 3072 |
| --- | --- | --- |
| Mida i velocitat | Petit i ràpid | Més gros i lent |
| Equips vells | Alguns no el volen | Tots |

Per defecte, EC. Si un aparell concret es queixa, RSA per a ell. A [NetBoot segur](https://diegogonzalez48.github.io/NetBoot-Segur/) hi ha un cas real: una UEFI que rebutja P-256.

## Comprova què has après

??? question "Un company et demana que li generis tu la clau i la hi enviïs. Què li proposes?"
    Que la generi ell i t'enviï el CSR. Així la clau no surt mai del seu servidor i tu no la pots perdre.

??? question "Per què la CA no ha de copiar les extensions del CSR sense mirar?"
    Perquè qui demana podria afegir-hi `CA:TRUE` o noms que no són seus, i la CA els signaria.
