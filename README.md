# Certificats segurs

**🌐 Web: <https://diegogonzalez48.github.io/Certificats-Segurs/>**

CA pròpia amb OpenSSL i step-ca, ACME, renovació, mTLS, revocació i vuit webs trencats per diagnosticar. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0374, 0375, 0378, C037 i 0379). Unes 12 hores.

| Carpeta | Què fa |
| --- | --- |
| `exemples/ca` | CA de dos nivells amb OpenSSL: crea, emet i revoca |
| `exemples/step` | Instal·la step-ca comprovant l'empremta |
| `exemples/caduca` | Diu quanta vida queda a cada certificat |
| `exemples/mtls` | Nginx que exigeix certificat al client |
| `exemples/trencats` | Nou webs per al lab 2 |

## Proves

```bash
sudo apt install nginx-light curl python3-cryptography
sudo proves/prova.sh --step
```

A GitHub, amb Ubuntu 26.04, quan canvien els guions i l'1 de cada mes.

**No provat:** les unitats de systemd de la L4, AD CS i les ordres de Windows, AlmaLinux, una CA pública, i els laboratoris amb alumnat.

## Manteniment

step-ca 0.31.0 i step 0.31.1 s'actualitzen **a mà** a `exemples/step/installa.sh` (versió i empremta): Dependabot no els vigila. Cada curs, repassa les durades de la portada.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
