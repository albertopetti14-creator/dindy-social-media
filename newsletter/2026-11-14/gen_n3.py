# Newsletter Dindy N.3 · 14 novembre 2026 — stesso modello HTML del N.2
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = 'https://raw.githubusercontent.com/albertopetti14-creator/dindy-social-media/main/newsletter/icone/'
LAB = "font-family:'Archivo Expanded',Archivo,'Helvetica Neue',Arial,sans-serif;font-size:11px;letter-spacing:2px;text-transform:uppercase;font-weight:600;"
RED, INK, GRN = '#E8694A', '#0E0F0E', '#3B8C5E'

PREVIEW = 'Nvidia perde il suo fondatore, arriva il tetto al gas, S&P conferma l’Italia: la settimana dei tuoi soldi in 3 minuti.'
SUBJECT = 'Huang lascia Nvidia. Bollette: arriva il tetto al gas.'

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
 'sec_bce': 'https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm',
 'ilpost': 'https://www.ilpost.it/2026/11/12/nvidia-valore-borsa-diminuzione/',
 'zacks': 'https://finance.yahoo.com/markets/stocks/articles/stock-market-news-nov-13-081500049.html',
 'money': 'https://www.money.it/piazza-affari-chiude-in-lieve-rialzo-ftse-13-11-2026',
 'quif': 'https://quifinanza.it/dirette/borsa-ultime-notizie-13-novembre-2026/1024082/',
 'tlb10': 'https://www.borsaitaliana.it/borsa/notizie/teleborsa/commenti/piazza-affari-chiude-in-rialzo-trainata-da-difesa-e-banche-217_2026-11-10_TLB.html?lang=it',
 'lane': 'https://www.borsaitaliana.it/borsa/notizie/teleborsa/economia/tassi-bce-verso-rialzo-a-dicembre-cosa-ha-detto-lane-139_2026-11-10_TLB.html?lang=it',
 'espresso': 'https://lespresso.it/c/politica/2026/11/10/decreto-bollette-approvazione-cosa-prevede-cosa-cambia/65805',
 'pichetto': 'https://www.soldionline.it/notizie/economia-politica/dl-bollette-cosa-cambia-pichetto-indica-15-euromwh-in-meno-da-gennaio',
 'oil10': 'https://www.soldionline.it/notizie/forex-commodities/petrolio-giu-senza-sosta-brent-3-sotto-90-dollari-cosa-pesa-sui-prezzi',
 'oil12': 'https://www.euribor.com.es/2026/11/13/precio-petroleo-hoy-13-noviembre-2026/',
}

cards = [
 card(1, 'Wall Street', 'Jensen Huang lascia Nvidia.', 'Il titolo perde il 4,34%.',
      'Giovedì 12 novembre Nvidia ha annunciato che il suo fondatore, alla guida dal 1993, si è dimesso con effetto immediato da amministratore delegato e dal consiglio. Al suo posto, ad interim, la direttrice finanziaria Colette Kress. Le dimissioni arrivano dopo giorni di notizie sulla sua vita privata, compresa una relazione con una donna che l’intelligence americana considera una spia cinese; la società non ha indicato i motivi. In mattinata il titolo è arrivato a perdere oltre il 10%, poi ha chiuso a −4,34%. Nvidia vale ora poco meno di 4.000 miliardi di dollari.',
      stats([('Nvidia', '−4,34%', RED, 'chiusura 12/11'), ('S&amp;P 500', '−0,35%', RED, 'chiusura 12/11'), ('Nasdaq', '−0,39%', RED, 'chiusura 12/11')]),
      'Nvidia è una delle aziende più grandi del mondo, quindi pesa molto negli indici: chi ha un ETF sull’S&amp;P 500 o globale ne possiede un pezzetto. Una notizia su una singola azienda muove di più chi ha comprato solo quel titolo: è il motivo per cui si parla tanto di diversificazione.',
      f"{link(S['sec_bce'], 'Nvidia, comunicato SEC')} (12/11), {link(S['ilpost'], 'Il Post')}, {link(S['zacks'], 'Zacks/Yahoo Finance')} (chiusure 12/11)"),
 card(2, 'Piazza Affari', 'Milano recupera: +3,61% in una settimana.', 'Spread a 106.',
      'Dopo il calo di inizio novembre, la Borsa di Milano ha ripreso quota, spinta soprattutto da banche e titoli della difesa. Venerdì 13 il FTSE MIB ha chiuso poco mosso a 51.858 punti (+0,10%), con Brunello Cucinelli (+2,82%) e Amplifon (+2,47%) in testa e Fincantieri (−4,11%) in coda. Lo spread tra BTP e Bund tedeschi è salito a 106 punti, con il BTP decennale che in apertura ha toccato il 4,43%.',
      stats([('FTSE MIB', '51.858', INK, 'chiusura venerdì 13/11'), ('Settimana', '+3,61%', GRN, 'dal 6 al 13/11'), ('Spread BTP-Bund', '106', INK, 'punti, 13/11')]),
      'Una settimana fa si scendeva, questa si risale: sono oscillazioni normali per una Borsa. Il rendimento del BTP decennale sopra il 4% è un segnale utile per chi compra titoli di Stato: rendono di più di un anno fa, anche perché l’inflazione è più alta.',
      f"{link(S['money'], 'Money.it')} (13/11), {link(S['quif'], 'QuiFinanza')} (13/11), {link(S['tlb10'], 'Teleborsa')} (10/11)"),
 card(3, 'Tassi', 'Anche Lane apre al rialzo.', 'Dicembre si avvicina.',
      'Dopo Lagarde e Nagel, martedì è stato il capo economista della BCE, Philip Lane, a dire che un rialzo dei tassi a dicembre «sarebbe senz’altro prudente» se i dati restassero quelli di oggi. Secondo Lane l’inflazione dell’euro area chiuderà l’anno poco sopra il 4% e i prezzi del cibo potrebbero accelerare nei primi mesi del 2027. Lo stesso clima c’è negli Stati Uniti: secondo il CME FedWatch i mercati danno all’89% la probabilità di un rialzo della Fed a dicembre.',
      '',
      'Un rialzo dei tassi rende più caro il denaro preso in prestito e più remunerato quello messo da parte. Chi ha un mutuo variabile lo vede nella rata, chi ha un conto deposito o titoli a breve nel rendimento. Ogni contratto è diverso: vale la pena guardare le proprie condizioni.',
      f"{link(S['lane'], 'Teleborsa')} (10/11), {link(S['zacks'], 'Zacks/Yahoo Finance')} (12/11)"),
 card(4, 'Bollette', 'Approvato il decreto bollette.', 'Arriva il tetto al prezzo del gas.',
      'Al terzo tentativo, lunedì 9 novembre il Consiglio dei ministri ha approvato il decreto. La misura principale è un tetto al prezzo del gas usato nelle centrali elettriche: 58,9 euro al megawattora, contro una quotazione di 82,2. In tutto vengono mobilitati più di 3 miliardi. Il ministro Pichetto Fratin parla di un calo medio di circa 15 euro al megawattora da gennaio, cioè un prezzo finale dell’energia più basso del 4-5%. Per le famiglie il risparmio stimato è piccolo: circa 17 euro l’anno secondo il think tank Ecco; i benefici maggiori vanno alle imprese che consumano molta energia. Intanto il petrolio resta altalenante: sceso sotto i 90 dollari martedì, giovedì il Brent ha chiuso a 95,82.',
      stats([('Tetto gas', '58,9', INK, '€/MWh'), ('Prezzo attuale', '82,2', RED, '€/MWh'), ('Famiglia tipo', '~17 €', GRN, 'l’anno, stima Ecco')]),
      'Non serve fare domanda: gli effetti arriveranno in bolletta, ma il governo stesso dice che richiederanno tempo. Se hai un ISEE basso, i bonus sociali per luce e gas restano lo strumento che pesa di più.',
      f"{link(S['espresso'], 'L’Espresso')} (10/11), {link(S['pichetto'], 'SoldiOnline/ANSA')} (9/11), {link(S['oil12'], 'El blog del Euríbor')} (Brent 12/11)"),
 card(5, 'Rating', 'S&amp;P conferma l’Italia a BBB+.', 'La promozione può aspettare.',
      'Venerdì sera l’agenzia S&amp;P Global ha lasciato invariato il suo giudizio sul debito italiano: BBB+, con prospettive (outlook) positive. Alla vigilia si parlava di un possibile salto ad A−, il primo gradino della “serie A”. S&amp;P apprezza i conti con l’estero in attivo e un debito pubblico che dovrebbe scendere lentamente fino al 2028. Tra i rischi indica un deficit più alto nel 2027, anno di elezioni, per aiuti sull’energia e difesa, e una crescita debole quando finiranno i fondi europei del PNRR. Il ministro Giorgetti: «In tempi così difficili una conferma rappresenta un successo».',
      stats([('S&amp;P', 'BBB+', INK, 'confermato 13/11'), ('Outlook', 'positivo', GRN, 'invariato'), ('Gradino sopra', 'A−', '#8C918B', 'non ancora')]),
      'Il rating è un voto sulla capacità di un Paese di ripagare i suoi debiti. Un voto migliore di solito fa scendere un po’ i rendimenti dei BTP, uno peggiore li fa salire. Questa volta non cambia nulla: per chi ha BTP non ci sono effetti diretti, e lunedì lo spread dirà come l’hanno presa i mercati.',
      f"{link('https://www.italpress.com/sp-conferma-per-litalia-il-rating-bbb-a-2-outlook-positivo/', 'Italpress')} (13/11), {link('https://www.ilgiornale.it/news/politica-economica/sp-conferma-i-rating-sullitalia-giorgetti-in-tempi-difficili-e-un-successo/', 'il Giornale')} (13/11), {link('https://www.milanofinanza.it/news/btp-verdetto-di-s-p-sull-italia-il-13-novembre-promozione-in-serie-a-o-doccia-fredda-cosa-cambia-per-202611121754034599', 'Milano Finanza')} (12/11)"),
]

INDEX = ['Jensen Huang lascia Nvidia, il titolo −4,34%', 'Piazza Affari +3,61% in settimana, spread a 106',
         'BCE: anche Lane apre al rialzo di dicembre', 'Approvato il decreto bollette con il tetto al gas',
         'S&amp;P conferma il rating dell’Italia: BBB+']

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
    <div style="{LAB}color:#44614F;">Le 5 della settimana · N. 3 · 14 novembre</div>
    <div class="h1" style="padding-top:16px;font-size:44px;line-height:46px;font-weight:600;letter-spacing:-2px;color:#0E0F0E;">Huang lascia Nvidia. <span style="color:#8C918B;">Bollette: arriva il tetto al gas.</span></div>
    <div style="padding-top:18px;font-size:17px;line-height:27px;color:#5C615B;">Buongiorno! Settimana movimentata: il fondatore di Nvidia se n’è andato all’improvviso, la BCE si avvicina al rialzo di dicembre e il decreto bollette, dopo due rinvii, è stato approvato. E venerdì sera S&amp;P ha confermato il voto sull’Italia. Ecco cosa conta per i tuoi soldi. Wall Street aggiornata alla chiusura di giovedì 12 novembre, Piazza Affari a venerdì 13.</div>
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
        <div style="padding-top:10px;font-size:72px;line-height:74px;font-weight:600;letter-spacing:-3px;color:#8FD3AA;">58,9 €</div>
        <div style="padding-top:8px;font-size:16px;line-height:24px;color:#C9D6CD;">Il tetto al prezzo del gas per le centrali elettriche (per megawattora) previsto dal nuovo decreto bollette. Oggi il gas quota circa 82 €.</div>
      </td></tr>
    </table>
  </td></tr>
{''.join(cards)}

  <tr><td class="px" style="padding:8px 24px 16px 24px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#2C4337;background-image:linear-gradient(150deg,#2E4A3C 0%,#1A2A21 60%,#111A15 100%);border-radius:28px;">
      <tr><td class="cp" style="padding:28px;color:#F4F5F3;">
        <div style="{LAB}color:#8FD3AA;">Dindo</div>
        <div style="padding-top:12px;font-size:26px;line-height:30px;font-weight:600;letter-spacing:-0.8px;">Quanto ti costano davvero le bollette? <span style="color:#8FA89A;">Dindo lo sa.</span></div>
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:20px;"><tr><td align="right">
          <div style="display:inline-block;background:#8FD3AA;color:#0E0F0E;border-radius:20px 20px 6px 20px;padding:12px 16px;font-size:15px;line-height:21px;">Quanto ho speso di luce e gas quest’anno?</div>
        </td></tr></table>
        <div style="margin-top:12px;background:#24382D;border-radius:20px;padding:14px 16px;font-size:15px;line-height:22px;color:#E3EDE6;">Dai tuoi movimenti: <b style="color:#8FD3AA;font-weight:600;">1.148 €</b> da gennaio a ottobre. Il mese più caro è stato febbraio, con 162 €.</div>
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
