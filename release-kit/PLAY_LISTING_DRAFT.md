# Adaptive Landscape — bozza descrizioni Play Store (P2, NON APPROVATA)

**Sorgente:** `riccardopinato/Adaptive-Landscape-Android@ac7a613e2b049535a413f1ba2ab71127254186b7`. È un editor Flutter con componente Android `WallpaperService`: la preview Web **non è** un launcher o un wallpaper Android verificato. Non importare codice o asset GPL-3.0 di Deskland.

**Stato:** `SOURCE_ONLY_STORE_LISTING_DRAFT`. Fonte `README.md`, `docs/SCENE_CONTRACT.md`, `docs/RELEASE_PLAY_CHECKLIST.md`, bootstrap Android. Nessuna pubblicazione o conferma fisica.

## Italiano

- Titolo: Adaptive Landscape
- Descrizione breve: Personalizza paesaggi animati come sfondo del tuo telefono Android.

### Descrizione completa (bozza)

Adaptive Landscape offre sfondi animati Android con paesaggi procedurali personalizzabili. Scegli scene e varianti cromatiche, esplora l'anteprima e regola il movimento in base alle tue preferenze.

L'editor permette di indicare manualmente aree occupate dalle icone, dal dock e dai widget nella schermata Home, adattando alcuni elementi del paesaggio. La posizione delle icone non viene letta automaticamente dal launcher: sei tu a impostare le zone nell'editor.

La base sorgente comprende scene Meadow e Beach, profili locali e opzioni di movimento ridotto. La compatibilità e l'effetto visivo dello sfondo effettivo dipendono dal dispositivo Android, dal launcher e dalle impostazioni di risparmio energetico.

Adaptive Landscape non sostituisce il launcher e non sposta le icone: modifica il wallpaper visualizzato dietro la Home.

## English

- Title: Adaptive Landscape
- Short description: Customize animated Android landscapes with manual layout controls.

### Full description (draft)

Adaptive Landscape provides customizable procedural Android live wallpapers. Choose scenes and color variants, explore a preview and adjust motion to suit your preferences.

The editor lets you manually mark areas occupied by home-screen icons, the dock and widgets so the landscape can adapt around them. This is manual calibration: the wallpaper does not automatically read launcher icon positions.

The source includes Meadow and Beach scenes, locally saved profiles and reduced-motion options. Real wallpaper appearance, device compatibility and battery behavior depend on your Android phone, launcher and power settings.

Adaptive Landscape is a live wallpaper, not a replacement launcher. It does not move your installed app icons.

## Obblighi prima della pubblicazione

- [ ] Verificare che ogni frase descriva esclusivamente la release Android costruita dall'esatto `main`; la demo Web non comprova l'aspetto wallpaper.
- [ ] Confermare con il titolare nome, prezzo, pubblico, mercati e branding, senza utilizzare asset, shader o codice GPL di Deskland.
- [ ] Testare `WallpaperService`, permessi, ciclo vita, home icons, widget exclusion, prestazioni GPU/batteria, riavvio e riduzione movimento su telefoni reali.
- [ ] Generare l'AAB definitivo, verificare `applicationId`, target API, librerie native/16 KB, certificato firma e hash esatto.
- [ ] Pubblicare Privacy Policy HTTPS approvata con contatto legale, collegarla dall'app, completare Data Safety e SDK/backup inventory.
- [ ] Registrare screenshot e feature graphics del vero wallpaper Android, non soltanto della preview Web.
- [ ] Completare Play Console, eventuale closed testing e autorizzazione esplicita del titolare.

**Gate ancora NOT_VERIFIED:** `store_listing`, `privacy_public`, `privacy_in_app`, `data_safety`, `physical_qa`, `signed_release`, `play_console`. L'esistenza di questa bozza non produce alcun PASS.
