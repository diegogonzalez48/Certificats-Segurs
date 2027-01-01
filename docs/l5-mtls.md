# L5 · mTLS: el client també

!!! abstract "En 1 minut"
    A TLS normal, només el servidor ensenya certificat. A **mTLS**, tots dos. Ideal entre màquines: no hi ha cap contrasenya per robar d'un fitxer de configuració ni per endevinar.

## Quan sí i quan no

[![A TLS només ensenya certificat el servidor; a mTLS, tots dos](assets/images/tls-i-mtls.svg){ width="800" loading=lazy }](assets/images/tls-i-mtls.svg)

| Sí | No |
| --- | --- |
| Un servidor que envia còpies a un altre | Clients d'una botiga |
| Una API interna | Persones amb mòbil personal |
| VPN i Wi-Fi d'empresa (802.1X) | Quan ningú gestionarà les baixes |

## Al servidor

```nginx
--8<-- "exemples/mtls/nginx.conf"
```

Dues línies fan feines **diferents**:

- `ssl_verify_client on`: tens un certificat **de la nostra CA**?
- `if ($ssl_client_s_dn …)`: ets **tu** qui hi pot entrar?

!!! danger "🔒 Autenticar no és autoritzar"
    Si només poses la primera, **qualsevol** certificat de client de l'empresa entra a tot arreu. És l'error més habitual amb mTLS.

## El que hem mesurat

| Qui s'hi connecta | Resposta |
| --- | --- |
| Sense certificat | 400 |
| `altre.empresa.lab`: certificat bo, però no autoritzat | 403 |
| `copies01.empresa.lab` | 200 |
| `copies01`, **revocat**, amb la llista vella al servidor | **200** |
| `copies01`, revocat, amb la llista nova i `reload` | 400 |

Mira bé la quarta fila. És el tema de la [L6](l6-revocar.md).

## Al client

```bash
curl --cacert arrel.crt --cert copies01.cadena.crt --key copies01.key https://api.empresa.lab:8460/
```

La clau del client és un secret: permisos `600` i un usuari de servei propi.

!!! warning "Les CA públiques ja no hi serveixen"
    Let's Encrypt va deixar d'incloure l'ús de client als seus certificats: per defecte des de l'11 de febrer de 2026, i del tot des del 8 de juliol. Per a mTLS, **CA pròpia**. És més correcte: qui entra a casa teva ho has de decidir tu.

## Comprova què has après

??? question "Dona un avantatge i un inconvenient respecte d'una clau d'API."
    Avantatge: la clau privada no viatja mai, i no es pot capturar pel camí. Inconvenient: cal gestionar emissió, renovació i baixa.

??? question "Per què cal posar també l'arrel a ca-clients.crt?"
    Perquè Nginx ha de poder construir la cadena sencera fins a una arrel. I amb `ssl_crl`, li cal la llista de revocats de **cada** CA de la cadena, també la de l'arrel.
