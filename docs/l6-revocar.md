# L6 · Quan es filtra la clau

!!! abstract "En 1 minut"
    Revocar és dir «aquest ja no val». El problema és que **algú ho ha d'escoltar**. Sovint, ningú ho fa.

## Els passos, en ordre

1. **Clau nova.** Renovar amb la mateixa clau no arregla res.
2. Certificat nou i servei recarregat.
3. **Revoca** el vell.
4. Reparteix la llista i **comprova que el vell ja no entra**.
5. Esbrina com es va filtrar ([Incidents segurs](https://diegogonzalez48.github.io/Incidents-Segurs/)).

```bash
exemples/ca/ca.sh revoca ca-lab copies01.empresa.lab
openssl crl -in ca-lab/inter/revocats.crl -noout -text | grep -A2 'Serial Number'
```

## Qui se n'assabenta

| Manera | Com funciona | El problema |
| --- | --- | --- |
| **CRL** | Una llista signada que es baixa | Si no s'actualitza, no serveix |
| **OCSP** | Es pregunta per cada certificat | Diu a la CA quins webs visites. Let's Encrypt el va tancar el 2025 |
| **Caducitat curta** | No cal preguntar res | Obliga a automatitzar |

La nostra prova: vam revocar `copies01` i **va continuar entrant** fins que vam copiar la llista nova al servidor i el vam recarregar. La CA havia fet la seva feina. El servidor no ho sabia.

!!! danger "🔒 I la CRL també caduca"
    Les nostres duren 30 dies. Si ningú en fa una de nova, Nginx rebutja **tothom**. Millor això que deixar entrar un revocat, però posa-la a la vigilància.

!!! tip "Substitueix el fitxer, no el reescriguis"
    Des de la 1.27.4, Nginx reaprofita en el `reload` els fitxers TLS que creu que no han canviat: ho mira per l'inode i la data. A les nostres proves amb Ubuntu 26.04, una llista reescrita dins del mateix segon **no es va tornar a llegir**, i el revocat continuava entrant. Escriu-la en un fitxer nou i fes `mv`:

    ```bash
    cat inter.crl arrel.crl > crl.nova && mv crl.nova crl.pem && sudo systemctl reload nginx
    ```

## I si és la clau d'una CA?

| Quina | Què toca fer |
| --- | --- |
| **Intermèdia** | L'arrel la revoca, en signa una de nova i es tornen a emetre **tots** els certificats |
| **Arrel** | Treure-la de tots els equips, un per un, i començar de zero |

Per això l'arrel no està endollada.

## Trobar claus oblidades

```bash
sudo find / -xdev -type f \( -name '*.key' -o -name '*.pem' -o -name '*.pfx' \) -perm /044 2>/dev/null
```

Fitxers amb aspecte de clau que **pot llegir més gent**. I als repositoris, [Git segur](https://diegogonzalez48.github.io/Git-Segur/): una clau pujada un sol cop ja és pública.

## Comprova què has après

??? question "Has revocat el certificat i has emès el nou amb la mateixa clau. Què has aconseguit?"
    Res: qui té la clau robada pot fer servir el certificat nou, que és públic.

??? question "Certificats de 24 h. Et roben una clau a les 10. Cal revocar?"
    Segurament no compensa muntar tota la distribució de llistes. Cal treure el permís de renovar i, si és urgent, bloquejar l'equip. L'endemà ja no val.
