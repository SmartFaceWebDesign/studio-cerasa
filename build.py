# Crea index.html per l'hosting a partire da studio-cerasa.html (la versione dell'anteprima Claude)
import re, sys

# Indirizzo del modulo contatti su Formspree: cambiarlo solo qui
FORMSPREE = "https://formspree.io/f/mqppqodz"

src = open("studio-cerasa.html", encoding="utf-8").read()
src, n = re.subn(r'(<form id="contact-form" action=")[^"]*(")', r'\g<1>' + FORMSPREE + r'\g<2>', src)
assert n == 1, "modulo contatti non trovato"
# Sul sito pubblicato il tema dipende solo dal sistema operativo: niente override data-theme
src = re.sub(r':root\[data-theme="dark"\] \{.*?\}\n', '', src, flags=re.S)
src = src.replace(':root[data-theme="dark"] .err { color: #f2b8b5; }\n', '')
src = src.replace(':root:not([data-theme="light"]) ', ':root ')
src = src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
src = src.replace('<title>Studio Cerasa</title>', '<title>Studio Cerasa · Dott.ssa Valeria Cerasa, Commercialista a Palermo</title>')
src = src.replace('--mono: "IBM Plex Mono"', 'color-scheme: light dark;\n  --mono: "IBM Plex Mono"', 1)
src = src.replace('background: color-mix(in srgb, var(--bg) 92%, transparent);', 'background: var(--bg);\n  background: color-mix(in srgb, var(--bg) 92%, transparent);')
head_end = src.index('</style>') + len('</style>')
head = '''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f4f7f5">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0f1a16">
<meta name="description" content="Studio della Dott.ssa Valeria Cerasa, Dottore Commercialista e Revisore Legale a Palermo: dichiarazioni dei redditi, partite IVA, contabilità, consulenza societaria.">
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "AccountingService",
  "name": "Studio Cerasa",
  "description": "Studio della Dott.ssa Valeria Cerasa, Dottore Commercialista e Revisore Legale",
  "telephone": "+39 320 112 4538",
  "email": "studio.cerasavaleria@gmail.com",
  "vatID": "IT03586260824",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Via Imperatore Federico, 104",
    "postalCode": "90143",
    "addressLocality": "Palermo",
    "addressRegion": "PA",
    "addressCountry": "IT"
  },
  "openingHours": "Mo-Fr 09:00-13:00, Mo-Fr 15:00-18:30"
}
</script>
<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>
'''
out = head + src[:head_end] + '\n</head>\n<body>\n' + src[head_end:].lstrip('\n') + '</body>\n</html>\n'
assert 'data-theme' not in out
open("index.html", "w", encoding="utf-8").write(out)
