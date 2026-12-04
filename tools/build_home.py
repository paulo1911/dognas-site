"""Landing pages (pt at /, en at /en/, es at /es/) for two audiences: home users and tech /
smart-home users. Run: python3 tools/build_home.py (screenshots live in assets/shots/<lang>/)."""
import os, re, html, hashlib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo
from home_copy import NEW
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = 'me.pauloleite.dev@gmail.com'
# Google Analytics 4 on the site only — the apps collect nothing; see the privacy page.
ADSENSE_CLIENT = 'ca-pub-1648236694876178'
# Ad unit ids (AdSense > Ads > By ad unit > Display ads). Empty = that banner is not rendered (only the account meta tag stays).
# MID: one banner inside blog articles, mobile and desktop. SIDE: desktop sidebar only (the sidebar is display:none below 1000 px).
ADSENSE_SLOT_MID = ''
ADSENSE_SLOT_SIDE = ''
GA_TAG = '''<meta name="google-adsense-account" content="ca-pub-1648236694876178">
<script>
// GoatCounter: cookieless pageview counter, no personal data, so it needs no consent and counts every visit, including visitors who
// decline Google Analytics. Set GC to the site code (the part before .goatcounter.com); empty = off. Not loaded on localhost.
(function () {
  var GC = 'dognas';
  if (!GC || /^(localhost|127\\.|\\[::1\\])/.test(location.hostname)) return;
  var s = document.createElement('script'); s.async = 1; s.src = 'https://gc.zgo.at/count.js';
  s.setAttribute('data-goatcounter', 'https://' + GC + '.goatcounter.com/count'); document.head.appendChild(s);
})();
</script>
<script>
// Google Analytics 4 runs only after the visitor accepts (nothing is loaded before). Site only: the apps collect nothing.
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('consent', 'default', {analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'});
(function () {
  var KEY = 'dognas_consent', ID = 'G-HJDFSS9D15', AD = 'ca-pub-1648236694876178', L = (document.documentElement.lang || 'pt').slice(0, 2);
  var TXT = {
    pt: ['<b>Cookies só com a sua permissão.</b>Usamos Google Analytics e AdSense apenas se você aceitar. O site funciona igual se você recusar. Os apps não coletam nada.', 'Aceitar', 'Não, obrigado', 'Política de privacidade', 'Preferências de cookies'],
    en: ['<b>Cookies, only with your OK.</b>We use Google Analytics and AdSense only if you accept. The site works the same if you decline. The apps collect nothing.', 'Accept', 'No, thanks', 'Privacy policy', 'Cookie preferences'],
    es: ['<b>Cookies, solo con tu permiso.</b>Usamos Google Analytics y AdSense solo si aceptas. El sitio funciona igual si rechazas. Las apps no recogen nada.', 'Aceptar', 'No, gracias', 'Política de privacidad', 'Preferencias de cookies']
  }[L] || [];
  // Cookie banner: a short notice with one button (the former variant C, which won the 2026-11 A/B/C test: ~33 % accepted vs 1-2 % for the two-button texts).
  // Consent is given only by clicking it. The footer's "Cookie preferences" opens the two-button text (TXT) so anyone can decline or withdraw.
  // Anonymous counts go to GoatCounter: consent/<shown|accept>/c/<lang> (the "c" is kept so the series continues the experiment's).
  var TXTC = {
    pt: ['<b>Cookies:</b> a gente guarda estat\u00edsticas de visitas para melhorar sua experi\u00eancia de navega\u00e7\u00e3o. Ao continuar, voc\u00ea concorda com nossa <a href="/privacy/#pt">pol\u00edtica de privacidade</a>.', 'Concordar e Fechar'],
    en: ['<b>Cookies:</b> we keep visit statistics to improve your browsing experience. By continuing, you agree to our <a href="/privacy/#en">privacy policy</a>.', 'Agree and Close'],
    es: ['<b>Cookies:</b> guardamos estad\u00edsticas de visitas para mejorar tu experiencia de navegaci\u00f3n. Al continuar, aceptas nuestra <a href="/privacy/#es">pol\u00edtica de privacidad</a>.', 'Aceptar y cerrar']
  }[L] || [];
  var V = 'c';
  // Sends a GoatCounter event. Uses count.js when it is ready; otherwise (slow or late third-party script, tap on the CTA right
  // after load) posts straight to the same endpoint, so a store click is never dropped. Mirrors count.js' own filters (local host, #toggle-goatcounter).
  function gcSend(path, title) {
    try {
      if (/^(localhost|127\\.|\\[::1\\])/.test(location.hostname) || localStorage.getItem('skipgc') === 't') return;
      if (window.goatcounter && window.goatcounter.count) { window.goatcounter.count({path: path, title: title, event: true}); return; }
      var e = encodeURIComponent, u = 'https://dognas.goatcounter.com/count?p=' + e(path) + '&t=' + e(title) + '&e=true&s=' + screen.width + '&r=' + e(document.referrer) + '&q=' + e(location.search) + '&rnd=' + Math.random().toString(36).slice(2, 7);
      if (!(navigator.sendBeacon && navigator.sendBeacon(u))) new Image().src = u;
    } catch (err) {}
  }
  function gcConsent(action) { gcSend('consent/' + action + '/' + V + '/' + L, 'Cookie banner: ' + action + ' \u00b7 ' + V + ' \u00b7 ' + L); }
  function shownOnce() { try { if (sessionStorage.getItem('dognas_bshown')) return; sessionStorage.setItem('dognas_bshown', '1'); } catch (e) {} gcConsent('shown'); }
  // One-time re-ask (2026-11): visitors who declined while the A/B texts ran (stored variant a or b) are asked again with the current notice; those who accepted keep their choice.
  // Runs once per browser (dognas_consent_v2) and then drops the experiment's dognas_banner_v.
  (function () { try { if (localStorage.getItem('dognas_consent_v2')) return; var v = localStorage.getItem('dognas_banner_v'); if ((v === 'a' || v === 'b') && localStorage.getItem(KEY) === 'denied') localStorage.removeItem(KEY); localStorage.setItem('dognas_consent_v2', '1'); localStorage.removeItem('dognas_banner_v'); } catch (e) {} })();
  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function write(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function load() {
    if (window.__dnGA) return; window.__dnGA = 1;
    gtag('consent', 'update', {analytics_storage: 'granted', ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted'});
    // The single blog banner (<ins class=adsbygoogle>) exists only on blog posts; its script loads only after the visitor accepts.
    if (document.querySelector('ins.adsbygoogle')) { var a = document.createElement('script'); a.async = 1; a.crossOrigin = 'anonymous'; a.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + AD; document.head.appendChild(a); document.querySelectorAll('ins.adsbygoogle').forEach(function (n) { if (n.offsetParent === null) return; (window.adsbygoogle = window.adsbygoogle || []).push({}); }); }
    var s = document.createElement('script'); s.async = 1; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID; document.head.appendChild(s);
    gtag('js', new Date()); gtag('config', ID);
  }
  // One shape for every click and view so GA4 can rank CTAs: cta_id (position on the page), cta_text, cta_target, lang, page_depth.
  function ctaParams(a) {
    var h = document.documentElement, depth = Math.round(100 * (window.scrollY + window.innerHeight) / Math.max(h.scrollHeight, 1));
    var img = a.querySelector('img'); return {cta_id: a.getAttribute('data-loc') || '', cta_text: ((a.textContent || '').trim() || (img && img.alt) || '').slice(0, 60), variant: h.getAttribute('data-pv') || '', cta_target: (a.getAttribute('data-ev') || '').replace(/_(store_)?click$/, ''), lang: L, page_depth: Math.min(depth, 100)};
  }
  window.dnEvent = function (name, params) { if (window.__dnGA) gtag('event', name, params || {}); };
  // GoatCounter event for the clicks that lead to the store (cookieless, so it counts every visitor): store/<app>/<cta_id>/<lang>.
  // sendBeacon keeps it alive when the click navigates to Google Play. Views and navigation clicks are not sent (they would eat the quota).
  var GCEV = /^(?:blog_)?(server|lite|client)_(?:store|download)_click$/;
  function gcEvent(a) {
    var m = GCEV.exec(a.getAttribute('data-ev') || ''); if (!m) return;
    gcSend('store/' + m[1] + '/' + (a.getAttribute('data-loc') || 'unknown') + '/' + L, 'Store click: ' + m[1] + ' \u00b7 ' + (a.getAttribute('data-loc') || 'unknown') + ' \u00b7 ' + L);
  }
  function banner(fromPrefs) {
    var old = document.getElementById('dn-consent'); if (old) old.remove();
    var d = document.createElement('div'); d.id = 'dn-consent'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Cookies');
    // One button when first asked; the footer link (fromPrefs) shows both choices.
    if (!fromPrefs && TXTC.length) d.innerHTML = '<p>' + TXTC[0] + '</p><div><button type="button" data-v="granted">' + TXTC[1] + '</button></div>';
    else d.innerHTML = '<p>' + TXT[0] + ' <a href="/privacy/#' + L + '">' + TXT[3] + '</a></p><div><button type="button" data-v="granted">' + TXT[1] + '</button><button type="button" data-v="denied">' + TXT[2] + '</button></div>';
    d.addEventListener('click', function (e) { var v = e.target.getAttribute && e.target.getAttribute('data-v'); if (!v) return; if (!fromPrefs) gcConsent(v === 'granted' ? 'accept' : 'decline'); write(v); d.remove(); document.documentElement.style.removeProperty('--dn-h'); if (v === 'granted') { load(); window.dnEvent('page_view'); } });
    document.body.appendChild(d);
    if (!fromPrefs) shownOnce();
    document.documentElement.style.setProperty('--dn-h', (d.offsetHeight + 16) + 'px'); // lifts the floating CTA above the banner on phones
  }
  if (read() === 'granted') { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load(); }
  document.addEventListener('DOMContentLoaded', function () {
    if (!read()) banner();
    document.addEventListener('click', function (e) {
      var prefs = e.target.closest && e.target.closest('[data-cookie-prefs]'); if (prefs) { e.preventDefault(); banner(true); return; }
      var a = e.target.closest && e.target.closest('[data-ev]'); if (a) { window.dnEvent(a.getAttribute('data-ev'), ctaParams(a)); gcEvent(a); }
    });
    // cta_view = a CTA was actually on screen (>= 60 %), once per id and page view: clicks / views = that CTA's click rate.
    if ('IntersectionObserver' in window) {
      var seen = {}, vio = new IntersectionObserver(function (es) { es.forEach(function (x) { var a = x.target, id = a.getAttribute('data-loc'); if (x.isIntersecting && !seen[id]) { seen[id] = 1; window.dnEvent('cta_view', ctaParams(a)); } }); }, {threshold: .6});
      document.querySelectorAll('a[data-loc][data-ev$="_click"]:not([data-ev=lang_switch]):not([data-ev=support_click]):not([data-ev=requirements_click]):not([data-ev=blog_share_click])').forEach(function (n) { vio.observe(n); });
    }
    var plans = document.getElementById('planos');
    if (plans && 'IntersectionObserver' in window) { var io = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { window.dnEvent('pro_view', {lang: L}); io.disconnect(); } }, {threshold: .4}); io.observe(plans); }
    document.addEventListener('toggle', function (e) { var d = e.target; if (d && d.tagName === 'DETAILS' && d.open) window.dnEvent('faq_open', {question: Array.prototype.indexOf.call(d.parentNode.children, d), lang: L}); }, true);
    document.querySelectorAll('[data-cookie-prefs]').forEach(function (n) { if (TXT[4]) n.textContent = TXT[4]; });
  });
})();
</script>
'''
# Pages caches files for 10 min: the CSS URL changes whenever its content does, so a new page
# never renders with a cached old stylesheet.
CSS_V = hashlib.sha1(open(os.path.join(ROOT, 'assets/style.css'), 'rb').read()).hexdigest()[:8]
def inline_css(*files):
    """The stylesheet goes inline (<= ~15 KB): no render-blocking request, and GitHub Pages' 10-min cache can never serve a stale one."""
    css = ''.join(open(os.path.join(ROOT, 'assets', f)).read() for f in files)
    css = re.sub(r'\s+', ' ', re.sub(r'/\*.*?\*/', '', css, flags=re.S))
    return '<style>' + re.sub(r'\s*([{};:,>])\s*', r'\1', css).strip() + '</style>'
CSS_INLINE = inline_css('style.css')
# English is the default language (root); pt lives at /pt/ and es at /es/. Dict order = order in the language switcher.
LANGS = {'en': ('en', ''), 'pt': ('pt-BR', 'pt/'), 'es': ('es', 'es/')}
NAMES = {'en': 'English', 'pt': 'Português', 'es': 'Español'}
# Inline SVG icons (24×24, stroke = currentColor), one per feature card and audience.
ICONS = {
 'phone-free': '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M10 18.5h4"/><path d="m9 10 2 2 4-4"/>',
 'people': '<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A4.5 4.5 0 0 1 21 18.5"/>',
 'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
 'no-cloud': '<path d="M7 18h10a4 4 0 0 0 .7-7.94A6 6 0 0 0 6.2 9.1 4.5 4.5 0 0 0 7 18z"/><path d="m3 3 18 18"/>',
 'server': '<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01M11 7.5h6M11 16.5h6"/>',
 'smart-home': '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M9.5 15.5a3.5 3.5 0 0 1 5 0M8 13.2a6 6 0 0 1 8 0"/><path d="M12 18h.01"/>',
 'shield': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m8.5 12 2.5 2.5 4.5-4.5"/>',
 'power': '<path d="M12 3v8"/><path d="M6.6 6.6a8 8 0 1 0 10.8 0"/>',
 'ssd': '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 10h6M7 14h3"/><path d="M17 10v4"/>',
 'hdd': '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="10" r="4"/><circle cx="12" cy="10" r=".6"/><path d="M8 17.5h8"/>',
 'sd': '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M10 3v4M13 3v4"/><path d="M9 14h6"/>',
 'devices': '<rect x="2" y="6" width="7" height="13" rx="1.5"/><rect x="15" y="6" width="7" height="13" rx="1.5"/><path d="M9 12.5h6"/><path d="M12 9v7"/>',
 'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/><path d="M11 13v2h2v-2"/>',
 'home': '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h5v-6h4v6h5V10"/>',
 'terminal': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M12.5 15H17"/>',
}
def icon(k): return f'<span class="ico"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg></span>'
PLAY = {'server': 'https://play.google.com/store/apps/details?id=com.dognas.server',
        'lite': 'https://play.google.com/store/apps/details?id=com.dognas.client.lite'}
# DogNAS Client (Flutter) Play URL: the secondary CTA points to it and the Lite is the "lightweight alternative" (live since 2026-11-01).
CLIENT_PLAY = 'https://play.google.com/store/apps/details?id=com.dognas.client'
# Must match the live offer in the Play Console (70% off Pro): set to False and rebuild the day it ends.
PRO_LAUNCH_OFFER = True
def client_play(loc):
    """Play link of DogNAS Client with the same utm referrer the other store links carry (campaign = placement)."""
    return CLIENT_PLAY + ('&' if '?' in CLIENT_PLAY else '?') + 'referrer=utm_source%3Ddognas.app%26utm_medium%3Dwebsite%26utm_campaign%3D' + loc
from blog_content import has_blog, blog_dir, load as load_blog, article_path
def blog_link(L, base): return f'<a href="{base}{blog_dir(L)}">Blog</a> · ' if has_blog(L) else ''
def blog_nav(L, base, page):
    """Header link to the blog (BLOG-10): only when that language has published articles."""
    return f'<a class="blog-link" data-ev="blog_nav_click" data-loc="nav_blog_{page}" href="{base}{blog_dir(L)}">Blog</a>' if has_blog(L) else ''
BLOG_HOME = {
 'en': dict(h2='From the blog', lead='Practical guides to get started and get more from your old Android.', all='All guides →', guide='Read the guide:'),
 'pt': dict(h2='No blog', lead='Guias práticos para começar e aproveitar melhor o seu Android antigo.', all='Todos os guias →', guide='Leia o guia:'),
 'es': dict(h2='En el blog', lead='Guías prácticas para empezar y sacar más provecho de tu Android viejo.', all='Todas las guías →', guide='Lee la guía:'),
}
BLOG_FEATURED = ['old-android-server', 'home-nas', 'free-phone-space']  # the three intents: start, compare, free up space
BLOG_FAQ = {0: 'old-android-server', 1: 'tv-box-server', 2: 'old-tablet', 3: 'pc-phone-transfer', 5: 'old-laptop-hdd', 11: 'home-nas'}  # FAQ index -> guide (same order in every language)
def blog_articles(L):
    arts, _ = load_blog()  # content errors are reported by build_blog.py
    return {a['group']: a for a in arts if a['lang'] == L}
def blog_teasers(L, base):
    arts, t = blog_articles(L), BLOG_HOME[L]
    cards = ''.join(f'<a class="post" href="{base}{article_path(a)}" data-ev="blog_home_teaser_click" data-loc="home_blog_{g}"><img src="{base}{a["cover"][:-5]}-600.webp" alt="{html.escape(a["cover_alt"])}" width="600" height="315" loading="lazy"><span class="cat">{html.escape(a["category"])}</span><h3>{html.escape(a["title"])}</h3><p>{html.escape(a["summary"])}</p></a>'
                    for g in BLOG_FEATURED for a in [arts.get(g)] if a)
    if not cards: return ''
    return f'<section id="blog" class="audience"><h2>{t["h2"]}</h2><p class="lead">{t["lead"]}</p><div class="posts">{cards}</div><p class="note"><a data-ev="blog_home_all_click" data-loc="home_blog_all" href="{base}{blog_dir(L)}">{t["all"]}</a></p></section>'
def blog_faq_link(L, base, i):
    a = blog_articles(L).get(BLOG_FAQ.get(i, ''))
    return f' <a class="faq-guide" data-ev="blog_home_context_click" data-loc="home_faq_{a["group"]}" href="{base}{article_path(a)}">{BLOG_HOME[L]["guide"]} {html.escape(a["title"])}</a>' if a else ''
NAS_SEC = {
 'pt': dict(k='O que é um NAS', h='Um servidor NAS no seu Android', p='NAS quer dizer armazenamento em rede: um aparelho que guarda os arquivos e que os outros aparelhos da casa acessam pelo Wi-Fi. O DogNAS faz do seu Android antigo esse servidor NAS, sem nuvem e sem comprar equipamento.',
   pts=['No celular, use o app DogNAS Client (ou o Client Lite) para ver, enviar e baixar arquivos.', 'No PC e no Mac, use qualquer app de SFTP, como FileZilla ou WinSCP.', 'O acesso é por SFTP, cifrado: o DogNAS não cria uma pasta de rede do Windows.'], guides='Guias sobre NAS doméstico:'),
 'en': dict(k='What is a NAS', h='A NAS server on your Android', p='NAS means network-attached storage: a device that keeps the files and that the other devices at home reach over Wi-Fi. DogNAS turns your old Android into that NAS server, with no cloud and no hardware to buy.',
   pts=['On your phone, use the DogNAS Client (or Client Lite) app to browse, upload and download files.', 'On a PC or Mac, use any SFTP app, such as FileZilla or WinSCP.', 'Access is over encrypted SFTP: DogNAS does not create a Windows network folder.'], guides='Guides on a home NAS:'),
 'es': dict(k='Qué es un NAS', h='Un servidor NAS en tu Android', p='NAS significa almacenamiento en red: un dispositivo que guarda los archivos y al que los demás dispositivos de casa acceden por Wi-Fi. DogNAS convierte tu Android antiguo en ese servidor NAS, sin nube y sin comprar equipo.',
   pts=['En el móvil, usa la app DogNAS Client (o Client Lite) para ver, subir y descargar archivos.', 'En PC y Mac, usa cualquier app de SFTP, como FileZilla o WinSCP.', 'El acceso es por SFTP cifrado: DogNAS no crea una carpeta de red de Windows.'], guides='Guías sobre NAS doméstico:'),
}
def nas_section(L, base):
    n, arts = NAS_SEC[L], blog_articles(L)
    pts = ''.join(f'<li>{x}</li>' for x in n['pts'])
    links = ' · '.join(f'<a data-ev="blog_home_context_click" data-loc="home_nas_{g}" href="{base}{article_path(arts[g])}">{html.escape(arts[g]["title"])}</a>' for g in ('home-nas', 'nas-vs-android') if g in arts)
    guides = f'<p class="note">{n["guides"]} {links}</p>' if links else ''
    return f'<section id="nas" class="audience"><p class="kicker">{n["k"]}</p><h2>{n["h"]}</h2><p class="lead">{n["p"]}</p><ul class="points nas-points">{pts}</ul>{guides}</section>'
def play(app, loc):
    # `referrer` lets Play Console attribute store visits to this site (the apps themselves collect nothing).
    return f"{PLAY[app]}&referrer=utm_source%3Ddognas.app%26utm_medium%3Dwebsite%26utm_campaign%3D{loc}"
# Rating line (B only, since 2026-12-03): the owner reported 5.0 stars and 50+ reviews on the server's Play listing that day. It is a real
# figure, not a placeholder; re-check it in the Play Console before every deploy that touches it and drop it if the rating falls.
# SITE-PLAY experiment: A = current red button, B = official Google Play badge. Both are rendered; CSS shows one by html[data-pv].
# Assignment 50/50 per browser in localStorage (no cookie); without storage the visitor sees A. B links carry the cta_id suffix `_b`.
PV_SCRIPT = "<script>(function(){try{var v=localStorage.getItem('dognas_play_v');if(v!=='a'&&v!=='b'){v=Math.random()<.5?'a':'b';localStorage.setItem('dognas_play_v',v)}document.documentElement.setAttribute('data-pv',v)}catch(e){}})()</script>"
BADGE = {'pt': ('pt-br', 'Disponível no Google Play'), 'en': ('en', 'Get it on Google Play'), 'es': ('es-419', 'Disponible en Google Play')}
TM_NOTE = {'pt': 'Google Play e o logotipo do Google Play são marcas da Google LLC.', 'en': 'Google Play and the Google Play logo are trademarks of Google LLC.', 'es': 'Google Play y el logotipo de Google Play son marcas registradas de Google LLC.'}
def play_badge(L, base, loc, app='server'):
    f, alt = BADGE[L]
    return f'<a class="pv-b" data-ev="{app}_store_click" data-loc="{loc}_b" href="{play(app, loc + "_b")}" rel="noopener"><img src="{base}assets/badges/{f}.png" alt="{alt}" width="168" height="65"></a>'
T = {
 'pt': dict(title='DogNAS — Servidor NAS no Android, em casa', desc='Transforme um celular, tablet ou TV box Android em servidor NAS da sua casa pelo Wi-Fi: fotos, vídeos e documentos em casa. Sem nuvem, sem mensalidade.',
   h1='Seu Android! Seu armazenamento particular.', lead='Seu tablet, celular ou TV box Android compatível vira um servidor NAS na sua casa: guarde e acesse fotos, vídeos e documentos pelo Wi-Fi. Sem nuvem, sem mensalidade e sem comprar equipamento.',
   points=['Use um Android que você já tem', 'Conecte outros celulares por QR Code', 'Comece grátis, sem assinatura'], cta='Baixar o DogNAS grátis',
   rating='5,0 na Google Play · mais de 50 avaliações', rating_aria='Nota 5,0 de 5 na Google Play, mais de 50 avaliações', cc_h='Já tem o servidor? Conecte seu celular', cc_p='Tudo o que você precisa para liberar espaço no seu celular no dia a dia, aproveitando um Android antigo que você já tem!', cc_pts=['Veja, envie e baixe arquivos e pastas pelo Wi-Fi de casa', 'Escaneie documentos em PDF direto para o DogNAS', 'Backup automático de fotos e pastas do celular (Pro)'], cc_alt='Tela inicial do DogNAS Client com o botão Escanear QR Code', cc_btn='Baixar o DogNAS Client', cc_lite='Prefere algo mais leve? Use o Client Lite', micro='Android 7.0 ou superior · celular, tablet ou TV box · na mesma rede Wi-Fi. Confira os requisitos.', sub='Já tem o servidor? Baixe o Client Lite', sub_client='Já tem o servidor? Baixe o DogNAS Client', lite_alt='Prefere algo mais leve? Use o Client Lite',
   important='Seus arquivos ficam no armazenamento configurado no seu dispositivo servidor. O acesso depende da configuração de rede e das credenciais do DogNAS. Para arquivos importantes, mantenha uma cópia de backup independente.', important_h='Importante', cookies='Preferências de cookies',
   soon='Em breve na Google Play', get_server='Baixar o DogNAS (servidor)', get_lite='Baixar o DogNAS Client Lite', alt1='Servidor DogNAS online', alt2='Arquivos no DogNAS Client',
   who='Para quem é o DogNAS?',
   ben_kicker='Benefícios', ben_h2='Os problemas que o DogNAS resolve', ben_lead='Em casa, no home office ou na casa inteligente, o DogNAS acaba com dores do dia a dia usando um Android que você já tem.',
   ben=[('home', 'Uso doméstico', [
          ('Celular sempre cheio, sem espaço para fotos e vídeos.', 'Envie fotos e vídeos para o DogNAS pelo Wi-Fi e libere espaço no celular. Mantenha também uma cópia independente do que é importante.'),
          ('Mensalidade de nuvem que só aumenta.', 'Use o Android parado na gaveta: o Grátis guarda até 64 GB e o Pro é compra única, sem assinatura.'),
          ('Fotos da família espalhadas e guardadas em servidores de terceiros.', 'Tudo num lugar só, dentro de casa: um perfil e um PIN para cada pessoa, sem nuvem e sem conta.')]),
        ('briefcase', 'Home office', [
          ('Arquivos de trabalho presos em pendrives e em e-mails para si mesmo.', 'Abra do PC, do Mac, do tablet ou do celular pela rede: FileZilla, WinSCP, Cyberduck ou DogNAS Client.'),
          ('NAS tradicional caro e difícil de configurar.', 'Instale um app, toque em Iniciar e pareie com QR Code e PIN. Sem mexer no roteador.'),
          ('Documentos de clientes em nuvem pública.', 'Ficam na sua rede, cifrados no caminho (SSH/SFTP), com uma credencial por aparelho que você revoga quando quiser.')]),
        ('smart-home', 'Smart home', [
          ('Gravações das câmeras presas à nuvem paga do fabricante.', 'Câmeras e NVRs com envio por SFTP gravam direto no DogNAS, na sua rede.'),
          ('Automações sem um lugar para guardar arquivos.', 'Home Assistant, Node-RED, rclone e scripts enviam e buscam arquivos por SFTP.'),
          ('Servidor que para quando falta luz.', 'O celular tem bateria própria e, no Pro, o DogNAS pode iniciar sozinho depois de reiniciar (depende do aparelho e das permissões do Android).')])],
   aud=[('casa', 'Para sua casa', 'Seu Android antigo vira o armazenamento da família, pelo Wi-Fi. Sem complicação.', 'Ver como funciona'),
        ('tech', 'Para quem é de tecnologia', 'Um servidor SFTP na sua rede: NAS em casa ou no escritório, smart home e IoT.', 'Ver detalhes técnicos')],
   home_kicker='Para sua casa', home_h2='Seu Android antigo como armazenamento da casa, pelo Wi-Fi',
   home_lead='Aquele celular parado na gaveta passa a guardar as fotos, os vídeos e os documentos de todo mundo. Você acessa pelo celular, de qualquer cômodo, sem cabos e sem pagar nuvem.',
   home_feats=[('Libere espaço no seu celular!', 'Use o DogNAS Client para mandar fotos e vídeos do seu celular para o DogNAS, que guarda tudo no seu perfil. Antes de apagar do celular, confira se os arquivos estão no DogNAS e mantenha uma cópia independente do que é importante.'),
               ('Um espaço para cada pessoa', 'Cada perfil tem seu PIN e suas pastas. Ninguém vê os arquivos dos outros.'),
               ('Fácil de conectar', 'Use o DogNAS Client para se conectar ao seu servidor DogNAS: aponte a câmera para o QR Code, digite o PIN e pronto.'),
               ('Sem nuvem e sem mensalidade', 'Os arquivos ficam no armazenamento do seu Android DogNAS, acessíveis pelo Wi-Fi da sua casa. Nada de conta, anúncios ou cobrança todo mês. Use todo o espaço do aparelho: 32, 64, 128, 256 GB e até mais (acima de 64 GB com o DogNAS Pro).')],
   how='Como funciona',
   steps=[('Ligue o servidor', 'Instale o DogNAS no Android que vai guardar os arquivos — no aparelho, num cartão SD ou num HD USB — e toque em Iniciar.', 'server-status'),
          ('Conecte seu celular', 'Gere o QR Code de um perfil e leia com o DogNAS Client (ou o mais leve DogNAS Client Lite). Cada perfil tem seu PIN e seu espaço.', 'server-qr'),
          ('Use seus arquivos', 'Navegue, envie e baixe pelo Wi-Fi de casa. PCs e Macs conectam por SFTP.', 'client-files')],
   tech_kicker='Para tech, smart home e escritório', tech_h2='Um servidor NAS via SFTP no Android, na sua rede',
   tech_lead='Um servidor NAS leve para casa ou escritório: qualquer dispositivo, script ou automação que fale SFTP envia e busca arquivos pela rede Wi-Fi.',
   tech_feats=[('Servidor NAS em casa ou no escritório', 'Pastas por perfil, acessadas de PC, Mac e Linux com FileZilla, WinSCP, Cyberduck, rclone ou o sftp do OpenSSH.'),
               ('Smart home e IoT', 'Receba arquivos de câmeras e NVRs com envio por SFTP, backups de outros servidores e scripts de automação (Home Assistant, Node-RED, cron).'),
               ('Cifrado no caminho', 'SSH-2 com AES-GCM ou ChaCha20, chave do servidor fixada no pareamento e uma credencial por dispositivo, revogável a qualquer hora.'),
               ('Pensado para ficar ligado', 'Grava na memória interna, num cartão SD ou num HD ou pendrive USB. No Pro, pode iniciar sozinho depois de reiniciar. Alguns fabricantes limitam apps em segundo plano: veja os requisitos.')],
   prod=('Produtividade no escritório', 'Ideal para quem trabalha com fotos, vídeos e documentos e precisa organizar tudo: os arquivos ficam acessíveis no PC, no tablet e no smartphone, sem pendrives nem cabos. O DogNAS é toda a facilidade pelo seu Wi-Fi.'),
   specs_h3='Especificações',
   specs=[('Protocolo', 'SFTP sobre SSH-2'), ('Autenticação', 'Usuário e senha — uma credencial por dispositivo, revogável'),
          ('Armazenamento', 'Memória interna, cartão SD, HD ou pendrive USB'), ('Clientes', 'DogNAS Client, DogNAS Client Lite, FileZilla, WinSCP, Cyberduck, rclone, OpenSSH e scripts'),
          ('Requisitos', 'Android 7.0 ou mais recente, na mesma rede')],
   more_kicker='Para todos', more_h2='Mais espaço para o seu DogNAS', more_lead='Quer mais espaço? Ligue um SSD externo ou até aquele HD que você tirou do notebook antigo. Cada disco é um armazenamento independente: o DogNAS não junta vários discos num único volume.',
   more_feats=[('SSD externo', 'Ligue um SSD USB e ganhe espaço e velocidade para guardar tudo da casa.'), ('O HD do notebook antigo', 'Coloque o HD trocado do notebook numa case USB e dê uma nova vida a ele como armazenamento da casa.'), ('Cartão SD ou pendrive', 'O jeito mais simples de aumentar o espaço do celular que virou servidor.'), ('Vários DogNAS na casa', 'Tem mais de um Android parado? Cada um pode ser um DogNAS; o DogNAS Client mostra todos em “Meus armazenamentos”.')],
   more_note='Discos USB precisam de um celular com USB OTG. HDs mecânicos podem pedir mais energia do que o celular fornece: nesse caso, use um hub USB com fonte. No plano Grátis, o DogNAS gerencia até 64 GB; no Pro, o disco inteiro. Um único disco pode falhar: mantenha uma cópia independente dos arquivos importantes.',
   tech_photo='O Monitor do servidor: velocidade, clientes conectados e sessões TCP em tempo real.',
   more_photo='Servidor com um HD externo numa dock USB, acessado pelo celular.',
   watch='Acompanhe tudo', cap1='Transferências e clientes no servidor', cap2='Fila de transferências no celular',
   plans='Grátis para começar', planhead=('', 'Grátis', 'Pro'),
   rows=[('Armazenamento', '64 GB', 'Todo o aparelho'), ('Perfis', 'Casa + 2', 'Ilimitados'), ('Dispositivos pareados', '3', 'Ilimitados'), ('Performance', 'Boa', 'Máxima otimizada'), ('Transferências no app cliente, com o app fechado', 'Pausam', 'Continuam'), ('Após reiniciar', 'Toque para iniciar', 'Inicia sozinho')],
   plannote='DogNAS Pro: compra única, sem assinatura. O DogNAS Client e o DogNAS Client Lite são sempre gratuitos.',
   offer_badge='Lançamento: 70% OFF', offer_note='Preço de lançamento do Pro com 70% de desconto: o valor aparece no app DogNAS, na compra pela Google Play.',
   apps='Os apps', app1='O servidor: instale no Android que vai guardar os arquivos.', app2='A versão leve do app de acesso: instale no celular para ver, enviar e baixar os arquivos.', app3='O app completo para acessar seus arquivos no Android: navegue, envie, baixe e visualize fotos, vídeos e PDFs. iPhone em breve.', privacy='Política de privacidade'),
 'en': dict(title='DogNAS — Android NAS server for your home', desc='Turn an Android phone, tablet or TV box into a home NAS server over Wi-Fi: photos, videos and documents kept at home. No cloud, no monthly fee.',
   h1='Your Android! Your private storage.', lead='Your compatible Android tablet, phone or TV box becomes a NAS server at home: keep and reach photos, videos and documents over Wi-Fi. No cloud, no monthly fee, and no hardware to buy.',
   points=['Use an Android you already own', 'Connect other phones with a QR Code', 'Start free, no subscription'], cta='Download DogNAS free',
   rating='Rated 5.0 on Google Play · 50+ reviews', rating_aria='Rated 5.0 out of 5 on Google Play, more than 50 reviews', cc_h='Already have the server? Connect your phone', cc_p='Everything you need to free up space on your phone day to day, using an old Android you already have!', cc_pts=['Browse, send and download files and folders over home Wi-Fi', 'Scan documents to PDF straight to your DogNAS', "Automatic backup of your phone's photos and folders (Pro)"], cc_alt='DogNAS Client home screen with the Scan QR Code button', cc_btn='Get DogNAS Client', cc_lite='Prefer something lighter? Use Client Lite', micro='Android 7.0 or later · phone, tablet or TV box · same Wi-Fi network. Check the requirements.', sub='Already have the server? Get DogNAS Client Lite', sub_client='Already have the server? Get DogNAS Client', lite_alt='Want something lighter? Use Client Lite',
   important='Your files stay in the storage set up on your server device. Access depends on your network setup and your DogNAS credentials. For important files, keep an independent backup copy.', important_h='Important', cookies='Cookie preferences',
   soon='Coming soon to Google Play', get_server='Get DogNAS (server)', get_lite='Get DogNAS Client Lite', alt1='DogNAS server online', alt2='Files in DogNAS Client',
   who='Who is DogNAS for?',
   ben_kicker='Benefits', ben_h2='The problems DogNAS solves', ben_lead='At home, in your home office or in your smart home, DogNAS ends everyday headaches with an Android you already own.',
   ben=[('home', 'Home use', [
          ('Your phone is always full, with no room for photos and videos.', 'Send photos and videos to DogNAS over Wi-Fi and free up space on your phone. Keep an independent copy of what matters, too.'),
          ('A cloud subscription that keeps going up.', 'Use the Android sitting in a drawer: Free keeps up to 64 GB and Pro is a one-time purchase, no subscription.'),
          ('Family photos scattered around and kept on someone else’s servers.', 'Everything in one place, inside your home: a profile and a PIN for each person, no cloud and no account.')]),
        ('briefcase', 'Home office', [
          ('Work files stuck on USB sticks and in emails to yourself.', 'Open them from your PC, Mac, tablet or phone over the network: FileZilla, WinSCP, Cyberduck or DogNAS Client.'),
          ('A traditional NAS is expensive and hard to set up.', 'Install an app, tap Start and pair with a QR Code and a PIN. No router settings.'),
          ('Client documents on a public cloud.', 'They stay on your network, encrypted in transit (SSH/SFTP), with one credential per device that you can revoke at any time.')]),
        ('smart-home', 'Smart home', [
          ('Camera recordings locked into the maker’s paid cloud.', 'Cameras and NVRs that upload over SFTP record straight to DogNAS, on your network.'),
          ('Automations with nowhere to keep files.', 'Home Assistant, Node-RED, rclone and scripts send and fetch files over SFTP.'),
          ('A server that stops when the power goes out.', 'The phone has its own battery and, on Pro, DogNAS can start by itself after a reboot (it depends on the device and Android permissions).')])],
   aud=[('casa', 'For your home', 'Your old Android becomes the family’s storage, over Wi-Fi. No hassle.', 'See how it works'),
        ('tech', 'For tech people', 'An SFTP server on your network: a NAS for home or office, smart home and IoT.', 'See the tech details')],
   home_kicker='For your home', home_h2='Your old Android as home storage, over Wi-Fi',
   home_lead='That phone sitting in a drawer starts keeping everyone’s photos, videos and documents. You reach them from your phone, in any room, with no cables and no cloud bill.',
   home_feats=[('Free up space on your phone!', 'Use DogNAS Client to send photos and videos from your phone to DogNAS, which keeps them in your profile. Before deleting them from your phone, check that they are in DogNAS and keep an independent copy of what matters.'),
               ('A space for each person', 'Each profile has its own PIN and folders. Nobody sees anyone else’s files.'),
               ('Easy to connect', 'Use DogNAS Client to connect to your DogNAS server: point the camera at the QR Code, type the PIN, done.'),
               ('No cloud, no monthly fee', 'Your files stay in the storage of your DogNAS Android, reachable over your home Wi-Fi. No account, no ads, no monthly charge. Use all of the device’s space: 32, 64, 128, 256 GB and beyond (over 64 GB with DogNAS Pro).')],
   how='How it works',
   steps=[('Start the server', 'Install DogNAS on the Android that will keep your files — on the device, an SD card or a USB drive — and tap Start.', 'server-status'),
          ('Connect your phone', "Generate a profile's QR Code and scan it with DogNAS Client (or the lighter DogNAS Client Lite). Each profile has its own PIN and space.", 'server-qr'),
          ('Use your files', 'Browse, upload and download over your home Wi-Fi. PCs and Macs connect via SFTP.', 'client-files')],
   tech_kicker='For tech, smart home and office', tech_h2='A NAS server over SFTP on Android, on your network',
   tech_lead='A lightweight NAS server for home or office: any device, script or automation that speaks SFTP can send and fetch files over Wi-Fi.',
   tech_feats=[('NAS server for home or office', 'Per-profile folders, reached from PC, Mac and Linux with FileZilla, WinSCP, Cyberduck, rclone or OpenSSH’s sftp.'),
               ('Smart home and IoT', 'Receive files from cameras and NVRs that upload over SFTP, backups from other servers, and automation scripts (Home Assistant, Node-RED, cron).'),
               ('Encrypted in transit', 'SSH-2 with AES-GCM or ChaCha20, the server key pinned at pairing, and one credential per device, revocable at any time.'),
               ('Made to stay on', 'Stores to internal memory, an SD card or a USB drive. With Pro it can start by itself after a reboot. Some makers limit background apps: see the requirements.')],
   prod=('Productivity at the office', 'Ideal for anyone who works with photos, videos and documents and needs to keep it all organized: your files stay reachable from PC, tablet and smartphone, with no USB sticks or cables. DogNAS makes it easy, over your Wi-Fi.'),
   specs_h3='Specifications',
   specs=[('Protocol', 'SFTP over SSH-2'), ('Authentication', 'Username and password — one credential per device, revocable'),
          ('Storage', 'Internal memory, SD card, USB drive'), ('Clients', 'DogNAS Client, DogNAS Client Lite, FileZilla, WinSCP, Cyberduck, rclone, OpenSSH and scripts'),
          ('Requirements', 'Android 7.0 or newer, on the same network')],
   more_kicker='For everyone', more_h2='More room for your DogNAS', more_lead='Want more room? Plug in an external SSD, or even the hard drive you took out of your old laptop. Each drive is an independent storage: DogNAS does not combine several drives into one volume.',
   more_feats=[('External SSD', 'Plug in a USB SSD for room and speed to keep everything at home.'), ('Your old laptop’s hard drive', 'Put the drive you swapped out of your laptop in a USB enclosure and give it a new life as home storage.'), ('SD card or USB stick', 'The simplest way to add space to the phone that became a server.'), ('Several DogNAS at home', 'More than one Android in a drawer? Each can be a DogNAS; DogNAS Client shows them all in “My storages”.')],
   more_note='USB drives need a phone with USB OTG. Spinning hard drives may need more power than the phone provides — use a powered USB hub in that case. On the Free plan DogNAS manages up to 64 GB; with Pro, the whole drive. A single drive can fail: keep an independent copy of your important files.',
   tech_photo='The server Monitor: speed, connected clients and TCP sessions in real time.',
   more_photo='A server with an external drive in a USB dock, reached from the phone.',
   watch='Follow everything', cap1='Transfers and clients on the server', cap2='Transfer queue on your phone',
   plans='Free to start', planhead=('', 'Free', 'Pro'),
   rows=[('Storage', '64 GB', 'All of it'), ('Profiles', 'Home + 2', 'Unlimited'), ('Paired devices', '3', 'Unlimited'), ('Performance', 'Good', 'Maximum, optimized'), ('Client app transfers, with the app closed', 'Pause', 'Keep going'), ('After a reboot', 'Tap to start', 'Starts by itself')],
   plannote='DogNAS Pro: one-time purchase, no subscription. DogNAS Client and DogNAS Client Lite are always free.',
   offer_badge='Launch offer: 70% off', offer_note='Pro is 70% off at launch: you see the price in the DogNAS app, when you buy through Google Play.',
   apps='The apps', app1='The server: install it on the Android that will keep your files.', app2='The lightweight access app: install it on your phone to browse, upload and download.', app3='The full app to reach your files on Android: browse, upload, download and preview photos, videos and PDFs. iPhone coming soon.', privacy='Privacy policy'),
 'es': dict(title='DogNAS — Servidor NAS en Android, en casa', desc='Convierte un móvil, tableta o TV box Android en un servidor NAS por Wi-Fi: fotos, vídeos y documentos en casa. Sin nube, sin cuotas mensuales.',
   h1='¡Tu Android! Tu almacenamiento privado.', lead='Tu tableta, móvil o TV box Android compatible se convierte en un servidor NAS en tu casa: guarda y accede a fotos, vídeos y documentos por Wi-Fi. Sin nube, sin cuotas mensuales y sin comprar equipo.',
   points=['Usa un Android que ya tienes', 'Conecta otros móviles con un código QR', 'Empieza gratis, sin suscripción'], cta='Descargar DogNAS gratis',
   rating='5,0 en Google Play · más de 50 reseñas', rating_aria='Nota 5,0 de 5 en Google Play, más de 50 reseñas', cc_h='¿Ya tienes el servidor? Conecta tu celular', cc_p='¡Todo lo que necesitas para liberar espacio en tu celular en el día a día, aprovechando un Android viejo que ya tienes!', cc_pts=['Mira, envía y descarga archivos y carpetas por el Wi-Fi de casa', 'Escanea documentos a PDF directo a tu DogNAS', 'Backup automático de las fotos y carpetas del celular (Pro)'], cc_alt='Pantalla de inicio de DogNAS Client con el botón Escanear código QR', cc_btn='Descargar DogNAS Client', cc_lite='¿Prefieres algo más ligero? Usa Client Lite', micro='Android 7.0 o superior · móvil, tableta o TV box · misma red Wi-Fi. Consulta los requisitos.', sub='¿Ya tienes el servidor? Descarga DogNAS Client Lite', sub_client='¿Ya tienes el servidor? Descarga DogNAS Client', lite_alt='¿Prefieres algo más ligero? Usa Client Lite',
   important='Tus archivos se guardan en el almacenamiento configurado en tu dispositivo servidor. El acceso depende de la configuración de tu red y de las credenciales de DogNAS. Para archivos importantes, mantén una copia de respaldo independiente.', important_h='Importante', cookies='Preferencias de cookies',
   soon='Próximamente en Google Play', get_server='Descargar DogNAS (servidor)', get_lite='Descargar DogNAS Client Lite', alt1='Servidor DogNAS en línea', alt2='Archivos en DogNAS Client',
   who='¿Para quién es DogNAS?',
   ben_kicker='Beneficios', ben_h2='Los problemas que DogNAS resuelve', ben_lead='En casa, en la oficina en casa o en tu casa inteligente, DogNAS acaba con molestias diarias usando un Android que ya tienes.',
   ben=[('home', 'Uso doméstico', [
          ('El teléfono siempre lleno, sin espacio para fotos y videos.', 'Envía fotos y videos a DogNAS por Wi-Fi y libera espacio en el teléfono. Mantén también una copia independiente de lo importante.'),
          ('Una suscripción de nube que no deja de subir.', 'Usa el Android olvidado en un cajón: Gratis guarda hasta 64 GB y Pro es una compra única, sin suscripción.'),
          ('Fotos de la familia dispersas y guardadas en servidores ajenos.', 'Todo en un solo lugar, dentro de casa: un perfil y un PIN para cada persona, sin nube y sin cuenta.')]),
        ('briefcase', 'Oficina en casa', [
          ('Archivos de trabajo atrapados en memorias USB y en correos a ti mismo.', 'Ábrelos desde el PC, el Mac, la tablet o el teléfono por la red: FileZilla, WinSCP, Cyberduck o DogNAS Client.'),
          ('Un NAS tradicional es caro y difícil de configurar.', 'Instala una app, toca Iniciar y vincula con un código QR y un PIN. Sin tocar el router.'),
          ('Documentos de clientes en una nube pública.', 'Se quedan en tu red, cifrados en tránsito (SSH/SFTP), con una credencial por dispositivo que revocas cuando quieras.')]),
        ('smart-home', 'Casa inteligente', [
          ('Grabaciones de cámaras atadas a la nube de pago del fabricante.', 'Las cámaras y NVR que envían por SFTP graban directo en DogNAS, en tu red.'),
          ('Automatizaciones sin un lugar donde guardar archivos.', 'Home Assistant, Node-RED, rclone y scripts envían y buscan archivos por SFTP.'),
          ('Un servidor que se detiene cuando se va la luz.', 'El teléfono tiene su propia batería y, en Pro, DogNAS puede arrancar solo tras reiniciar (depende del dispositivo y de los permisos de Android).')])],
   aud=[('casa', 'Para tu casa', 'Tu Android viejo se convierte en el almacenamiento de la familia, por Wi-Fi. Sin complicaciones.', 'Ver cómo funciona'),
        ('tech', 'Para gente de tecnología', 'Un servidor SFTP en tu red: NAS en casa o en la oficina, casa inteligente e IoT.', 'Ver detalles técnicos')],
   home_kicker='Para tu casa', home_h2='Tu Android viejo como almacenamiento de casa, por Wi-Fi',
   home_lead='Ese teléfono olvidado en un cajón empieza a guardar las fotos, los videos y los documentos de todos. Los ves desde tu teléfono, en cualquier habitación, sin cables y sin pagar nube.',
   home_feats=[('¡Libera espacio en tu teléfono!', 'Usa DogNAS Client para enviar fotos y videos de tu teléfono a DogNAS, que los guarda en tu perfil. Antes de borrarlos del teléfono, comprueba que están en DogNAS y mantén una copia independiente de lo importante.'),
               ('Un espacio para cada persona', 'Cada perfil tiene su PIN y sus carpetas. Nadie ve los archivos de los demás.'),
               ('Fácil de conectar', 'Usa DogNAS Client para conectarte a tu servidor DogNAS: apunta la cámara al código QR, escribe el PIN y listo.'),
               ('Sin nube y sin cuotas', 'Tus archivos se guardan en el almacenamiento de tu Android DogNAS, accesibles por el Wi-Fi de tu casa. Sin cuenta, sin anuncios, sin cobros mensuales. Usa todo el espacio del dispositivo: 32, 64, 128, 256 GB y más (más de 64 GB con DogNAS Pro).')],
   how='Cómo funciona',
   steps=[('Enciende el servidor', 'Instala DogNAS en el Android que guardará los archivos — en el dispositivo, una tarjeta SD o un disco USB — y toca Iniciar.', 'server-status'),
          ('Conecta tu teléfono', 'Genera el código QR de un perfil y escanéalo con DogNAS Client (o el más ligero DogNAS Client Lite). Cada perfil tiene su PIN y su espacio.', 'server-qr'),
          ('Usa tus archivos', 'Navega, sube y descarga por el Wi-Fi de casa. PC y Mac se conectan por SFTP.', 'client-files')],
   tech_kicker='Para tecnología, casa inteligente y oficina', tech_h2='Un servidor NAS por SFTP en Android, en tu red',
   tech_lead='Un servidor NAS ligero para casa u oficina: cualquier dispositivo, script o automatización que hable SFTP envía y recoge archivos por Wi-Fi.',
   tech_feats=[('Servidor NAS en casa o en la oficina', 'Carpetas por perfil, accesibles desde PC, Mac y Linux con FileZilla, WinSCP, Cyberduck, rclone o el sftp de OpenSSH.'),
               ('Casa inteligente e IoT', 'Recibe archivos de cámaras y NVR que suben por SFTP, copias de seguridad de otros servidores y scripts de automatización (Home Assistant, Node-RED, cron).'),
               ('Cifrado en tránsito', 'SSH-2 con AES-GCM o ChaCha20, la clave del servidor fijada al vincular y una credencial por dispositivo, revocable en cualquier momento.'),
               ('Pensado para estar encendido', 'Guarda en la memoria interna, en una tarjeta SD o en un disco o pendrive USB. Con Pro puede arrancar solo tras reiniciar. Algunos fabricantes limitan las apps en segundo plano: consulta los requisitos.')],
   prod=('Productividad en la oficina', 'Ideal para quien trabaja con fotos, videos y documentos y necesita organizarlo todo: los archivos quedan accesibles desde el PC, la tableta y el smartphone, sin pendrives ni cables. DogNAS es toda la facilidad por tu Wi-Fi.'),
   specs_h3='Especificaciones',
   specs=[('Protocolo', 'SFTP sobre SSH-2'), ('Autenticación', 'Usuario y contraseña — una credencial por dispositivo, revocable'),
          ('Almacenamiento', 'Memoria interna, tarjeta SD, disco o pendrive USB'), ('Clientes', 'DogNAS Client, DogNAS Client Lite, FileZilla, WinSCP, Cyberduck, rclone, OpenSSH y scripts'),
          ('Requisitos', 'Android 7.0 o más reciente, en la misma red')],
   more_kicker='Para todos', more_h2='Más espacio para tu DogNAS', more_lead='¿Quieres más espacio? Conecta un SSD externo o incluso el disco duro que sacaste de tu portátil viejo. Cada disco es un almacenamiento independiente: DogNAS no junta varios discos en un solo volumen.',
   more_feats=[('SSD externo', 'Conecta un SSD USB y gana espacio y velocidad para guardar todo lo de casa.'), ('El disco del portátil viejo', 'Pon el disco que cambiaste del portátil en una carcasa USB y dale una nueva vida como almacenamiento de casa.'), ('Tarjeta SD o pendrive', 'La forma más sencilla de ampliar el espacio del teléfono que se convirtió en servidor.'), ('Varios DogNAS en casa', '¿Tienes más de un Android olvidado? Cada uno puede ser un DogNAS; DogNAS Client los muestra todos en “Mis almacenamientos”.')],
   more_note='Los discos USB necesitan un teléfono con USB OTG. Los discos mecánicos pueden pedir más energía de la que da el teléfono: en ese caso, usa un hub USB con alimentación. En el plan Gratis, DogNAS gestiona hasta 64 GB; con Pro, el disco entero. Un solo disco puede fallar: mantén una copia independiente de tus archivos importantes.',
   tech_photo='El Monitor del servidor: velocidad, clientes conectados y sesiones TCP en tiempo real.',
   more_photo='Un servidor con un disco externo en un dock USB, al que se accede desde el teléfono.',
   watch='Sigue todo', cap1='Transferencias y clientes en el servidor', cap2='Cola de transferencias en el teléfono',
   plans='Gratis para empezar', planhead=('', 'Gratis', 'Pro'),
   rows=[('Almacenamiento', '64 GB', 'Todo el dispositivo'), ('Perfiles', 'Casa + 2', 'Ilimitados'), ('Dispositivos vinculados', '3', 'Ilimitados'), ('Rendimiento', 'Bueno', 'Máximo optimizado'), ('Transferencias de la app cliente, con la app cerrada', 'Se pausan', 'Continúan'), ('Tras reiniciar', 'Toca para iniciar', 'Se inicia solo')],
   plannote='DogNAS Pro: compra única, sin suscripción. DogNAS Client y DogNAS Client Lite son siempre gratis.',
   offer_badge='Lanzamiento: 70 % de descuento', offer_note='Pro tiene un 70 % de descuento de lanzamiento: el precio aparece en la app DogNAS, al comprar en Google Play.',
   apps='Las apps', app1='El servidor: instálalo en el Android que guardará los archivos.', app2='La versión ligera de la app de acceso: instálala en tu teléfono para ver, subir y descargar archivos.', app3='La app completa para acceder a tus archivos en Android: navega, sube, descarga y previsualiza fotos, vídeos y PDF. iPhone próximamente.', privacy='Política de privacidad'),
}
# Real photos from tools/build_photos.py (900 px wide WebP); sizes keep the layout from jumping.
PHOTO_H = {'always-on': 1129, 'usb-drive': 1347}
def photo(base, name, cap): return f'<figure class="real"><img src="{base}assets/photos/{name}.webp" srcset="{base}assets/photos/{name}-450.webp 450w, {base}assets/photos/{name}.webp 900w" sizes="(max-width: 700px) calc(100vw - 32px), 400px" alt="{html.escape(cap)}" width="900" height="{PHOTO_H[name]}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def benefits(groups): return '<div class="benefits">' + ''.join(
    f'<div class="bcard">{icon(k)}<h3>{h}</h3><ul>' + ''.join(f'<li><span class="pain">{a}</span><span class="fix">{b}</span></li>' for a, b in items) + '</ul></div>'
    for k, h, items in groups) + '</div>'
def phone(src, alt, eager=False):
    # width variants from tools/optimize_images.py: the phone frame is <= ~230 css px wide
    stem = src[:-5]
    return f'<div class="phone"><img src="{src}" srcset="{stem}-300.webp 300w, {stem}-460.webp 460w, {src} 540w" sizes="230px" alt="{html.escape(alt)}" width="540" height="1080" {"fetchpriority=high" if eager else "loading=lazy"}></div>'
PRIV_ICONS = ['no-cloud', 'shield', 'people', 'qr']
HOME_ICONS = ['phone-free', 'people', 'qr', 'no-cloud']
MORE_ICONS = ['ssd', 'hdd', 'sd', 'devices']
TECH_ICONS = ['server', 'smart-home', 'shield', 'power']
def cards(items, keys): return '<div class="grid feats">' + ''.join(f'<div class="card">{icon(k)}<h3>{h}</h3><p>{p}</p></div>' for k, (h, p) in zip(keys, items)) + '</div>'
for L, t in T.items():
    t = {**t, **NEW[L]}
    base = '' if L == 'en' else '../'
    sh = f'{base}assets/shots/{L}/'
    nav = blog_nav(L, base, 'home') + ''.join(f'<a data-ev="lang_switch" data-loc="{l}" href="{base}{LANGS[l][1]}"{" class=on" if l == L else ""}>{NAMES[l]}</a>' for l in LANGS)
    jsonld = seo.ld([seo.ORG, seo.website(L, LANGS[L][1])] + seo.webpage(L, LANGS[L][1], t['title'], t['desc']) + [
        seo.app('DogNAS', {'pt': 'Servidor de arquivos para Android: transforma um Android compatível em armazenamento particular na rede Wi-Fi, com SFTP.', 'en': 'File server for Android: turns a compatible Android into private storage on your Wi-Fi network, with SFTP.', 'es': 'Servidor de archivos para Android: convierte un Android compatible en almacenamiento privado en tu red Wi-Fi, con SFTP.'}[L], seo.PLAY_SERVER, L, app_id='#app-server'),
        seo.app('DogNAS Client', {'pt': 'App gratuito para Android que acessa os arquivos do seu DogNAS pelo Wi-Fi de casa.', 'en': 'Free Android app that reaches your DogNAS files over your home Wi-Fi.', 'es': 'App gratuita para Android que accede a los archivos de tu DogNAS por el Wi-Fi de casa.'}[L], CLIENT_PLAY, L, app_id='#app-client'),
        seo.app('DogNAS Client Lite', {'pt': 'App leve e gratuito para Android que acessa os arquivos do seu DogNAS pelo Wi-Fi de casa.', 'en': 'Lightweight, free Android app that reaches your DogNAS files over your home Wi-Fi.', 'es': 'App ligera y gratuita para Android que accede a los archivos de tu DogNAS por el Wi-Fi de casa.'}[L], seo.PLAY_LITE, L, app_id='#app-lite')])
    faq_ld = seo.ld([seo.faq(t['faq'])])
    points = ''.join(f'<li>{x}</li>' for x in t['points'])
    # Client CTA under "How it works" (moved from the hero 2026-12): step 2 is where the phone needs the app. Same A/B as the hero
    # (html[data-pv]: button A, official badge B); no rating line here, the rating is the server's.
    if CLIENT_PLAY:
        f, alt_b = BADGE[L]
        pts = ''.join(f'<li>{x}</li>' for x in t['cc_pts'])
        client_block = (f'<div class="client-cta"><div class="cc-text"><h3>{t["cc_h"]}</h3><p>{t["cc_p"]}</p><ul>{pts}</ul>'
                        f'<div class="cta"><a class="btn primary pv-a" data-ev="client_store_click" data-loc="how_client" href="{client_play("how_client")}" rel="noopener">{t["cc_btn"]}</a>'
                        f'<a class="pv-b" data-ev="client_store_click" data-loc="how_client_b" href="{client_play("how_client_b")}" rel="noopener"><img src="{base}assets/badges/{f}.png" alt="{alt_b}" width="168" height="65"></a></div>'
                        f'<a class="lite" data-ev="lite_store_click" data-loc="how_lite" href="{play("lite", "how_lite")}" rel="noopener">{t["cc_lite"]}</a></div>'
                        f'{phone(sh + "client-home.webp", t["cc_alt"])}</div>')
    else:
        client_block = ''
    aud = ''.join(f'<a class="aud aud-{k}" href="#{k}">{icon("home" if k == "casa" else "terminal")}<h3>{h}</h3><p>{p}</p><span>{more} →</span></a>' for k, h, p, more in t['aud'])
    def band(i, loc):
        h, btn = t['bands'][i]
        return f'<div class="cta-band"><p>{h}</p><a class="btn primary" data-ev="server_store_click" data-loc="{loc}" href="{play("server", loc)}" rel="noopener">{btn}</a></div>'
    offer = f'<span class="offer">{t["offer_badge"]}</span>' if PRO_LAUNCH_OFFER else ''
    goals = ''.join(f'<div class="goal goal-{i}"><span class="tag">{n}</span>{offer if i == 1 else ""}<h3>{tag}</h3><p>{txt}</p></div>' for i, (n, tag, txt) in enumerate(t['goals']))
    req = ''.join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t['req'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}{blog_faq_link(L, base, i)}</p></details>' for i, (q, a) in enumerate(t['faq']))
    trust = ''.join(f'<a class="btn{" primary" if i == 0 else ""}" data-ev="support_click" data-loc="support_{i}" href="{u.format(EMAIL=EMAIL, base=base)}">{n}</a>' for i, (n, u) in enumerate(t['trust_links']))
    steps = ''.join(f'<div class="step"><div class="num">{i}</div><h3>{h}</h3><p>{p}</p>{phone(sh + img + ".webp", h)}</div>' for i, (h, p, img) in enumerate(t['steps'], 1))
    specs = ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in t['specs'])
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in t['rows'])
    head = ''.join(f'<th scope="col">{h}</th>' if h else '<td></td>' for h in t['planhead'])
    page = f'''<!doctype html>
<html lang="{LANGS[L][0]}">
<head>
<meta charset="utf-8">
{PV_SCRIPT}
{GA_TAG}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t['title'])}</title>
<meta name="description" content="{html.escape(t['desc'])}">
{seo.meta(L, LANGS[L][1], t['title'], t['desc'], {l: LANGS[l][1] for l in LANGS})}{jsonld}{faq_ld}<link rel="icon" type="image/png" href="{base}assets/icon-96.png">
{CSS_INLINE}
</head>
<body><div class="wrap">
<header class="top"><a class="brand" href="{base}{LANGS[L][1]}"><img src="{base}assets/icon-80.webp" alt="" width="36" height="36"><span>Dog<b>NAS</b></span></a><nav class="lang">{nav}</nav></header>
<div class="hero-grid">
<section class="hero"><img class="logo" src="{base}assets/icon-240.webp" alt="DogNAS" width="120" height="120"><h1>{t['h1']}</h1><p>{t['lead']}</p>
<ul class="points">{points}</ul>
<div class="cta"><a class="btn primary pv-a" data-ev="server_store_click" data-loc="hero_primary" href="{play('server', 'hero_primary')}" rel="noopener">{t['cta']}</a>{play_badge(L, base, 'hero_primary')}</div>
<p class="rating pv-bn" role="img" aria-label="{t['rating_aria']}"><span aria-hidden="true">★★★★★</span> {t['rating']}</p>
<p class="micro"><a data-ev="requirements_click" href="#requisitos">{t['micro']}</a></p></section>
<div class="phones">{phone(sh + 'server-status.webp', t['alt1'], True)}{phone(sh + 'client-files.webp', t['alt2'], True)}</div>
</div>
<section id="como-funciona" class="audience">
<h2>{t['how_h2']}</h2><p class="lead">{t['how_lead']}</p>
<div class="steps">{steps}</div>
{client_block}
<p class="note"><a href="#tech">{t['adv_link']}</a></p>
{band(0, 'mid_how')}
</section>
<section id="beneficios" class="audience benefits-sec">
<p class="kicker">{t['ben_kicker']}</p><h2>{t['ben_h2']}</h2><p class="lead">{t['ben_lead']}</p>
{benefits(t['ben'])}
</section>
<section id="casa" class="audience">
<p class="kicker">{t['home_kicker']}</p><h2>{t['home_h2']}</h2><p class="lead">{t['home_lead']}</p>
{cards(t['home_feats'], HOME_ICONS)}
</section>
{nas_section(L, base)}
<h2>{t['watch']}</h2>
<div class="twoup"><figure>{phone(sh + 'server-monitor.webp', t['cap1'])}<figcaption>{t['cap1']}</figcaption></figure><figure>{phone(sh + 'client-transfers.webp', t['cap2'])}<figcaption>{t['cap2']}</figcaption></figure></div>
<section id="privacidade" class="audience">
<p class="kicker">{t['priv_kicker']}</p><h2>{t['priv_h2']}</h2><p class="lead">{t['priv_lead']}</p>
{cards(t['priv'], PRIV_ICONS)}
<p class="note backup">{t['important']}</p>
</section>
<section id="planos" class="audience">
<h2>{t['plans_h2']}</h2>
<div class="goals">{goals}</div>
<div class="table-wrap"><table class="plans"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">{t['plannote']}{' ' + t['offer_note'] if PRO_LAUNCH_OFFER else ''}</p>
{band(1, 'mid_plans')}
</section>
<section id="tech" class="audience tech">
<p class="kicker">{t['tech_kicker']}</p><h2>{t['tech_h2']}</h2><p class="lead">{t['tech_lead']}</p>
<div class="split">{photo(base, 'always-on', t['tech_photo'])}{cards(t['tech_feats'], TECH_ICONS)}</div>
<div class="card wide">{icon('briefcase')}<h3>{t['prod'][0]}</h3><p>{t['prod'][1]}</p></div>
<h3 class="sub">{t['specs_h3']}</h3>
<div class="table-wrap"><table class="plans specs"><tbody>{specs}</tbody></table></div>
</section>
<section id="mais" class="audience more">
<p class="kicker">{t['more_kicker']}</p><h2>{t['more_h2']}</h2><p class="lead">{t['more_lead']}</p>
<div class="split">{photo(base, 'usb-drive', t['more_photo'])}{cards(t['more_feats'], MORE_ICONS)}</div>
<p class="note">{t['more_note']}</p>
</section>
<section id="requisitos" class="audience">
<p class="kicker">{t['req_kicker']}</p><h2>{t['req_h2']}</h2>
<div class="grid feats">{req}</div>
<h3 class="sub" id="faq">{t['faq_h2']}</h3>
<div class="faq">{faq}</div>
{band(2, 'mid_faq')}
</section>
{blog_teasers(L, base)}
<section id="suporte" class="audience">
<h2>{t['trust_h2']}</h2><p class="lead">{t['trust_lead']}</p>
<div class="cta">{trust}</div>
</section>
<h2>{t['apps']}</h2>
<div class="grid apps"><a class="card" data-ev="server_store_click" data-loc="apps_server" href="{play('server', 'apps_card')}" rel="noopener"><img src="{base}assets/icon-128.webp" alt="" width="64" height="64" loading="lazy"><div><h3>DogNAS</h3><p>{t['app1']}</p></div></a><a class="card" data-ev="client_store_click" data-loc="apps_client" href="{client_play('apps_card') if CLIENT_PLAY else base + LANGS[L][1] + 'client/'}" rel="noopener"><img src="{base}assets/icon-128.webp" alt="" width="64" height="64" loading="lazy"><div><h3>DogNAS Client</h3><p>{t['app3']}</p></div></a><a class="card" data-ev="lite_store_click" data-loc="apps_lite" href="{play('lite', 'apps_card')}" rel="noopener"><img src="{base}assets/icon-lite-128.webp" alt="" width="64" height="64" loading="lazy"><div><h3>DogNAS Client Lite</h3><p>{t['app2']}</p></div></a></div>
<section class="final"><h2>{t['final_h2']}</h2><p>{t['final_lead']}</p>
<div class="cta"><a class="btn primary pv-a" data-ev="server_store_click" data-loc="final" href="{play('server', 'final_cta')}" rel="noopener">{t['cta']}</a>{play_badge(L, base, 'final')}</div>
<p class="micro"><a data-ev="requirements_click" href="#requisitos">{t['micro']}</a></p></section>
<footer><span>© 2026 DogNAS · {TM_NOTE[L]}</span><span>{blog_link(L, base)}<a href="{base}privacy/#{L}">{t['privacy']}</a> · {seo.terms_link(L, base)}<a href="#" data-cookie-prefs>{t['cookies']}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span></footer>
</div>
<div class="float-cta" hidden><a class="btn primary pv-a" data-ev="server_store_click" data-loc="float" href="{play('server', 'float_cta')}" rel="noopener">{t['cta']}</a>{play_badge(L, base, 'float')}</div>
<script>
// Floating CTA: shown only after the hero button scrolled away, kept above the cookie banner (--dn-h) instead of hiding, and hidden
// while an in-page CTA (bands / final) is on screen so it never stacks with them.
(function () {{
  var f = document.querySelector('.float-cta'), hero = document.querySelector('.hero .cta'); if (!f || !hero || !('IntersectionObserver' in window)) return;
  var heroPast = false, busy = 0;
  function update() {{ f.hidden = !(heroPast && !busy); }}
  new IntersectionObserver(function (e) {{ heroPast = !e[0].isIntersecting && e[0].boundingClientRect.top < 0; update(); }}).observe(hero);
  var io = new IntersectionObserver(function (es) {{ es.forEach(function (x) {{ busy += x.isIntersecting ? 1 : -1; }}); busy = Math.max(0, busy); update(); }});
  document.querySelectorAll('.cta-band, .final').forEach(function (n) {{ io.observe(n); }});
  new MutationObserver(update).observe(document.body, {{childList: true}});
}})();
</script>
</body></html>
'''
    out = os.path.join(ROOT, 'index.html' if L == 'en' else f'{L}/index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(page)
print('ok')
