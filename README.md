# Studio Valeria Cerasa

Sito dello studio della Dott.ssa Valeria Cerasa, Dottore Commercialista e Revisore Legale a Palermo.

- `index.html` — il sito da pubblicare (pagina unica, nessuna dipendenza da installare).
- `studio-cerasa.html` — versione di lavoro usata per l'anteprima.
- `build.py` — rigenera `index.html` da `studio-cerasa.html`: `python3 build.py`.

## Modulo contatti

Il modulo invia le richieste a Formspree (`https://formspree.io/f/mqppqodz`). L'indirizzo è impostato in un solo punto, la costante `FORMSPREE` in `build.py`.

## Pubblicazione

Il sito è pubblicato da GitHub Pages dal ramo `main` (cartella principale): https://smartfacewebdesign.github.io/studio-cerasa/

Dopo ogni modifica a `studio-cerasa.html` eseguire `python3 build.py` e salvare anche `index.html`.

Il workflow `.github/workflows/pubblica.yml` (*Controlla il sito*) parte a ogni modifica su `main` e verifica che `index.html` sia aggiornato e che il modulo punti all'indirizzo Formspree riconosciuto da Formspree.

Per provare il modulo: **Actions › Controlla il sito › Run workflow**, spuntando *Invia una richiesta di prova*. Allo studio arriva un'email con oggetto `[PROVA] Modulo contatti Studio Valeria Cerasa`.
