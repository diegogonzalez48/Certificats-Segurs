# L0 · Què diu un certificat

!!! abstract "En 1 minut"
    Un certificat diu: «**aquesta clau pública és d'aquest nom**, i ho signo jo, fins a tal dia». Res més. No diu que el web sigui honrat.

## Dues claus

| | Clau privada | Clau pública (dins del certificat) |
| --- | --- | --- |
| Qui la té | Només el servidor | Tothom |
| Per a què | Demostrar que és ell | Comprovar-ho |
| Si es filtra | **Desastre**: el poden suplantar | Res |

El certificat és **públic**. S'envia a qui es connecta. El que s'ha d'amagar és el fitxer `.key`.

## Llegir-ne un

```bash
openssl x509 -in web01.empresa.lab.crt -noout -subject -issuer -dates -ext subjectAltName,extendedKeyUsage
```

Resultat real:

```text
subject=CN = web01.empresa.lab
issuer=O = empresa.lab, CN = Intermedia empresa.lab
notBefore=Dec 29 08:04:43 2026 GMT
notAfter=Mar 29 08:04:43 2027 GMT
X509v3 Extended Key Usage: 
    TLS Web Server Authentication
X509v3 Subject Alternative Name: 
    DNS:web01.empresa.lab, DNS:www.empresa.lab
```

| Camp | Pregunta que respon |
| --- | --- |
| **Subject Alternative Name (SAN)** | Per a quins noms val? **Aquest és el que mana** |
| Subject, CN | Nom antic. Els navegadors ja no el miren |
| **Issuer** | Qui ho signa? |
| **notBefore / notAfter** | Des de quan i fins quan? Sempre en GMT |
| **Extended Key Usage** | Per a què: servidor, client, signar codi… |
| **Basic Constraints** | És una CA? (`CA:TRUE` o `FALSE`) |

!!! danger "🔒 Python i el nom antic"
    Fent aquest curs hem vist que `ssl.create_default_context()` de Python **accepta** un certificat sense SAN si el CN coincideix. Un navegador, no. Per això un guió et pot dir que tot va bé i els usuaris veure un error. El nostre `caduca.py` ho desactiva amb `hostname_checks_common_name = False`.

## Mirar el d'un servidor

```bash
openssl s_client -connect exemple.cat:443 -servername exemple.cat </dev/null 2>/dev/null | openssl x509 -noout -subject -dates
```

`-servername` és important: un servidor pot tenir vint webs i necessita saber quin demanes (això és l'**SNI**).

## Comprova què has après

??? question "Un web de phishing té el cadenat. És un error?"
    No. El cadenat diu que parles **amb aquell nom** i que ningú escolta pel mig. Si el nom és `banc-segur-clients.example`, parles xifrat amb un estafador.

??? question "Has enviat per correu el .crt i el .key a un company. Què fas?"
    Donar la clau per filtrada: clau nova, certificat nou i revocar el vell. El `.crt` sol no hauria estat cap problema.
