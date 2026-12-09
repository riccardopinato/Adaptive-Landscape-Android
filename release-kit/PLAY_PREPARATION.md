# Adaptive Landscape (Deskland) — pre-onboarding Play senza falsa certificazione

Snapshot `ae76dea3af9e23dfd078107ad9ee40af2e7041ed`, checklist App Factory Google Play 09/12/2026, sez. 1–12. **BOOTSTRAP_ANDROID_ID_UNRESOLVED:** Flutter sorgente overlay senza android/ committato; scaffold e Live Wallpaper nativo generato da workflow

## Specificità
- [ ] Live Wallpaper, rendering GPU, batteria e avvio in background: privacy/performance, service lifecycle e permessi effettivi nel manifest generato.
- [ ] Riconciliare scene/asset, licenze font/shader, pacchetti e proprietà di terzi prima del listing.
- [ ] Il Web preview e un APK QA generato non certificano la release Play né il pacchetto Android stabile.

## Checklist comune finché non è definita una vera release Android
- [ ] Fissare package ID, targetSdk e build di release verificabile, versione, firma e SHA AAB.
- [ ] Inventariare SDK e merged manifest, consenso, rete, dati privati, backup, dati di localizzazione, cloud, annunci e Billing realmente presenti.
- [ ] Scrivere/ospitare privacy policy HTTPS per app, accesso dentro l'app, Data Safety nel portale e cancellazione account dove applicabile.
- [ ] Definire trader/merchant/fiscalità/contatti/paesi/prezzo tramite titolare e professionista.
- [ ] Store listing veritiero, contenuti licenziati, icona e screenshot reali, test su device e Internal Testing / closed test secondo account.
- [ ] Solo quando package e AAB diventano verificabili adottare Release Kit v1 con 14 gate senza promozioni PASS.

La registrazione STAGING.json NON è un manifest Release Kit, Play Console e signing non sono stati toccati.
