# Studio Valeria Cerasa

Sito dello studio della Dott.ssa Valeria Cerasa, Dottore Commercialista e Revisore Legale a Palermo.

- `index.html` — il sito da pubblicare (pagina unica, nessuna dipendenza da installare).
- `studio-cerasa.html` — versione di lavoro usata per l'anteprima.
- `build.py` — rigenera `index.html` da `studio-cerasa.html`: `python3 build.py`.

## Modulo contatti

Il modulo usa i **moduli Netlify** (`name="contatti"`, `data-netlify="true"`), con campo anti-bot `bot-field` e filtro antispam di Netlify.
Le richieste si leggono nel pannello Netlify → Forms; la notifica email si imposta in Forms → Submission notifications.
Il campo `email` del modulo fa sì che premendo "Rispondi" si scriva direttamente a chi ha compilato il modulo.

## Pubblicazione

Il sito è pubblicato da **Netlify**, collegato a questo repository: ogni modifica sul ramo `main` viene pubblicata in automatico, e ogni pull request riceve un'anteprima gratuita.

Dopo ogni modifica a `studio-cerasa.html` eseguire `python3 build.py` e salvare anche `index.html`.

Il workflow `.github/workflows/pubblica.yml` (*Controlla il sito*) verifica a ogni modifica che `index.html` sia aggiornato e che il modulo sia configurato per i moduli Netlify.
