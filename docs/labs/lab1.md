# Lab 1 · La CA d'empresa.lab

**2 hores, en parelles.** Un fa de CA i l'altre d'administrador del web. Que no comparteixin cap clau privada.

## Part A · La CA (30 min)

1. Crea-la: `exemples/ca/ca.sh crea ca-lab`.
2. Mira les diferències entre arrel i intermèdia: `openssl x509 -in … -noout -text | grep -A1 -E 'Basic|Issuer|Not After'`.
3. Passa al company **només** `arrel.crt`. Com sap que és el teu i no el d'un altre? Llegiu-vos l'empremta en veu alta:

    ```bash
    openssl x509 -in arrel.crt -noout -fingerprint -sha256
    ```

## Part B · El web (45 min)

1. L'administrador fa la clau i el CSR al seu equip:

    ```bash
    openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
      -keyout web.key -out web.csr -subj "/CN=web.empresa.lab"
    ```

2. La CA el rep. **Què ha de comprovar abans de signar?**
3. Signa'l tu amb `openssl x509 -req`, sense el guió, amb un fitxer d'extensions propi. Copia les idees de `ca.sh`.
4. Configura Nginx amb la cadena i prova'l amb `curl --cacert`.

## Part C · Un client (30 min)

Afegeix mTLS a partir d'`exemples/mtls/nginx.conf`. Emet dos certificats de client i fes que només un hi pugui entrar.

## Part D · El desastre (15 min)

La clau del client autoritzat s'ha pujat a un repositori públic. Fes que deixi de funcionar i **demostra-ho**.

??? success "Què s'ha de veure"
    - **B.2**: que qui ho demana controla aquell nom, que el CSR no demana noms de més i que l'empremta de la petició és la que diu l'administrador.
    - **B.3**: el SAN ha de ser al fitxer d'extensions; sense, `curl` diu que el nom no coincideix.
    - **C**: 200 per a un, 403 per a l'altre, 400 sense certificat.
    - **D**: no n'hi ha prou de revocar. Cal copiar la CRL (amb la de l'arrel també) i recarregar Nginx. Si encara surt 200, el servidor té la llista vella.

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Cap clau privada ha sortit de l'equip on es va crear | 25 % |
| Cadena correcta, sense `-k` enlloc | 25 % |
| Autenticació i autorització separades | 25 % |
| Revocació demostrada | 25 % |
