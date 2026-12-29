# A · Full de referència

| Vull… | Ordre |
| --- | --- |
| Llegir un certificat | `openssl x509 -in c.crt -noout -text` |
| Llegir una petició | `openssl req -in c.csr -noout -text -verify` |
| Veure el d'un servidor | `openssl s_client -connect H:443 -servername H </dev/null` |
| Veure tota la cadena | …`-showcerts` |
| Verificar | `openssl verify -CAfile arrel.crt -untrusted inter.crt c.crt` |
| Clau i certificat fan parella? | `openssl x509 -in c.crt -noout -pubkey` i `openssl pkey -in c.key -pubout` han de ser iguals |
| Empremta | `openssl x509 -in c.crt -noout -fingerprint -sha256` |
| Llegir una CRL | `openssl crl -in r.crl -noout -text` |
| De PEM a PFX (Windows) | `openssl pkcs12 -export -in cadena.crt -inkey c.key -out c.pfx` |
| De PFX a PEM | `openssl pkcs12 -in c.pfx -out tot.pem` |

## Missatges

| Diu | Mira |
| --- | --- |
| `unable to get local issuer certificate` | Falta la intermèdia, o l'arrel no és al client |
| `self-signed certificate in certificate chain` | L'arrel no és al magatzem del client |
| `certificate has expired` | Dates de **tota** la cadena, i el rellotge |
| `Hostname mismatch` | El SAN |
| `unsuitable certificate purpose` | L'*Extended Key Usage* |
| `KEY_VALUES_MISMATCH` | La clau és d'un altre certificat |
| `permission denied` en llegir la clau | Usuari del servei. No facis `chmod 644` |

## Extensions de fitxer

`.pem`, `.crt` i `.cer` solen ser text; `.der`, binari; `.pfx` i `.p12`, certificat **i clau** junts amb contrasenya. El nom no garanteix res: mira la primera línia.
