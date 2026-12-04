"""Gera tower-pt.html e tower-en.html (vídeo do Tower) a partir de um modelo único.
Reaproveita o CSS do vídeo da Secretária de IA (../index.html)."""
import re, pathlib
here = pathlib.Path(__file__).resolve().parent
base = (here.parent / 'index.html').read_text(encoding='utf-8')
style = re.search(r'<style>(.*?)</style>', base, re.S).group(1)

extra = r"""
  .floor{position:absolute;left:220px;width:640px;height:132px;border-radius:22px;background:#26262a;border:2px solid #3a3a3e;display:flex;align-items:center;padding:0 40px;gap:26px;color:#fff}
  .floor .n{font-size:30px;font-weight:600;opacity:.5}
  .floor .l{font-size:46px;font-weight:600}
  .floor .win{margin-left:auto;display:grid;grid-template-columns:repeat(3,18px);gap:10px}
  .floor .win i{width:18px;height:18px;border-radius:4px;background:#3a3a3e}
  @keyframes hlOn{from{border-color:#3a3a3e;background:#26262a;box-shadow:none}to{border-color:var(--accent);background:#173524;box-shadow:0 0 60px rgba(37,211,102,.35)}}
  @keyframes hlOff{from{border-color:var(--accent);background:#173524;box-shadow:0 0 60px rgba(37,211,102,.35)}to{border-color:#3a3a3e;background:#26262a;box-shadow:none}}
  @keyframes rise{from{opacity:0;transform:translateY(120px)}to{opacity:1;transform:none}}
  .msg{position:absolute;left:90px;right:90px;background:#fff;color:var(--ink);border-radius:36px;padding:26px 36px;box-shadow:0 24px 70px rgba(0,0,0,.4)}
  .msg .who{font-size:24px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:8px}
  .msg .who.t{color:#1f9d55}
  .msg .tx{font-size:36px;line-height:1.32;font-weight:500}
  .src{display:inline-block;margin-top:14px;background:#eef8f1;color:#1f7a45;border-radius:999px;padding:8px 20px;font-size:26px;font-weight:600}
  .q{position:absolute;background:#fff;border-radius:40px;padding:30px 42px;font-size:52px;font-weight:600;box-shadow:0 20px 60px rgba(0,0,0,.08)}
  .q small{display:block;font-size:28px;font-weight:500;color:var(--muted);margin-top:8px}
  .scat{position:absolute;background:#fff;border:2px solid var(--line);border-radius:28px;padding:26px 40px;font-size:50px;font-weight:700;box-shadow:0 16px 40px rgba(0,0,0,.06)}
  @keyframes travel1{0%{opacity:0;transform:translate(0,0) scale(.6)}15%{opacity:1;transform:translate(0,0) scale(1)}100%{opacity:1;transform:translate(0,940px) scale(1)}}
  @keyframes travel2{0%{opacity:0;transform:translate(0,0) scale(.8)}15%{opacity:1;transform:translate(0,0) scale(1)}85%{opacity:1;transform:translate(0,760px) scale(.55)}100%{opacity:0;transform:translate(0,800px) scale(.3)}}
"""

T = {
 'pt': dict(lang='pt-BR', q='Como faz o reembolso?', who1='09:14 · Ana', who2='11:02 · Pedro', who3='15:47 · Júlia',
   h1a='A mesma pergunta,', h1b='várias vezes por dia.',
   s1='WhatsApp', s2='Drive', s3='Papel', h2a='O jeito certo está', h2b='na cabeça de', h2c='duas ou três pessoas',
   b1='Tudo o que', b2='a sua empresa sabe', b3='Em um lugar só',
   f1='Atendimento', f2='Procedimentos', f3='Financeiro', f4='Equipe', roof='Clínica Sorriso Tower',
   c1k='Cada área', c1b='é um andar', c1s='Ela sabe o que tem em cada um',
   c2k='Você pergunta,', c2b='ela encontra', you='Você',
   ask='Paciente chegou 20 minutos atrasado. O que eu faço?',
   ans='Pelo protocolo de atraso: até 15 minutos, atende normalmente. Depois disso, oferece encaixe no mesmo dia ou remarca.',
   srcl='Fonte: Protocolo de atraso',
   c3k='Você pede,', c3b='ela guarda', save='Salva isso: a partir de dezembro, clareamento é em 2 sessões.',
   doc='Clareamento: 2 sessões', saved='Guardado em Procedimentos ✓', illus='Conversa ilustrativa',
   e1='Menos gente', e2='perguntando', e3='Mais gente', e4='resolvendo',
   sub1='A torre de conhecimento', sub2='da sua empresa', works='Funciona no Claude ou no ChatGPT', cta='Quero o meu Tower'),
 'en': dict(lang='en', q='How do refunds work?', who1='9:14 AM · Anna', who2='11:02 AM · Peter', who3='3:47 PM · Julia',
   h1a='The same question,', h1b='several times a day.',
   s1='WhatsApp', s2='Drive', s3='Paper', h2a='The right way', h2b='lives in a few', h2c='people’s heads',
   b1='Everything', b2='your company knows', b3='In one place',
   f1='Customer service', f2='Procedures', f3='Finance', f4='Team', roof='Clínica Sorriso Tower',
   c1k='Each area', c1b='is a floor', c1s='She knows what’s on every one',
   c2k='You ask,', c2b='she finds it', you='You',
   ask='A patient arrived 20 minutes late. What should I do?',
   ans='According to the late-arrival protocol: up to 15 minutes, proceed as usual. After that, offer an opening later the same day or reschedule.',
   srcl='Source: Late-arrival protocol',
   c3k='You ask,', c3b='she saves it', save='Save this: starting in December, whitening will take 2 sessions.',
   doc='Whitening: 2 sessions', saved='Saved under Procedures ✓', illus='Illustrative conversation',
   e1='Fewer people', e2='asking', e3='More people', e4='solving',
   sub1='Your company’s', sub2='knowledge tower', works='Works in Claude or ChatGPT', cta='I want my Tower'),
}

TOWER_ICON = '<svg width="92" height="92" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 1.8v2.4"/><rect x="7" y="4.2" width="10" height="4" rx="1"/><rect x="6" y="8.2" width="12" height="4.6" rx="1"/><rect x="5" y="12.8" width="14" height="4.6" rx="1"/><rect x="4" y="17.4" width="16" height="4.8" rx="1"/></svg>'

def floors(t):
    out = []
    names = [t['f1'], t['f2'], t['f3'], t['f4']]
    for i, name in enumerate(names):
        top = 1700 - 140 * (i + 1)
        anims = [f'rise .5s {8.9 + i * 0.35:.2f}s both']
        if i == 0: anims += ['hlOn .3s 15.9s forwards', 'hlOff .4s 18.6s forwards']
        if i == 1: anims += ['hlOn .3s 21.5s forwards', 'hlOff .4s 24.4s forwards']
        out.append(f'<div class="floor anim" style="top:{top}px;animation:{", ".join(anims)}">'
                   f'<span class="n">0{i+1}</span><span class="l">{name}</span>'
                   '<span class="win"><i></i><i></i><i></i></span></div>')
    return '\n  '.join(out)

def page(t):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head><meta charset="utf-8"><style>{style}{extra}</style></head>
<body>

<!-- A1: a mesma pergunta (0 - 3.1) -->
<section class="scene light" data-in="0" data-out="3.1">
  <div class="q anim" style="left:100px;top:620px;animation:pop .4s .2s both">{t['q']}<small>{t['who1']}</small></div>
  <div class="q anim" style="left:250px;top:930px;animation:pop .4s .85s both">{t['q']}<small>{t['who2']}</small></div>
  <div class="q anim" style="left:140px;top:1240px;animation:pop .4s 1.5s both">{t['q']}<small>{t['who3']}</small></div>
  <div class="abs disp" style="left:90px;top:250px;font-size:84px;font-weight:700;line-height:1.08">
    <div class="anim" style="animation:up .4s 2.0s both">{t['h1a']}</div>
    <div class="anim" style="color:var(--muted);animation:up .4s 2.2s both">{t['h1b']}</div>
  </div>
</section>

<!-- A2: informação espalhada (3.1 - 5.9) -->
<section class="scene light" data-in="3.1" data-out="5.9">
  <div class="scat anim" style="left:120px;top:560px;transform:rotate(-6deg);animation:pop .35s 3.15s both">{t['s1']}</div>
  <div class="scat anim" style="left:600px;top:700px;animation:pop .35s 3.35s both"><span style="display:inline-block;transform:rotate(5deg)">{t['s2']}</span></div>
  <div class="scat anim" style="left:300px;top:860px;animation:pop .35s 3.55s both">{t['s3']}</div>
  <div class="abs disp" style="left:90px;right:60px;top:1160px;font-size:96px;font-weight:700;line-height:1.08">
    <div class="anim" style="animation:up .4s 3.9s both">{t['h2a']}</div>
    <div class="anim" style="animation:up .4s 4.1s both">{t['h2b']}</div>
    <div class="anim" style="animation:up .4s 4.3s both">{t['h2c']}<span style="color:var(--accent)">.</span></div>
  </div>
</section>

<!-- B: tudo em um lugar só (5.9 - 8.7) -->
<section class="scene light" data-in="5.9" data-out="8.7">
  <div class="abs disp" style="left:90px;right:60px;top:700px;font-size:112px;font-weight:700;line-height:1.06">
    <div class="anim" style="animation:up .45s 6.0s both">{t['b1']}</div>
    <div class="anim" style="animation:up .45s 6.2s both">{t['b2']}<span style="color:var(--accent)">.</span></div>
    <div class="anim" style="margin-top:70px;color:var(--muted);animation:up .45s 7.0s both">{t['b3']}<span style="color:var(--accent)">.</span></div>
  </div>
  <div class="abs anim" style="left:-1100px;top:-500px;width:3300px;height:3300px;border-radius:50%;background:var(--dark);animation:expand .5s 8.2s both"></div>
</section>

<!-- C/D/E: a torre (8.7 - 25.2) -->
<section class="scene dark" data-in="8.7" data-out="25.2">
  <!-- headers -->
  <div class="abs hdr disp anim" style="animation:upSm .4s 8.75s both, outUp .3s 13.7s forwards">
    <div class="k">{t['c1k']}</div><div class="b">{t['c1b']}</div><div class="s" style="letter-spacing:0">{t['c1s']}</div>
  </div>
  <div class="abs hdr disp anim" style="animation:upSm .4s 14.05s both, outUp .3s 19.2s forwards">
    <div class="k">{t['c2k']}</div><div class="b">{t['c2b']}</div>
  </div>
  <div class="abs hdr disp anim" style="animation:upSm .4s 19.55s both">
    <div class="k">{t['c3k']}</div><div class="b">{t['c3b']}</div>
  </div>

  <!-- tower -->
  <div class="abs anim" style="left:538px;top:1000px;width:4px;height:56px;background:#3a3a3e;animation:fadeIn .3s 10.5s both"></div>
  <div class="abs dot anim" style="left:527px;top:984px;width:26px;height:26px;animation:pop .35s 10.6s both"></div>
  <div class="abs anim" style="left:220px;width:640px;top:1056px;height:88px;border-radius:22px 22px 10px 10px;background:#fff;color:var(--ink);display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:700;animation:rise .5s 10.3s both">{t['roof']}</div>
  {floors(t)}
  <div class="abs anim" style="left:120px;right:120px;top:1702px;height:3px;background:#3a3a3e;animation:grow .5s 8.8s both"></div>

  <!-- pergunta -->
  <div class="msg anim" style="top:500px;animation:up .45s 14.5s both, fadeOut .3s 19.1s forwards"><div class="who">{t['you']}</div><div class="tx">{t['ask']}</div></div>
  <div class="abs dot anim" style="left:527px;top:640px;animation:travel1 .9s 15.0s both, fadeOut .2s 15.9s forwards"></div>
  <div class="msg anim" style="top:690px;animation:up .45s 16.4s both, fadeOut .3s 19.1s forwards"><div class="who t">{t['roof']}</div><div class="tx" style="font-size:33px">{t['ans']}</div><span class="src">{t['srcl']}</span></div>

  <!-- guardar -->
  <div class="msg anim" style="top:500px;animation:up .45s 19.8s both"><div class="who">{t['you']}</div><div class="tx">{t['save']}</div></div>
  <div class="abs anim" style="left:330px;top:680px;width:420px;background:#fff;color:var(--ink);border-radius:22px;padding:18px 26px;font-size:30px;font-weight:700;box-shadow:0 20px 50px rgba(0,0,0,.4);animation:travel2 1.1s 20.6s both">📄 {t['doc']}</div>
  <div class="msg anim" style="top:720px;left:auto;right:90px;animation:pop .4s 22.0s both"><div class="who t">{t['roof']}</div><div class="tx">{t['saved']}</div></div>

  <div class="abs anim" style="left:0;right:0;top:1770px;text-align:center;font-size:28px;color:rgba(255,255,255,.45);animation:fadeIn .3s 14.5s both">{t['illus']}</div>
</section>

<!-- F: o que muda (25.2 - 29.6) -->
<section class="scene light" data-in="25.2" data-out="29.6">
  <div class="abs disp" style="left:90px;right:60px;top:640px;font-size:118px;font-weight:700;line-height:1.06">
    <div class="anim" style="animation:up .45s 25.3s both">{t['e1']}</div>
    <div class="anim" style="animation:up .45s 25.5s both">{t['e2']}<span style="color:var(--accent)">.</span></div>
    <div class="anim" style="margin-top:80px;color:var(--muted);animation:up .45s 26.8s both">{t['e3']}</div>
    <div class="anim" style="color:var(--muted);animation:up .45s 27.0s both">{t['e4']}<span style="color:var(--accent)">.</span></div>
    <div class="anim" style="height:12px;width:520px;background:var(--accent);border-radius:6px;margin-top:20px;transform-origin:left;animation:grow .5s 27.5s both"></div>
  </div>
</section>

<!-- G: fechamento (29.6 - fim) -->
<section class="scene dark" data-in="29.6" data-out="99">
  <div class="abs anim" style="left:0;right:0;top:430px;text-align:center;animation:upSm .5s 29.7s both">
    <div style="font-size:52px;font-weight:700;letter-spacing:.06em">PERFORMANCE &amp; IMPACT</div>
    <div style="font-size:30px;font-weight:500;letter-spacing:.62em;margin-top:10px;opacity:.75;padding-left:.62em">SOLUTIONS</div>
  </div>
  <div class="abs" style="left:540px;top:770px;width:0;height:0">
    <div class="abs ring anim" style="left:-150px;top:-150px;width:300px;height:300px;animation:pulse 1.6s 30.0s infinite"></div>
    <div class="abs anim" style="left:-90px;top:-90px;width:180px;height:180px;border-radius:50%;background:var(--accent);display:flex;align-items:center;justify-content:center;animation:pop .45s 29.9s both">{TOWER_ICON}</div>
  </div>
  <div class="abs disp anim" style="left:0;right:0;top:920px;text-align:center;font-size:170px;font-weight:800;line-height:1;animation:up .45s 30.2s both">Tower</div>
  <div class="abs anim disp" style="left:0;right:0;top:1110px;text-align:center;font-size:58px;font-weight:600;line-height:1.15;opacity:.85;animation:upSm .4s 30.6s both">{t['sub1']}<br>{t['sub2']}</div>
  <div class="abs anim" style="left:0;right:0;top:1270px;text-align:center;font-size:32px;opacity:.55;animation:upSm .4s 31.0s both">{t['works']}</div>
  <div class="abs anim" style="left:190px;right:190px;top:1380px;background:#fff;color:var(--ink);border-radius:999px;text-align:center;padding:38px 0;font-size:46px;font-weight:700;animation:pop .45s 31.4s both">{t['cta']}</div>
  <div class="abs anim" style="left:0;right:0;top:1530px;text-align:center;animation:fadeIn .3s 32.0s both">
    <div class="anim" style="font-size:80px;font-weight:300;animation:bob 1s 32.0s infinite">↓</div>
  </div>
</section>

<script>
  const scenes=[...document.querySelectorAll('.scene')];
  window.renderAt=function(t){{
    for(const s of scenes) s.style.display=(t>=+s.dataset.in && t<+s.dataset.out)?'block':'none';
    for(const a of document.getAnimations()){{ a.pause(); a.currentTime=t*1000; }}
  }};
  renderAt(0);
</script>
</body>
</html>
"""

for k, t in T.items():
    (here / f'tower-{k}.html').write_text(page(t), encoding='utf-8')
print('ok')
