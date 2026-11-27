# Newsletter Dindy N.3 · 14 novembre 2026 — stesso modello HTML del N.2
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = 'https://raw.githubusercontent.com/albertopetti14-creator/dindy-social-media/main/newsletter/icone/'
LAB = "font-family:'Archivo Expanded',Archivo,'Helvetica Neue',Arial,sans-serif;font-size:11px;letter-spacing:2px;text-transform:uppercase;font-weight:600;"
RED, INK, GRN = '#E8694A', '#0E0F0E', '#3B8C5E'


PREVIEW = 'Il Nasdaq verso il novembre peggiore dal 2008, BTP con rendimenti in calo, Black Friday: la settimana dei tuoi soldi in 3 minuti.'
SUBJECT = 'Il Nasdaq verso il novembre peggiore dal 2008.'

def link(u, t): return f'<a href="{u}" style="color:#8C918B;text-decoration:underline;">{t}</a>'

def stats(items):
    cells = []
    for lab, val, col, note in items:
        cells.append(f'''<td width="31%" valign="top" style="background:#F1F2EF;border-radius:18px;padding:16px 16px;">
            <div style="font-size:13px;color:#5C615B;">{lab}</div>
            <div class="stn" style="font-size:30px;line-height:36px;font-weight:600;letter-spacing:-1px;color:{col};">{val}</div>
            <div style="font-size:12px;color:#8C918B;">{note}</div></td>''')
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:22px;"><tr>' + '<td width="2%"></td>'.join(cells) + '</tr></table>'

def card(n, tag, title, grey, body, stat_html, dindo, fonti):
    return f'''
  <tr><td class="px" style="padding:0 24px 16px 24px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFFFFF;border-radius:28px;border:1px solid #E3E5E0;">
      <tr><td class="cp" style="padding:28px 28px 24px 28px;">
        <table role="presentation" cellpadding="0" cellspacing="0"><tr>
          <td style="width:34px;height:34px;border-radius:17px;background:#2C4337;color:#FFFFFF;text-align:center;font-size:14px;font-weight:600;font-family:Geist,'Helvetica Neue',Helvetica,Arial,sans-serif;">{n}</td>
          <td style="padding-left:12px;{LAB}color:#44614F;">{tag}</td>
        </tr></table>
        <div style="padding-top:18px;font-size:25px;line-height:29px;font-weight:600;letter-spacing:-0.8px;color:#0E0F0E;">{title} <span style="color:#8C918B;">{grey}</span></div>
        <div style="padding-top:12px;font-size:16px;line-height:25px;color:#5C615B;">{body}</div>
        {stat_html}
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:22px;"><tr>
          <td width="44" valign="top" style="padding-right:10px;"><img src="{ICON}dindo.png" width="44" height="44" alt="Dindo" style="display:block;border:0;"></td>
          <td valign="top" style="background:#E4EFE8;border-radius:6px 22px 22px 22px;padding:14px 18px 16px 18px;">
            <div style="{LAB}font-size:10px;color:#2C4337;">Dindo · cosa cambia per te</div>
            <div style="padding-top:7px;font-size:15px;line-height:23px;color:#1F3328;">{dindo}</div>
          </td>
        </tr></table>
        <div style="padding-top:14px;font-size:12px;line-height:18px;color:#8C918B;">Fonti: {fonti}</div>
      </td></tr>
    </table>
  </td></tr>'''

S = {
 'w247': 'https://247wallst.com/investing/2026/11/27/the-nasdaq-needs-two-huge-days-to-dodge-its-worst-november-since-2008/',
 'so25': 'https://www.soldionline.it/notizie/mercati-esteri/wall-street-chiusura-25-novembre-2026-nasdaq',
 'ansa25': 'https://www.ansa.it/sito/notizie/topnews/2026/11/25/borsa-milano-chiude-in-deciso-calo-181_afda4529-e7fd-4e99-bb7c-0fabeb32ddc2.html',
 'ansa26': 'https://www.ansa.it/sito/notizie/economia/2026/11/26/borsa-milano-chiude-in-forte-rialzo-236_4dcf4e5a-cc42-4c52-9da2-e23050aca16e.html',
 'quif27': 'https://quifinanza.it/dirette/la-borsa-del-27-novembre-futures-ancora-positivi-dopo-i-rialzi-di-ieri/1026006/',
 'asta': 'https://it.investing.com/news/stock-market-news/btp-il-tesoro-colloca-i-decennali-con-rendimenti-in-calo-allasta-di-fine-mese-3667441',
 'istat': 'https://www.istat.it/wp-content/uploads/2026/11/CS_Prezzi-al-consumo_Def_Ottobre2026.pdf',
 'money': 'https://www.money.it/manovra-2027-ires-al-305-per-le-banche-e-al-27-per-le-assicurazioni-scontro-con-abi-e-ania',
 'edicola': 'https://ledicola.it/italia/manovra-tagliola-su-oltre-1-700-emendamenti-stop-allaumento-ires/',
 'codacons': 'https://www.lanazione.it/ultimaora/conto-alla-rovescia-per-black-23a30b9e',
}

cards = [
 card(1, 'Wall Street', 'Il Nasdaq perde il 7,3% a novembre.', 'Anthropic sotto il prezzo di debutto.',
      'La frenata dei titoli dell’intelligenza artificiale è continuata anche questa settimana. Mercoledì 25 il Nasdaq è arrivato a toccare 22.632 punti prima di recuperare e chiudere a 23.586 (−0,62%). Da inizio mese perde il 7,28%: se novembre finisse così, sarebbe il peggiore dal 2008. Nvidia ha ceduto un altro 3,9%, mentre Anthropic ha chiuso a 82,79 dollari, appena sotto gli 83 del collocamento di una settimana fa. Giovedì Wall Street era chiusa per il Thanksgiving, venerdì ha fatto mezza seduta.',
      stats([('Nasdaq', '23.586', INK, 'chiusura 25/11'), ('Da inizio mese', '−7,28%', RED, 'al 25/11'), ('Anthropic', '82,79 $', INK, 'IPO a 83 $')]),
      'Quando un settore è salito molto, anche le discese possono essere ampie. Chi ha un ETF globale ha una parte dei suoi soldi in questi titoli tecnologici, ma insieme a tanti altri settori: è il senso della diversificazione.',
      f"{link(S['w247'], '24/7 Wall St.')} (27/11), {link(S['so25'], 'SoldiOnline')} (chiusure 25/11)"),
 card(2, 'Piazza Affari', 'Settimana sull’altalena.', 'Giovedì Milano la migliore d’Europa.',
      'Mercoledì 25 il FTSE MIB è sceso dell’1,81% a 47.249 punti, poi giovedì 26 è rimbalzato del 2,36% a 48.362, il rialzo più forte tra le Borse europee, con Stellantis e Prysmian in evidenza. Lo spread tra BTP e Bund è sceso a 107 punti. Venerdì mattina i mercati europei aprivano ancora in leggero rialzo.',
      stats([('FTSE MIB', '48.362', INK, 'chiusura 26/11'), ('Mercoledì', '−1,81%', RED, '25/11'), ('Giovedì', '+2,36%', GRN, '26/11')]),
      'Due sedute di segno opposto e di ampiezza simile: è il tipo di volatilità che spaventa se guardi la Borsa ogni giorno e conta poco se investi con un orizzonte di anni.',
      f"{link(S['ansa25'], 'ANSA')} (25/11), {link(S['ansa26'], 'ANSA')} (26/11), {link(S['quif27'], 'QuiFinanza')} (27/11)"),
 card(3, 'Titoli di Stato', 'BTP: rendimenti in calo all’asta.', 'I più bassi da agosto.',
      'Venerdì 27 il Tesoro ha collocato 8 miliardi di titoli. Il BTP a 10 anni è stato venduto con un rendimento del 4,33%, 16 centesimi in meno dell’asta di ottobre; quello a 5 anni al 3,84% (−18 centesimi). Sono i livelli più bassi da agosto. La domanda ha superato l’offerta di circa una volta e mezza.',
      stats([('BTP 10 anni', '4,33%', INK, 'asta 27/11'), ('BTP 5 anni', '3,84%', INK, 'asta 27/11'), ('Rispetto a ottobre', '−0,16', GRN, 'punti, 10 anni')]),
      'Il rendimento di un BTP va confrontato con l’inflazione: con i prezzi che a ottobre salivano del 5,5%, un rendimento del 4,3% oggi non basta a mantenere il potere d’acquisto. Conta però quanto sarà l’inflazione nei prossimi anni, non solo quella di oggi.',
      f"{link(S['asta'], 'Investing.com')} (27/11), {link(S['istat'], 'Istat')} (inflazione ottobre)"),
 card(4, 'Manovra', 'Tasse sulle banche: una precisazione.', 'L’emendamento della Lega non passa.',
      'Settimana scorsa vi abbiamo raccontato la proposta della Lega di alzare l’Ires alle banche. Una precisazione: il testo della manovra scritto dal governo prevede già un aumento di 3 punti per il 2027 e il 2028, che porta l’aliquota delle banche dal 27,5% al 30,5% e quella delle assicurazioni dal 24% al 27%. La Lega voleva salire ancora, fino al 33,5% per le banche, ma la commissione Bilancio ha dichiarato il suo emendamento inammissibile per mancanza di copertura, insieme ad altri 1.700 su circa 6.500. La legge va approvata entro il 31 dicembre e può ancora cambiare.',
      stats([('Banche', '30,5%', INK, 'Ires 2027-28'), ('Assicurazioni', '27%', INK, 'Ires 2027-28'), ('Lega', '33,5%', '#8C918B', 'inammissibile')]),
      'Più tasse sugli utili di banche e assicurazioni di solito significano meno utili da distribuire agli azionisti. Per conti correnti e polizze non cambia nulla in modo diretto.',
      f"{link(S['money'], 'Money.it')}, {link(S['edicola'], 'L’Edicola')} (24/11)"),
 card(5, 'Consumi', 'Black Friday da 4,3 miliardi.', 'Attenzione ai negozi falsi.',
      'Secondo il Codacons quest’anno gli italiani spenderanno circa 4,3 miliardi di euro tra Black Friday e promozioni collegate, il 7% in più del 2025. Più dell’80% dei consumatori pensa di approfittarne, tre su quattro per i regali di Natale, e oltre il 60% degli acquisti avverrà online. I più cercati: abbigliamento e scarpe, elettronica e piccoli elettrodomestici. L’associazione avverte che l’intelligenza artificiale viene usata anche per creare negozi falsi, recensioni finte e messaggi truffa.',
      stats([('Spesa stimata', '4,3 mld €', INK, 'Codacons'), ('Rispetto al 2025', '+7%', INK, 'stima'), ('Online', '> 60%', INK, 'degli acquisti')]),
      'Uno sconto conviene solo se compravi quella cosa comunque. Prima di pagare controlla il prezzo delle settimane precedenti, compra da siti che conosci e diffida di messaggi con link e offerte a tempo.',
      f"{link(S['codacons'], 'Codacons via La Nazione')} (14/11)"),
]

INDEX = ['Il Nasdaq verso il novembre peggiore dal 2008', 'Piazza Affari sull’altalena: −1,81% e +2,36%',
         'BTP: rendimenti all’asta ai minimi da agosto', 'Tasse sulle banche: una precisazione', 'Black Friday da 4,3 miliardi']

idx = ''.join(f'\n        <tr><td style="border-top:1px solid #E3E5E0;padding:12px 0;font-size:15px;line-height:21px;color:#0E0F0E;"><span style="color:#8C918B;padding-right:10px;">{i+1}</span>{t}</td></tr>' for i, t in enumerate(INDEX))

html = f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no, url=no">
<title>Le 5 della settimana · Dindy</title>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Archivo:wdth,wght@125,600&display=swap" rel="stylesheet">
<style>
  body{{margin:0;padding:0;background:#F1F2EF;}}
  @media (max-width:620px){{
    .wrap{{width:100% !important;}}
    .px{{padding-left:12px !important;padding-right:12px !important;}}
    .cp{{padding:24px 20px 20px 20px !important;}}
    .h1{{font-size:34px !important;line-height:36px !important;}}
    .stn{{font-size:22px !important;line-height:28px !important;}}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#F1F2EF;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{PREVIEW}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F1F2EF;">
<tr><td align="center" style="padding:0;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;font-family:Geist,'Helvetica Neue',Helvetica,Arial,sans-serif;color:#0E0F0E;">

  <tr><td style="padding:0;"><a href="https://dindy.it"><img src="https://dindy.it/email/header.png" width="600" alt="Dindy" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></a></td></tr>

  <tr><td class="px" style="padding:40px 32px 6px 32px;">
    <div style="{LAB}color:#44614F;">Le 5 della settimana · N. 5 · 28 novembre</div>
    <div class="h1" style="padding-top:16px;font-size:44px;line-height:46px;font-weight:600;letter-spacing:-2px;color:#0E0F0E;">Il Nasdaq verso il novembre peggiore dal 2008. <span style="color:#8C918B;">I BTP rendono meno.</span></div>
    <div style="padding-top:18px;font-size:17px;line-height:27px;color:#5C615B;">Buongiorno! Settimana corta a Wall Street per il Thanksgiving, ma non tranquilla: i titoli tecnologici continuano a scendere e Anthropic è già sotto il prezzo di debutto. In Italia i BTP pagano un po’ meno e la manovra va avanti. E ieri era Black Friday. Borse aggiornate alla chiusura di mercoledì 25 (Wall Street) e giovedì 26 novembre (Milano).</div>
  </td></tr>

  <tr><td class="px" style="padding:24px 32px 28px 32px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
      <tr><td style="padding-bottom:4px;{LAB}color:#8C918B;">In questo numero</td></tr>{idx}
    </table>
  </td></tr>

  <tr><td class="px" style="padding:0 24px 16px 24px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#2C4337;background-image:linear-gradient(150deg,#2E4A3C 0%,#1A2A21 60%,#111A15 100%);border-radius:28px;">
      <tr><td class="cp" style="padding:28px 28px 30px 28px;color:#F4F5F3;">
        <div style="{LAB}color:#8FD3AA;">Il numero della settimana</div>
        <div style="padding-top:10px;font-size:60px;line-height:64px;font-weight:600;letter-spacing:-3px;color:#8FD3AA;">−7,3%</div>
        <div style="padding-top:8px;font-size:16px;line-height:24px;color:#C9D6CD;">Quanto ha perso il Nasdaq da inizio novembre (al 25/11). Se il mese chiudesse così, sarebbe il novembre peggiore dal 2008.</div>
      </td></tr>
    </table>
  </td></tr>
{''.join(cards)}

  <tr><td class="px" style="padding:8px 24px 16px 24px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#2C4337;background-image:linear-gradient(150deg,#2E4A3C 0%,#1A2A21 60%,#111A15 100%);border-radius:28px;">
      <tr><td class="cp" style="padding:28px;color:#F4F5F3;">
        <div style="{LAB}color:#8FD3AA;">Dindo</div>
        <div style="padding-top:12px;font-size:26px;line-height:30px;font-weight:600;letter-spacing:-0.8px;">Quanto ti è costato l’ultimo Black Friday? <span style="color:#8FA89A;">Dindo lo sa.</span></div>
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:20px;"><tr><td align="right">
          <div style="display:inline-block;background:#8FD3AA;color:#0E0F0E;border-radius:20px 20px 6px 20px;padding:12px 16px;font-size:15px;line-height:21px;">Quanto ho speso nella settimana del Black Friday 2025?</div>
        </td></tr></table>
        <div style="margin-top:12px;background:#24382D;border-radius:20px;padding:14px 16px;font-size:15px;line-height:22px;color:#E3EDE6;">Dai tuoi movimenti: <b style="color:#8FD3AA;font-weight:600;">312 €</b> in 4 acquisti online, il doppio di una settimana normale.</div>
        <div style="padding-top:8px;font-size:12px;color:#A9B8AE;">Esempio con dati di fantasia.</div>
        <div style="padding-top:16px;font-size:15px;line-height:23px;color:#C9D6CD;">Con Dindy Tracker importi il CSV della tua banca e vedi dove vanno i tuoi soldi, mese per mese. È in beta su invito, gratis.</div>
        <table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:20px;"><tr><td style="background:#8FD3AA;border-radius:999px;padding:14px 24px;">
          <a href="https://dindy.it" style="color:#0E0F0E;text-decoration:none;font-size:15px;font-weight:600;">Entra in lista d’attesa &rarr;</a>
        </td></tr></table>
      </td></tr>
    </table>
  </td></tr>

  <tr><td class="px" style="padding:20px 32px 36px 32px;font-size:16px;line-height:25px;color:#5C615B;">
    È tutto per questa settimana. Se ti è stata utile, girala a qualcuno che vuole capirci di più. Ci sentiamo sabato prossimo.<br><br>
    <span style="color:#0E0F0E;font-weight:600;">Il team di Dindy</span>
  </td></tr>

  <tr><td style="background:#070807;padding:36px 32px 34px 32px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
      <td style="font-family:'Archivo Expanded',Archivo,'Helvetica Neue',Arial,sans-serif;font-size:22px;font-weight:600;letter-spacing:1px;color:#F4F5F3;">DINDY</td>
      <td align="right"><table role="presentation" cellpadding="0" cellspacing="0"><tr>
        <td style="padding-left:8px;"><a href="https://www.instagram.com/dindy.it"><img src="{ICON}ig.png" width="40" height="40" alt="Instagram" style="display:block;border:0;"></a></td>
        <td style="padding-left:8px;"><a href="https://www.tiktok.com/@dindy.it"><img src="{ICON}tiktok.png" width="40" height="40" alt="TikTok" style="display:block;border:0;"></a></td>
        <td style="padding-left:8px;"><a href="https://youtube.com/@dindy-it"><img src="{ICON}yt.png" width="40" height="40" alt="YouTube" style="display:block;border:0;"></a></td>
      </tr></table></td>
    </tr></table>
    <div style="padding-top:22px;font-size:12px;line-height:19px;color:#8C918B;">
      Contenuto informativo, non è consulenza finanziaria. Dindy non è una banca.<br>
      Ricevi questa email perché ti sei iscritto alla newsletter di Dindy. <a href="{{{{ unsubscribe }}}}" style="color:#A5AAA4;text-decoration:underline;">Disiscriviti</a>
    </div>
  </td></tr>

</table>
</td></tr>
</table>
</body>
</html>'''

open(os.path.join(HERE, 'email.html'), 'w').write(html)
open(os.path.join(HERE, 'meta.txt'), 'w').write(f'SUBJECT: {SUBJECT}\nPREVIEW: {PREVIEW}\n')
print(len(html), 'bytes')
