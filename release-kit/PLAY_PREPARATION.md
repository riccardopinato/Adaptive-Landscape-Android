# Adaptive Landscape — dichiarazioni Google Play (preparazione)

Checklist PDF App Factory 09/12/2026, sez. 1–12; snapshot main `ae76dea3af9e23dfd078107ad9ee40af2e7041ed`.

## Identità Android verificata da bootstrap
- `BOOTSTRAP_LINUX_MAC.sh` e `BOOTSTRAP_WINDOWS.ps1` usano `flutter create --org it.riccardopinato --project-name adaptive_landscape`. `docs/RELEASE_PLAY_CHECKLIST.md` indica esplicitamente **`it.riccardopinato.adaptive_landscape`** come ID da congelare.
- Il manifest contiene `AdaptiveWallpaperService` con `BIND_WALLPAPER` e setting Flutter; non è un `FOREGROUND_SERVICE` Android dichiarato. Il merged manifest del reale APK resta da verificare.
- L'APK costruito con Flutter default potrebbe avere firma debug e **non va caricato su Play**.

## Obblighi specifici
- [ ] Live Wallpaper: misurare GPU, consumo batteria, riavvio/OEM, compatibilità, accessibilità e privacy; test per scene reali su device.
- [ ] Niente Deskland/GPL third-party assets o app/icone proprietarie senza autorizzazioni; verificare shader/grafica originale, font e licenze.
- [ ] Non dichiarare dock/launcher, controllo Accessibility o media capture se sono studi esterni non integrati.
- [ ] App final: targetSdk36, 16 KB con NDK/librerie native, package/firma, AAB e screenshot del wallpaper reale, non preview web.

## Standard Store
- [ ] Developer/trader/merchant, fiscalità, contatti, categoria, prezzo e paesi approvati dal titolare.
- [ ] Privacy HTML HTTPS pubblica + link in-app, Data Safety sul vero AAB, merged permissions e SDK.
- [ ] Play artwork e screenshot reali, test su device, Internal Testing e closed test se account lo richiede.

Zero gate PASS; tutti i flag provvisori: {"accounts":false,"ads":false,"in_app_purchases":false,"cloud_sync":false,"foreground_service":false,"sensitive_permissions":false}.
