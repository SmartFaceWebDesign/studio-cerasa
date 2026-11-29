# Studio Cerasa

Sito dello studio della Dott.ssa Valeria Cerasa, Dottore Commercialista e Revisore Legale a Palermo.

- `index.html` — il sito da pubblicare (pagina unica, nessuna dipendenza da installare).
- `studio-cerasa.html` — versione di lavoro usata per l'anteprima.
- `build.py` — rigenera `index.html` da `studio-cerasa.html`: `python3 build.py`.

## Modulo contatti

Il modulo invia le richieste a Formspree (`https://formspree.io/f/mqppqodz`). L'indirizzo è impostato in un solo punto, la costante `FORMSPREE` in `build.py`.

## Pubblicazione

Il workflow `.github/workflows/pubblica.yml` parte a ogni modifica su `main`:

1. genera `index.html` con `build.py`;
2. controlla che il modulo punti all'indirizzo Formspree e che Formspree lo riconosca;
3. pubblica il sito su GitHub Pages.

Per provare il modulo: **Actions › Pubblica il sito › Run workflow**, spuntando *Invia una richiesta di prova*. Allo studio arriva un'email con oggetto `[PROVA] Modulo contatti Studio Cerasa`.
