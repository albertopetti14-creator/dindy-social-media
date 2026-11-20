# Newsletter Dindy N.3 · 14 novembre 2026 — stesso modello HTML del N.2
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = 'https://raw.githubusercontent.com/albertopetti14-creator/dindy-social-media/main/newsletter/icone/'
LAB = "font-family:'Archivo Expanded',Archivo,'Helvetica Neue',Arial,sans-serif;font-size:11px;letter-spacing:2px;text-transform:uppercase;font-weight:600;"
RED, INK, GRN = '#E8694A', '#0E0F0E', '#3B8C5E'


PREVIEW = 'Anthropic debutta con l’IPO più grande di sempre, poi l’AI scivola. Milano −6% in una settimana: la settimana dei tuoi soldi in 3 minuti.'
SUBJECT = 'L’IPO record di Anthropic, poi la frenata dell’AI.'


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
 'tg24': 'https://tg24.sky.it/economia/2026/11/19/anthropic-ipo-borsa-wall-street-spacex',
 'ilpost': 'https://www.ilpost.it/2026/11/20/anthropic-azioni-perdita-valore-azioni/',
 'quif': 'https://quifinanza.it/dirette/borsa-ultime-notizie-20-novembre-2026/1025054/',
 'tlb': 'https://www.teleborsa.it/News/2026/11/20/wall-street-prosegue-correzione-giu-anthropic-dopo-debutto-boom-115.html',
 'gaz': 'https://www.lagazettefrance.fr/article/wall-street-termine-sans-direction-claire-avant-le-test-anthropic',
 'adn': 'https://www.adn.com/business-economy/2026/11/18/wall-street-wobbles-as-nvidia-other-ai-stocks-swing-sharply/',
 'ladige': 'https://www.ladige.it/attualita/borsa-milano-chiude-in-forte-ribasso-pesano-stm-e-technoprobe-e1xtmotv',
 'ansa': 'https://www.ansa.it/sito/notizie/topnews/2026/11/20/borsa-milano-chiude-in-forte-ribasso-248_c61e7b83-b8be-4841-bb9f-fba90c59b432.html',
 'istat': 'https://www.istat.it/wp-content/uploads/2026/11/CS_Prezzi-al-consumo_Def_Ottobre2026.pdf',
 'tlbi': 'https://www.teleborsa.it/News/2026/11/17/istat-inflazione-di-ottobre-si-conferma-in-accelerazione-al-5-5percent-annuo-49.html',
 'ires': 'https://www.soldionline.it/notizie/economia-politica/ires-alle-banche-la-lega-spinge-per-3-punti-cosa-prevede-lemendamento',
 'gusm': 'https://www.ilnordest.it/italia-ed-esteri/gusmeroli-emendamento-lega-per-aumentare-di-3-punti-lires-alle-banche-yc6ym341',
}

cards = [
 card(1, 'Wall Street', 'Anthropic debutta in Borsa:', 'l’IPO più grande di sempre.',
      'Giovedì 19 novembre Anthropic, l’azienda di intelligenza artificiale che sviluppa Claude, si è quotata al Nasdaq. Ha venduto le azioni a 83 dollari l’una, sopra le attese, raccogliendo circa 81,3 miliardi di dollari: più dei 75 miliardi iniziali di SpaceX a giugno. Il primo giorno il titolo è salito fino a circa 115 dollari e ha chiuso poco sopra i 97 (+17%). Venerdì però ha perso più del 10%, tornando vicino al prezzo di partenza.',
      stats([('Prezzo IPO', '83 $', INK, 'per azione'), ('1° giorno', '+17%', GRN, 'chiusura 19/11'), ('2° giorno', '−10%', RED, 'venerdì 20/11')]),
      'Un’IPO molto attesa attira tanti acquisti nei primi giorni, e spesso anche vendite veloci di chi vuole incassare subito. Il prezzo dei primi giorni dice poco sul valore di un’azienda nel tempo. Chi ha un ETF sul Nasdaq o globale non la possiede ancora: gli indici di solito includono le nuove quotate solo dopo un po’.',
      f"{link(S['tg24'], 'Sky TG24')} (19/11), {link(S['ilpost'], 'Il Post')} (20/11), {link(S['quif'], 'QuiFinanza')} (20/11)"),
 card(2, 'Mercati', 'Si sgonfia l’entusiasmo per l’AI.', 'Giovedì −2% per gli indici Usa.',
      'Mercoledì i conti di Nvidia sono andati meglio delle attese, ma il titolo non ha festeggiato. Giovedì, mentre Anthropic debuttava, gli investitori hanno venduto i titoli legati all’intelligenza artificiale: Dow Jones −2,19%, S&amp;P 500 −2,02%, Nasdaq −2,25%. Venerdì pomeriggio il Nasdaq 100 perdeva ancora l’1,6% e Nvidia quasi il 4%. Pesano i dubbi sui debiti fatti dal settore per finanziare la corsa all’AI e un rialzo dei tassi della Fed a dicembre che i mercati danno ormai per probabile.',
      stats([('S&amp;P 500', '−2,02%', RED, 'giovedì 19/11'), ('Nasdaq', '−2,25%', RED, 'giovedì 19/11'), ('Dow Jones', '−2,19%', RED, 'giovedì 19/11')]),
      'Dopo mesi di forti rialzi, le correzioni fanno parte del gioco. Se investi con un piano di accumulo, un ribasso vuol dire comprare le stesse quote a prezzi più bassi; se invece ti servono i soldi a breve, quella parte non dovrebbe stare in Borsa.',
      f"{link(S['quif'], 'QuiFinanza')} (chiusure 19/11), {link(S['adn'], 'AP/ADN')} (18/11), {link(S['tlb'], 'Teleborsa')} (20/11, ore 16)"),
 card(3, 'Piazza Affari', 'Milano −2,48% venerdì.', 'In una settimana −6,1%.',
      'Venerdì 20 il FTSE MIB ha chiuso a 48.703 punti (−2,48%), sotto quota 49 mila. Hanno pesato i titoli tecnologici e industriali, trascinati dai timori di una bolla dell’AI: STMicroelectronics −10,78%, Technoprobe −9,31%, Prysmian −6,29%. Giù anche le banche, sulla proposta di alzare le loro tasse (ne parliamo al punto 5). In controtendenza Saipem, Italgas e Snam. Rispetto alla chiusura di venerdì scorso (51.858) l’indice ha perso circa il 6%.',
      stats([('FTSE MIB', '48.703', INK, 'chiusura 20/11'), ('Venerdì', '−2,48%', RED, 'sulla seduta'), ('Settimana', '−6,1%', RED, 'dal 13 al 20/11')]),
      'Le aziende italiane più legate ai chip, come STMicroelectronics, si muovono insieme al settore tecnologico mondiale. È uno dei motivi per cui un portafoglio concentrato su pochi titoli o un solo settore oscilla molto di più di uno diversificato.',
      f"{link(S['ladige'], 'ANSA/l’Adige')} (20/11), {link(S['ansa'], 'ANSA')} (20/11)"),
 card(4, 'Inflazione', 'Confermato il balzo: 5,5% a ottobre.', 'È il dato più alto dall’estate 2023.',
      'Martedì l’Istat ha pubblicato i dati definitivi: a ottobre i prezzi sono saliti del 5,5% rispetto a un anno fa, un decimo in più della stima di fine mese (5,4%). A settembre eravamo al 4,2%. A spingere è soprattutto l’energia, con i beni energetici a +31,9%. Il “carrello della spesa”, cioè cibo e prodotti per la casa, sale del 2,3%; l’inflazione di fondo, senza energia e alimentari freschi, è al 2,0%.',
      stats([('Inflazione', '5,5%', RED, 'ottobre, annua'), ('Energia', '+31,9%', RED, 'beni energetici'), ('Carrello', '+2,3%', INK, 'spesa quotidiana')]),
      'Con l’inflazione al 5,5%, 1.000 euro fermi sul conto a ottobre comprano come circa 948 euro di un anno fa (esempio di calcolo). Per questo conta sapere quanto rendono davvero i propri risparmi, al netto dei prezzi che salgono.',
      f"{link(S['istat'], 'Istat, comunicato definitivo')} (17/11), {link(S['tlbi'], 'Teleborsa')} (17/11)"),
 card(5, 'Manovra', 'La Lega propone più tasse alle banche.', 'Per ora è solo un emendamento.',
      'Durante l’esame della legge di bilancio alla Camera, la Lega ha presentato un emendamento per alzare di 3 punti l’Ires, l’imposta sugli utili delle società, per le banche. Lo ha illustrato Alberto Gusmeroli, responsabile economia del partito. Non è ancora una decisione: gli emendamenti vanno discussi e votati e possono cambiare o essere respinti. Intanto venerdì i titoli bancari hanno chiuso in calo a Piazza Affari.',
      stats([('Ires banche', '+3', INK, 'punti proposti'), ('Stato', 'proposta', '#8C918B', 'non approvata'), ('Banche', 'fino a −3%', RED, 'venerdì 20/11')]),
      'Se una tassa sugli utili delle banche aumenta, di solito scende quello che resta da distribuire agli azionisti come dividendi. Per i clienti non cambia nulla in modo diretto. Seguiremo come finisce il voto.',
      f"{link(S['ires'], 'SoldiOnline/ANSA')} (18/11), {link(S['gusm'], 'ANSA/il Nordest')}, {link(S['ladige'], 'ANSA/l’Adige')} (20/11)"),
]

INDEX = ['Anthropic debutta con l’IPO più grande di sempre', 'Giovedì nero per l’AI a Wall Street',
         'Piazza Affari −6,1% in una settimana', 'Inflazione confermata al 5,5% a ottobre', 'La Lega propone +3 punti di Ires alle banche']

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
    <div style="{LAB}color:#44614F;">Le 5 della settimana · N. 4 · 21 novembre</div>
    <div class="h1" style="padding-top:16px;font-size:44px;line-height:46px;font-weight:600;letter-spacing:-2px;color:#0E0F0E;">L’IPO record di Anthropic, <span style="color:#8C918B;">poi la frenata dell’AI.</span></div>
    <div style="padding-top:18px;font-size:17px;line-height:27px;color:#5C615B;">Buongiorno! Settimana intensa sui mercati: Anthropic ha fatto l’IPO più grande della storia, ma subito dopo i titoli dell’intelligenza artificiale sono scesi in tutto il mondo, e Milano ha perso il 6%. In più: l’inflazione confermata al 5,5% e una proposta di tassa sulle banche. Piazza Affari aggiornata alla chiusura di venerdì 20 novembre, Wall Street a giovedì 19 (con l’andamento di venerdì pomeriggio).</div>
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
        <div style="padding-top:10px;font-size:60px;line-height:64px;font-weight:600;letter-spacing:-3px;color:#8FD3AA;">81,3 mld $</div>
        <div style="padding-top:8px;font-size:16px;line-height:24px;color:#C9D6CD;">Quanto ha raccolto Anthropic con la sua IPO al Nasdaq: la quotazione più grande di sempre, sopra i 75 miliardi iniziali di SpaceX a giugno.</div>
      </td></tr>
    </table>
  </td></tr>
{''.join(cards)}

  <tr><td class="px" style="padding:8px 24px 16px 24px;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#2C4337;background-image:linear-gradient(150deg,#2E4A3C 0%,#1A2A21 60%,#111A15 100%);border-radius:28px;">
      <tr><td class="cp" style="padding:28px;color:#F4F5F3;">
        <div style="{LAB}color:#8FD3AA;">Dindo</div>
        <div style="padding-top:12px;font-size:26px;line-height:30px;font-weight:600;letter-spacing:-0.8px;">Quanto ti costa davvero l’inflazione? <span style="color:#8FA89A;">Dindo lo sa.</span></div>
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:20px;"><tr><td align="right">
          <div style="display:inline-block;background:#8FD3AA;color:#0E0F0E;border-radius:20px 20px 6px 20px;padding:12px 16px;font-size:15px;line-height:21px;">Quanto spendo in più per la spesa rispetto a un anno fa?</div>
        </td></tr></table>
        <div style="margin-top:12px;background:#24382D;border-radius:20px;padding:14px 16px;font-size:15px;line-height:22px;color:#E3EDE6;">Dai tuoi movimenti: <b style="color:#8FD3AA;font-weight:600;">+27 € al mese</b> al supermercato rispetto a ottobre 2025, a parità di frequenza.</div>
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
