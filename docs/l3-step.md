# L3 · step-ca i ACME

!!! abstract "En 1 minut"
    **step-ca** és una CA que contesta per xarxa. **ACME** és el protocol de Let's Encrypt: el servidor demostra que controla el nom i rep el certificat, sense persones pel mig. Tots dos junts: el teu Let's Encrypt privat.

## Instal·lar

```bash
sudo exemples/step/installa.sh
```

Baixa step-ca 0.31.0 i step 0.31.1 (16/12/2026), i **comprova l'empremta abans d'instal·lar**. Si surt una versió nova, canvia versió i empremta alhora.

## Engegar-la al laboratori

```bash
export STEPPATH=$PWD/ca-step
step ca init --name "Lab" --dns ca.empresa.lab --dns localhost \
  --address 127.0.0.1:9443 --provisioner admin --deployment-type standalone
step ca provisioner add acme --type ACME
step-ca ca-step/config/ca.json
```

T'inventes una contrasenya: protegeix la clau de la intermèdia. En un servei de debò va en un fitxer que només llegeix l'usuari `step`, i la clau de l'arrel (`secrets/root_ca_key`) **es treu de la màquina**.

## Demanar-ne un

En un altre terminal, amb el mateix `STEPPATH`:

```bash
step ca certificate localhost s.crt s.key
step certificate inspect s.crt --short
```

Dura **24 hores**. No és un error: és el valor de fàbrica, i és una idea molt bona.

## Per què 24 hores

| | 1 any | 24 hores |
| --- | --- | --- |
| Et roben la clau | La fan servir fins a un any | Fins demà |
| Es pot renovar a mà | Sí, i s'oblida | No: obliga a automatitzar |
| Cal revocar? | Sí, i sovint no funciona | Gairebé mai |

Si un aparell no sap renovar-se, dona-li més durada **només a ell**, amb un proveïdor (*provisioner*) a part i `--x509-max-dur`.

## ACME

```bash
sudo --preserve-env=STEPPATH step ca certificate localhost a.crt a.key --provisioner acme --standalone
```

Què ha passat (repte **http-01**):

1. El client demana un certificat per a `localhost`.
2. La CA respon: «posa aquest text a `http://localhost/.well-known/acme-challenge/…`».
3. La CA hi va i el llegeix. Per això cal el **port 80**, i per això `sudo`.
4. Certificat emès. Cap contrasenya.

| Repte | Com es demostra | Quan |
| --- | --- | --- |
| **http-01** | Un fitxer al port 80 | Web accessible per la CA |
| **dns-01** | Un registre TXT | Comodins (`*.empresa.lab`) o servidors sense port 80 |
| **tls-alpn-01** | Al mateix port 443 | Si el 80 està tancat |

Certbot, Caddy, Traefik o Nginx Proxy Manager parlen ACME: només cal donar-los l'adreça de la teva CA i la teva arrel.

## Comprova què has après

??? question "Amb ACME, qui decideix si un servidor pot tenir el certificat de nomines.empresa.lab?"
    Qui controla aquell nom al DNS o aquella màquina. Per això el DNS intern s'ha de protegir tant com la CA.

??? question "La CA cau tres hores. Què passa amb certificats de 24 h?"
    Res, si es renoven quan en queda un terç: hi ha unes 8 hores de marge. Si caigués tot un dia, tot s'aturaria. La CA és un servei crític: còpies i vigilància.
