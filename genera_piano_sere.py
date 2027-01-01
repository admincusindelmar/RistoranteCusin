#!/usr/bin/env python3
"""Piano commerciale delle sere dal lunedì al giovedì, gennaio-marzo 2027 (01.01.2027).

    comunicazione/2027-01_sere-in-settimana/testi.md (i messaggi) + i dati qui sotto
        →  sorgenti/piano-sere-settimana.html  →  pdf/Piano-sere-in-settimana_gennaio-marzo-2027.pdf

Uso: python3 genera_piano_sere.py
"""
import html
import os
import re

from playwright.sync_api import sync_playwright

from genera_cloud import CHROME, QUI, scarica

TESTI = QUI / "comunicazione/2027-01_sere-in-settimana/testi.md"
HTML = QUI / "sorgenti/piano-sere-settimana.html"
PDF = QUI / "pdf/Piano-sere-in-settimana_gennaio-marzo-2027.pdf"

SERE = [
    ("Lunedì", "Aziende e gruppi", "Cene di lavoro e tavoli riservati, con menù unico deciso prima.", "30, 45 o 65"),
    ("Martedì", "Circoli e associazioni", "Cene sociali, compleanni, squadre. Una parte della sala è per loro.", "da 30"),
    ("Mercoledì", "Mercoledì del calice", "Porto franco con tre calici toscani scelti e raccontati dalla sala. È la sera per la coppia che ama il vino.", "45 €, calici 20"),
    ("Giovedì", "Giovedì alla livornese", "Paccheri cacciuccati e baccalà alla livornese, acqua e caffè compresi. È la sera per i livornesi.", "30"),
]
DECISIONI = [
    ("Mercoledì del calice", "Porto franco a 45 più i calici «La Toscana» a 20: sono i prezzi che avete già, senza sconti.", "5 gennaio"),
    ("Giovedì alla livornese", "Il menù a 30 può essere aperto a tutti il giovedì? Prima la cucina calcola il costo dei due piatti: al massimo 8,20 € a persona, acqua e caffè compresi, per stare al 30%.", "5 gennaio"),
    ("Serata di venerdì 29 gennaio", "Tenuta del Buonamico. Prezzo definitivo, da 60 in su, e se i vini sono compresi: serve prima dell'invito.", "4 gennaio"),
    ("San Valentino, domenica 14 febbraio", "Il prezzo c'è (68). Resta da scegliere: pranzo, cena o tutti e due.", "20 gennaio"),
    ("Serata di venerdì 26 febbraio", "Cantina Terlano. Prezzo definitivo.", "29 gennaio"),
    ("Festa della donna, lunedì 8 marzo", "Consigliato Porto franco a 45, più la carta: nessun menù nuovo da preparare.", "15 febbraio"),
    ("Pasqua 28 e Pasquetta 29 marzo", "Menù e prezzo dei due pranzi. Il 26 è Venerdì Santo, con La Fralluca: il menù della serata va controllato, che sia tutto di pesce.", "22 febbraio"),
]
SERATE = [
    ("29 gennaio", "Tenuta del Buonamico", "Il mercoledì prima si fa assaggiare il suo rosato, Dea Rosa."),
    ("26 febbraio", "Cantina Terlano", ""),
    ("26 marzo", "La Fralluca", "Venerdì Santo: menù di pesce. Pasqua è il 28."),
    ("30 aprile", "Relais <i>(nome completo da scrivere)</i>", "Vigilia del Primo Maggio: si annuncia prima."),
    ("28 maggio", "J. Hofstätter", ""),
    ("25 giugno", "Freccianera", ""),
    ("30 luglio", "Antinori", ""),
    ("15 agosto", "Campo al Noce", "È <b>domenica</b> di Ferragosto, l'unica fuori dal venerdì: da confermare. L'ultimo venerdì è il 27."),
    ("24 settembre", "Levii", ""),
    ("29 ottobre", "Relais", "Seconda volta dopo aprile: da confermare."),
    ("26 novembre", "Ruffino", ""),
]
PASSI = [
    ("4 settimane prima", "Prezzo definitivo, vini e menù confermati con la cantina."),
    ("3 settimane prima", "Invito in anteprima a chi è già venuto a una serata. Due giorni dopo, a tutta la lista."),
    ("10 giorni prima", "Post e scheda Google. Si guarda quanti posti restano."),
    ("3 giorni prima", "Ultimo invito, solo se ci sono ancora posti."),
    ("Il giorno prima", "Conferma a chi ha prenotato. Allergie e intolleranze alla cucina."),
    ("Il giorno dopo", "Grazie, link per la recensione e data della serata seguente."),
]
# (date, titolo, [cose da fare])
SETTIMANE = [
    ("4 – 10 gennaio", "Si prepara", ["Gioacchino decide le due sere fisse.", "Noemi prepara l'elenco di 40 aziende e 15 associazioni: nome, persona, mail.", "Prova in sala dei tre calici: almeno due persone, oltre a Gioacchino e Noemi, sanno raccontarli.", "<b>Martedì 5: messaggio 11 a chi è già venuto a una serata. Giovedì 7: messaggio 12 a tutta la lista</b> e post con il calendario.", "Cartoncini per la reception del Rex e per i saluti in sala."]),
    ("11 – 17 gennaio", "Parte il mercoledì", ["Lunedì 11: messaggio 1 alla lista e post.", "Martedì 12: messaggio 3 alle prime 20 aziende.", "<b>Mercoledì 13: primo Mercoledì del calice.</b>"]),
    ("18 – 24 gennaio", "Parte il giovedì", ["Lunedì 18: messaggio 2 alla lista e post. Visite ai B&amp;B vicini (messaggio 6).", "Martedì 19: messaggio 4 a chi non ha risposto, messaggio 3 alle altre 20 aziende.", "<b>Giovedì 21: primo Giovedì alla livornese.</b>"]),
    ("25 – 31 gennaio", "La serata di gennaio", ["Lunedì 25: si apre San Valentino, messaggio e post.", "<b>Venerdì 29, ore 20.30: Tenuta del Buonamico.</b> In sala si invita ogni tavolo al mercoledì o al giovedì.", "Sabato 30: messaggio 14 a chi c'era. Domenica 31: primo controllo dei numeri."]),
    ("1 – 7 febbraio", "Le associazioni", ["Martedì 2: messaggio 5 a 15 associazioni.", "Venerdì 5: promemoria di San Valentino. Si apre la serata del 26, prima a chi c'era a gennaio.", "Chi ha una gift card in scadenza il 28 riceve un invito dal lunedì al giovedì."]),
    ("8 – 14 febbraio", "San Valentino", ["Mercoledì 10, le Ceneri: al Mercoledì del calice si può proporre il baccalà in dolceforte della carta.", "<b>Domenica 14: San Valentino.</b>", "Si controlla il mercoledì: dopo cinque sere, tiene o va cambiato?"]),
    ("15 – 21 febbraio", "Si guarda a marzo", ["Lunedì 15: grazie a chi è venuto a San Valentino (messaggio 8).", "Giovedì 18: messaggio 7 per la Festa della donna.", "Si controlla il giovedì, dopo cinque sere."]),
    ("22 – 28 febbraio", "La serata di febbraio", ["Martedì 23: seconda mail alle aziende che hanno risposto, per marzo e aprile.", "<b>Venerdì 26, ore 20.30: Cantina Terlano.</b>", "Domenica 28: secondo controllo dei numeri. Scadono le gift card di Natale."]),
    ("1 – 7 marzo", "Otto marzo e Pasqua", ["Lunedì 1: si aprono insieme Pasqua e la serata del 26 con La Fralluca: un messaggio solo.", "Giovedì 4: si chiudono i tavoli grandi dell'8 marzo."]),
    ("8 – 14 marzo", "Festa della donna", ["<b>Lunedì 8: Festa della donna.</b> Si raccolgono i contatti, con il consenso.", "Martedì 9: messaggio 8 a chi è venuto per la prima volta."]),
    ("15 – 21 marzo", "Festa del papà", ["Lunedì 15: promemoria per il Venerdì Santo.", "<b>Venerdì 19: Festa del papà.</b>"]),
    ("22 – 31 marzo", "Pasqua e bilancio", ["<b>Venerdì 26, ore 20.30: La Fralluca (Venerdì Santo). Domenica 28: Pasqua. Lunedì 29: Pasquetta.</b>", "Mercoledì 31: bilancio dei tre mesi. Si tengono le sere che hanno portato gente, si cambiano le altre."]),
]
CONTATTI = [
    ("Porto e spedizioni", "agenzie marittime, spedizionieri, terminal, armatori", 12),
    ("Studi professionali", "notai, avvocati, commercialisti, architetti", 10),
    ("Industria e servizi", "aziende di Livorno, Rosignano e Collesalvetti", 10),
    ("Banche, assicurazioni, concessionari", "filiali e agenzie con ospiti da fuori", 8),
    ("Circoli e associazioni", "club di servizio, circoli nautici e sportivi, associazioni culturali, ordini professionali", 15),
]

CSS = """
  :root { --blu:#152b61; --champagne:#d6c6a5; --avorio:#f4ede2; --sec:#675e53; --f:"Cormorant Garamond", Garamond, serif; }
  @page { size: A4; margin: 14mm 16mm 13mm 16mm; }
  * { box-sizing: border-box; }
  body { margin:0; font-family:var(--f); font-weight:500; color:var(--blu); font-size:16px; line-height:20px;
         font-variant-numeric: lining-nums; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
  .testa { text-align:center; margin-bottom:5mm; } .testa img { height:10mm; display:block; margin:0 auto 3mm; }
  .eti { font-size:12px; font-weight:700; letter-spacing:.22em; text-transform:uppercase; margin:0; }
  h1 { font-weight:500; font-size:36px; line-height:39px; margin:2mm 0 0; }
  .sotto { font-style:italic; font-size:19px; line-height:23px; margin:2mm 0 0; color:var(--sec); }
  h2 { font-size:13px; font-weight:700; letter-spacing:.2em; text-transform:uppercase; margin:6mm 0 2.5mm; display:flex; align-items:center; gap:3mm; break-after:avoid; }
  h2::after { content:""; flex:1; height:1px; background:var(--champagne); }
  p { margin:0 0 2mm; } b { font-weight:700; }
  ul { margin:0; padding:0; list-style:none; }
  li { position:relative; padding-left:6.5mm; margin:0 0 1.2mm; }
  li::before { content:""; position:absolute; left:0; top:4px; width:3.3mm; height:3.3mm; border:1px solid var(--blu); }
  .riquadro { background:var(--avorio); border-left:2px solid var(--champagne); padding:3.5mm 5mm 2.5mm; }
  table { width:100%; border-collapse:collapse; font-size:15.5px; line-height:19px; }
  th { font-size:11.5px; letter-spacing:.13em; text-transform:uppercase; font-weight:700; text-align:left; background:var(--blu); color:#fff; padding:2mm 2.5mm; }
  td { border-bottom:1px solid var(--champagne); padding:1.9mm 2.5mm; vertical-align:top; } tr { break-inside:avoid; }
  td.n, th.n { text-align:right; white-space:nowrap; } .vuota td { height:6.8mm; padding-top:.7mm; padding-bottom:.6mm; } .vuota td + td { border-left:1px solid var(--champagne); }
  .sett { display:grid; grid-template-columns:37mm 1fr; column-gap:4mm; break-inside:avoid; border-top:1px solid var(--champagne); padding:2.4mm 0 1.6mm; }
  .sett .d { font-size:12px; font-weight:700; letter-spacing:.06em; color:var(--sec); } .sett h3 { font-size:18px; line-height:20px; font-weight:600; margin:0; }
  .pagina { break-before:page; }
  .msg { border:1px solid var(--champagne); padding:3mm 5mm 1.5mm; margin:0 0 4mm; } .msg p { margin:0 0 2mm; break-inside:avoid; }
  .msg .lista { padding-left:4mm; } h2.m { margin-top:3mm; } .nb { white-space:nowrap; }
"""


def riga(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t


def messaggi():
    corpo = TESTI.read_text().split("\n## ")
    intro = corpo[0].split("\n\n", 1)[1].strip()
    out = [f'<p class="riquadro">{riga(intro)}</p>']
    for s in corpo[1:]:
        titolo, testo = s.split("\n", 1)
        par = []
        for p in testo.strip().split("\n\n"):
            righe = [riga(r[2:] if r.startswith("- ") else r) for r in p.split("\n")]
            par.append("<p>" + "<br>".join(("· " if o.startswith("- ") else "") + r for o, r in zip(p.split("\n"), righe)) + "</p>")
        out.append(f'<h2 class="m">{riga(titolo)}</h2><div class="msg">{"".join(par)}</div>')
    return "".join(out)


def pagina():
    sere = "".join(f"<tr><td><b>{a}</b></td><td><b>{b}</b><br>{c}</td><td class=n>{d}{"" if "€" in d else " €"}</td></tr>" for a, b, c, d in SERE)
    dec = "".join(f"<tr><td><b>{a}</b><br>{b}</td><td class=n>{c}</td></tr>" for a, b, c in DECISIONI)
    sett = "".join(f'<div class="sett"><div><p class="d">{d}</p></div><div><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in v)}</ul></div></div>' for d, t, v in SETTIMANE)
    con = "".join(f"<tr><td><b>{a}</b><br>{b}</td><td class=n>{n}</td></tr>" for a, b, n in CONTATTI)
    sre = "".join(f"<tr><td class=nb><b>{a}</b></td><td><b>{b}</b></td><td>{c}</td></tr>" for a, b, c in SERATE)
    pas = "".join(f"<tr><td class=nb><b>{a}</b></td><td>{b}</td></tr>" for a, b in PASSI)
    num = "".join(f"<tr><td>{d}</td>" + "<td></td>" * 6 + "</tr>" for d, _, _ in SETTIMANE)
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Cusin · Piano delle sere in settimana</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<div class="testa"><img src="cusin-monogramma-blu.png" alt=""><p class="eti">Gennaio – marzo 2027</p><h1>Una sera, un motivo per venire</h1><p class="sotto">Il piano per le cene dal lunedì al giovedì</p></div>
<div class="riquadro"><p><b>L'obiettivo.</b> Far crescere la media delle persone a cena dal lunedì al giovedì: <b>16 a gennaio, 22 a febbraio, 26 a marzo</b>.</p>
<p><b>Come.</b> Ogni sera ha un solo motivo e un solo pubblico, sempre uguale per tre mesi. Nessuno sconto: si usano menù e prezzi che Cusin ha già.</p>
<p><b>Da dove si comincia.</b> Dal mercoledì e dal giovedì, che a novembre e dicembre sono state le sere con meno ospiti.</p></div>
<h2>Le quattro sere</h2><table><tr><th>Sera</th><th>Che cosa</th><th class=n>A persona</th></tr>{sere}</table>
<p style="margin-top:2mm">La carta resta disponibile ogni sera. Questo piano continua il «Piano di 8 settimane» del 19 dicembre, che chiedeva una sera fissa: qui diventano due. Il calice o il dolce in omaggio di quel piano non si usano più, per restare alla regola «niente promozioni».</p>
<h2>Come si leggono i numeri</h2><ul><li><b>Una sera fissa si giudica dopo cinque settimane,</b> non dopo la prima.</li><li><b>Sotto le 12 persone di media</b> alla quinta settimana: si cambia la proposta o il giorno.</li><li><b>Sopra le 25:</b> si tiene com'è e si spinge la sera accanto.</li><li><b>Aziende:</b> su 40 mail, 3 o 4 tavoli prenotati sono un buon inizio (è una stima, da verificare sul campo). Se non arriva niente, si passa alle visite di persona.</li><li><b>Mai oltre 50–55 ospiti a servizio:</b> la sala tranquilla è ciò che vendiamo.</li></ul>
<h2 class="pagina" style="margin-top:0">Le serate con il cantiniere · 2027</h2>
<div class="riquadro"><p><b>Ore 20.30 · al massimo 55 ospiti · da 60 € a persona.</b> Una cantina al mese, l'ultimo venerdì, con chi fa il vino in sala. Cantine e menù sono già decisi.</p></div>
<table style="margin-top:3mm"><tr><th>Data</th><th>Cantina</th><th>Da ricordare</th></tr>{sre}</table>
<h2>Ogni serata, sempre gli stessi passi</h2><table>{pas}</table>
<p style="margin-top:2mm">Queste serate sostituiscono le proposte a tema di gennaio, febbraio e marzo. In sala, a ogni tavolo: «Se vi è piaciuto stasera, il mercoledì i vini li scegliamo noi, piatto per piatto».</p>
<h2 class="pagina" style="margin-top:0">Che cosa decide Gioacchino</h2><table><tr><th>Decisione e consiglio</th><th class=n>Entro il</th></tr>{dec}</table>
<h2>Chi contattare</h2><table><tr><th>Gruppo</th><th class=n>Contatti</th></tr>{con}</table>
<p style="margin-top:2mm">Si parte da chi è già stato a cena da noi per lavoro: risponde molto più spesso. Ogni contatto ha una persona e una mail, non un indirizzo generico. Chi chiede di non ricevere altro si toglie subito dall'elenco.</p>
<h2 class="pagina" style="margin-top:0">Il calendario</h2>{sett}
<h2>I numeri, ogni domenica</h2><p>Si scrivono le persone a cena di ogni sera. «Nuovi» sono i tavoli venuti per la prima volta; «gruppi» le richieste arrivate da aziende e associazioni.</p>
<table class="vuota"><tr><th>Settimana</th><th>Lun</th><th>Mar</th><th>Mer</th><th>Gio</th><th>Nuovi</th><th>Gruppi</th></tr>{num}</table>

<h2 class="pagina" style="margin-top:0">I messaggi pronti</h2>{messaggi()}
</body></html>"""


def main():
    HTML.write_text(pagina())
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None)
        pg = b.new_page()
        pg.route("https://fonts.googleapis.com/**", scarica)
        pg.route("https://fonts.gstatic.com/**", scarica)
        pg.goto(HTML.as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        if not pg.evaluate("[...document.fonts].filter(f => f.status == 'loaded').length"):
            raise SystemExit("STOP: i caratteri di Google Fonts non si sono caricati")
        pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        b.close()
    print("creato", PDF.relative_to(QUI))


if __name__ == "__main__":
    main()
