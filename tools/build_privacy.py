"""Privacy page (PT, EN, ES in one page at /privacy/). Run: python3 tools/build_privacy.py"""
import os, html, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL = 'me.pauloleite.dev@gmail.com'
import seo
from build_home import GA_TAG, CSS_INLINE, blog_link, blog_nav  # shared: consent banner + GA4 loaded only after acceptance
# Cache busting (2026-10-16): Pages caches files for 10 min; a new page with a cached old
# stylesheet broke the layout. The CSS URL changes whenever its content does.
CSS_V = hashlib.sha1(open(os.path.join(ROOT, 'assets/style.css'), 'rb').read()).hexdigest()[:8]
LANGS = {'en': ('en', '/', 'English'), 'pt': ('pt-BR', '/pt/', 'Português'), 'es': ('es', '/es/', 'Español')}

def page(lang, title, desc, body, base):
    nav = blog_nav(lang, base, 'privacy') + ''.join(f'<a href="{base}{LANGS[l][1].lstrip("/")}"{" class=on" if l == lang else ""}>{LANGS[l][2]}</a>' for l in LANGS)
    priv = {'pt': 'Política de privacidade', 'en': 'Privacy policy', 'es': 'Política de privacidad'}[lang]
    return f'''<!doctype html>
<html lang="{LANGS[lang][0]}">
<head>
<meta charset="utf-8">
{GA_TAG}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{seo.meta(lang, 'privacy/', title, desc, None)}<link rel="icon" type="image/png" href="{base}assets/icon-96.png">
{CSS_INLINE}
</head>
<body><div class="wrap">
<header class="top"><a class="brand" href="{base}{LANGS[lang][1].lstrip("/")}"><img src="{base}assets/icon-80.webp" alt="" width="36" height="36"><span>Dog<b>NAS</b></span></a><nav class="lang">{nav}</nav></header>
{body}
<footer><span>© 2026 DogNAS</span><span>{blog_link(lang, base)}<a href="{base}privacy/#{lang}">{priv}</a> · {seo.terms_link(lang, base)}<a href="#" data-cookie-prefs>Cookies</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span></footer>
</div></body></html>
'''

HOME = {
 'pt': ('DogNAS — Seus arquivos em casa', 'Transforme um Android num armazenamento particular na sua rede Wi-Fi, sem nuvem.',
        'Seus arquivos em casa.', 'O DogNAS transforma um Android que você já tem num armazenamento particular para a sua casa: seus arquivos ficam com você, na sua rede Wi-Fi, sem nuvem e sem mensalidade.',
        [('Sem nuvem', 'Os arquivos trafegam só entre os seus aparelhos, na sua rede, com conexão cifrada.'),
         ('Perfis para a família', 'Cada perfil tem seu próprio espaço e seu PIN.'),
         ('Conecte em segundos', 'Celulares com QR Code pelo DogNAS Client Lite; PCs e Macs por SFTP.'),
         ('Grátis para começar', '64 GB grátis. O DogNAS Pro libera tudo, com compra única.')],
        'Dois apps', [('DogNAS', 'O servidor: instale no Android que vai guardar os arquivos.'), ('DogNAS Client Lite', 'O app de acesso: instale no celular para ver, enviar e baixar os arquivos.')]),
 'en': ('DogNAS — Your files at home', 'Turn an Android into private storage on your Wi-Fi, with no cloud.',
        'Your files at home.', 'DogNAS turns an Android you already own into private storage for your home: your files stay with you, on your Wi-Fi, with no cloud and no monthly fee.',
        [('No cloud', 'Files travel only between your own devices, on your network, encrypted.'),
         ('Profiles for the family', 'Each profile has its own space and its own PIN.'),
         ('Connect in seconds', 'Phones with a QR Code through DogNAS Client Lite; PCs and Macs via SFTP.'),
         ('Free to start', '64 GB free. DogNAS Pro unlocks everything, as a one-time purchase.')],
        'Two apps', [('DogNAS', 'The server: install it on the Android that will keep your files.'), ('DogNAS Client Lite', 'The access app: install it on your phone to browse, upload and download.')]),
 'es': ('DogNAS — Tus archivos en casa', 'Convierte un Android en un almacenamiento privado en tu Wi-Fi, sin nube.',
        'Tus archivos en casa.', 'DogNAS convierte un Android que ya tienes en un almacenamiento privado para tu casa: tus archivos se quedan contigo, en tu Wi-Fi, sin nube y sin cuotas mensuales.',
        [('Sin nube', 'Los archivos viajan solo entre tus dispositivos, en tu red, cifrados.'),
         ('Perfiles para la familia', 'Cada perfil tiene su propio espacio y su PIN.'),
         ('Conecta en segundos', 'Teléfonos con código QR mediante DogNAS Client Lite; PC y Mac por SFTP.'),
         ('Gratis para empezar', '64 GB gratis. DogNAS Pro lo libera todo, con compra única.')],
        'Dos apps', [('DogNAS', 'El servidor: instálalo en el Android que guardará los archivos.'), ('DogNAS Client Lite', 'La app de acceso: instálala en tu teléfono para ver, subir y descargar archivos.')]),
}
POLICY = {
'pt': ('Política de privacidade', 'Última atualização: 21 de outubro de 2026', '''
<p>Esta política vale para os três apps: <b>DogNAS</b> (o servidor, <code>com.dognas.server</code>), <b>DogNAS Client Lite</b> (o app de acesso para Android, <code>com.dognas.client.lite</code>) e <b>DogNAS Client</b> (o app de acesso completo, para Android e iOS, <code>com.dognas.client</code>).</p>
<h3>Resumo</h3><ul>
<li>Seus arquivos ficam <b>nos seus aparelhos</b>. Não existe servidor ou nuvem do DogNAS.</li>
<li>Os apps <b>não coletam, não enviam e não vendem</b> dados pessoais. Não há anúncios, contas, analytics nem SDKs de terceiros que coletem dados.</li>
<li>Toda transferência acontece <b>na sua rede local</b>, entre os seus aparelhos, cifrada (SSH/SFTP).</li></ul>
<h3>O que fica guardado, e onde</h3><p>Tudo abaixo fica <b>somente no aparelho</b> onde o app está instalado.</p>
<p><b>DogNAS (servidor)</b></p><ul>
<li>Os arquivos que você e seus dispositivos guardam na pasta escolhida (armazenamento interno, cartão SD ou HD USB).</li>
<li>Nomes dos perfis, PINs dos perfis e senhas dos dispositivos pareados — PINs e senhas apenas como <i>hash</i> (não é possível recuperá-los a partir do que fica salvo).</li>
<li>Nome informado por cada dispositivo pareado, data do pareamento e da última conexão, e um registro técnico de criação/remoção de credenciais (só os nomes de usuário internos), para você ver e revogar o acesso de cada dispositivo.</li>
<li>Estatísticas de uso do próprio servidor (velocidade, espaço, clientes conectados), mostradas na tela e não enviadas a lugar nenhum.</li>
<li>O seu plano (Grátis ou Pro) e se o Pro veio de uma compra no Google Play, para restaurá-lo e para voltar ao Grátis em caso de reembolso.</li></ul>
<p><b>DogNAS Client Lite (app de acesso)</b></p><ul>
<li>A lista dos DogNAS pareados (nome, endereço na rede local, porta, nome de usuário).</li>
<li>A senha de cada pareamento e a impressão digital da chave do servidor, <b>cifradas</b> com o Android Keystore, e o <i>hash</i> do PIN de cada perfil.</li>
<li>A fila de transferências e suas preferências.</li></ul>
<p><b>DogNAS Client (app de acesso completo)</b></p><ul>
<li>A lista dos DogNAS pareados (nome do servidor e do perfil, endereço na rede local, porta, nome de usuário) e o perfil escolhido.</li>
<li>A senha de cada pareamento e a impressão digital da chave do servidor, <b>cifradas</b> pelo Android Keystore ou pelo Keychain do iOS, e o <i>hash</i> do PIN de cada perfil.</li>
<li>A fila de transferências (nomes e caminhos dos arquivos, andamento) e o banco de dados local que a guarda.</li>
<li>O nome do seu aparelho (o modelo, no Android; o nome do aparelho, no iOS), informado <b>somente ao seu próprio DogNAS</b> ao conectar, para ele mostrar qual aparelho está conectado.</li></ul>
<h3>Permissões e para que servem</h3><ul>
<li><b>Câmera</b> (DogNAS Client Lite e DogNAS Client): só para ler o QR Code de pareamento. As imagens são processadas no aparelho e não são guardadas nem enviadas.</li>
<li><b>Acesso a arquivos / armazenamento</b> (DogNAS): guardar e ler os arquivos na pasta que você escolher. O acesso a todos os arquivos é opcional e serve para gravar direto na pasta, mais rápido; o app só usa a pasta DogNAS.</li>
<li><b>Rede e Wi-Fi</b>: comunicação entre seus aparelhos na rede local e descoberta do servidor na mesma rede.</li>
<li><b>Fotos e vídeos</b> (DogNAS Client): listar e ler as fotos e vídeos que você escolhe enviar ao seu DogNAS e, se você ligar a cópia automática (Pro), os que ela cobre. Os arquivos vão só para o seu DogNAS; o app não os envia a nenhum outro lugar.</li>
<li><b>Armazenamento</b> (DogNAS Client, Android 9 ou anterior): gravar na pasta Downloads os arquivos que você baixa do DogNAS. Em versões mais novas do Android não é necessária.</li>
<li><b>Rede local</b> (DogNAS Client, iOS): o iOS pede a sua permissão para o app encontrar e conectar ao seu DogNAS no Wi-Fi de casa.</li>
<li><b>Notificações e serviço em primeiro plano</b>: no DogNAS, manter a conexão com os seus aparelhos pareados enquanto o servidor está ligado (dispositivo conectado), com uma notificação fixa e o botão Parar; no DogNAS Client Lite, manter as transferências em andamento (sincronização de dados) e mostrar o progresso.</li>
<li><b>Iniciar após reiniciar</b> (DogNAS): ligar o servidor sozinho, se você ativar a opção.</li>
<li>No DogNAS Client (Android), o mesmo serviço em primeiro plano e a notificação mantêm as transferências em andamento.</li></ul>
<h3>Serviços do Google e da Apple</h3><ul>
<li><b>Compras</b> (DogNAS Pro): são processadas pelo Google Play. O app só recebe a confirmação de que a compra existe; dados de pagamento ficam com o Google, conforme a <a href="https://policies.google.com/privacy">política de privacidade do Google</a>.</li>
<li><b>Estabilidade</b>: o Google Play pode coletar relatórios de falhas e de desempenho do Android (Android Vitals), conforme as configurações de "uso e diagnóstico" do seu aparelho. Os apps não incluem nenhuma ferramenta própria de telemetria.</li>
<li><b>Estabilidade no iOS</b>: a Apple pode fornecer ao desenvolvedor relatórios de falhas se você permitir compartilhar dados de análise do aparelho. O DogNAS Client não inclui telemetria própria.</li></ul>
<h3>Seus controles</h3><ul>
<li>Revogue o acesso de um dispositivo no DogNAS (Perfis → Dispositivos autorizados) ou remova um DogNAS no DogNAS Client Lite ou no DogNAS Client (pede o PIN do perfil).</li>
<li>Desinstalar um app apaga os dados dele no aparelho. Os seus arquivos na pasta DogNAS <b>não</b> são apagados — eles são seus.</li></ul>
<h3>Este site (dognas.app)</h3><p>O site usa o <b>Google Analytics</b>, <b>somente depois que você aceita</b> no aviso de cookies, para contar visitas e entender quais páginas e botões (como os de download) ajudam as pessoas (páginas vistas, cliques, país aproximado, tipo de aparelho e navegador). Nos <b>artigos do blog</b> (e só neles) o site também mostra <b>um anúncio do Google AdSense</b>, que só é carregado se você aceitar: o Google pode usar cookies e identificadores para exibir e medir anúncios, conforme as <a href="https://policies.google.com/technologies/ads">regras de publicidade do Google</a>. O site também usa o <b>GoatCounter</b>, um contador de visitas <b>sem cookies</b> e sem dados pessoais, que registra de forma agregada as páginas abertas, o site de origem, o país aproximado, o tipo de aparelho e o navegador, os cliques nos botões de download da loja e a escolha feita no aviso de cookies (aceitar ou recusar), inclusive de quem recusa os cookies (<a href="https://www.goatcounter.com/">goatcounter.com</a>). Os apps não têm anúncios. Você pode recusar ou mudar a escolha em “Preferências de cookies”, no rodapé. Isso vale só para o site — os apps não usam o Google Analytics nem enviam dados. Saiba mais na <a href="https://policies.google.com/technologies/partner-sites">página do Google sobre dados de sites parceiros</a>.</p>
<h3>Crianças</h3><p>Os apps não são direcionados a crianças e não coletam dados de ninguém.</p>
<h3>Mudanças e contato</h3><p>Se esta política mudar, a nova versão será publicada neste mesmo endereço, com a data acima atualizada. Dúvidas: <a href="mailto:EMAIL">EMAIL</a>.</p>'''),
'en': ('Privacy policy', 'Last updated: October 21, 2026', '''
<p>Applies to the three apps: <b>DogNAS</b> (the server, <code>com.dognas.server</code>), <b>DogNAS Client Lite</b> (the access app for Android, <code>com.dognas.client.lite</code>) and <b>DogNAS Client</b> (the full access app, for Android and iOS, <code>com.dognas.client</code>).</p>
<h3>Summary</h3><ul>
<li>Your files stay <b>on your own devices</b>. There is no DogNAS server or cloud.</li>
<li>The apps <b>do not collect, send or sell</b> personal data. No ads, accounts, analytics or third-party data-collecting SDKs.</li>
<li>Transfers happen <b>on your local network</b>, between your devices, encrypted (SSH/SFTP).</li></ul>
<h3>What is stored, and where</h3><p>Everything below stays <b>only on the device</b> where the app is installed.</p>
<p><b>DogNAS (server)</b></p><ul>
<li>The files you and your devices keep in the folder you pick (internal storage, SD card or USB drive).</li>
<li>Profile names, profile PINs and paired-device passwords — PINs and passwords as <i>hashes</i> only (they can't be recovered from what is stored).</li>
<li>The name each paired device reports, its pairing and last-connection dates, and a technical log of credential creation/removal (internal user names only), so you can see and revoke each device's access.</li>
<li>The server's own usage statistics (speed, space, connected clients), shown on screen and sent nowhere.</li>
<li>Your plan (Free or Pro) and whether Pro came from a Google Play purchase, to restore it and to go back to Free after a refund.</li></ul>
<p><b>DogNAS Client Lite (access app)</b></p><ul>
<li>The list of paired DogNAS (name, local network address, port, user name).</li>
<li>Each pairing's password and the server key fingerprint, <b>encrypted</b> with the Android Keystore, and each profile PIN's <i>hash</i>.</li>
<li>The transfer queue and your settings.</li></ul>
<p><b>DogNAS Client (full access app)</b></p><ul>
<li>The list of paired DogNAS (server and profile names, local network address, port, user name) and the selected profile.</li>
<li>Each pairing's password and the server key fingerprint, <b>encrypted</b> by the Android Keystore or the iOS Keychain, and each profile PIN's <i>hash</i>.</li>
<li>The transfer queue (file names and paths, progress) and the local database that holds it.</li>
<li>Your device's name (the model on Android; the device name on iOS), told <b>only to your own DogNAS</b> when connecting, so it can show which device is connected.</li></ul>
<h3>Permissions and what they are for</h3><ul>
<li><b>Camera</b> (DogNAS Client Lite and DogNAS Client): only to read the pairing QR Code. Frames are processed on the device, never stored or sent.</li>
<li><b>Files / storage</b> (DogNAS): keep and read files in the folder you pick. All Files Access is optional and only used to write directly to the folder, faster; the app only uses the DogNAS folder.</li>
<li><b>Network and Wi-Fi</b>: communication between your devices on the local network and finding the server on the same network.</li>
<li><b>Photos and videos</b> (DogNAS Client): list and read the photos and videos you choose to send to your DogNAS and, if you turn on the automatic copy (Pro), the ones it covers. The files go only to your DogNAS; the app does not send them anywhere else.</li>
<li><b>Storage</b> (DogNAS Client, Android 9 or earlier): write the files you download from your DogNAS to the Downloads folder. Not needed on newer Android versions.</li>
<li><b>Local network</b> (DogNAS Client, iOS): iOS asks for your permission for the app to find and connect to your DogNAS on your home Wi-Fi.</li>
<li><b>Notifications and foreground service</b>: in DogNAS, keep the connection to your paired devices while the server is on (connected device), with a persistent notification and a Stop button; in DogNAS Client Lite, keep transfers running (data sync) and show progress.</li>
<li><b>Start after reboot</b> (DogNAS): start the server by itself, if you turn it on.</li>
<li>In DogNAS Client (Android), the same foreground service and notification keep transfers running.</li></ul>
<h3>Google and Apple services</h3><ul>
<li><b>Purchases</b> (DogNAS Pro) are processed by Google Play. The app only receives the confirmation that a purchase exists; payment data stays with Google, under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.</li>
<li><b>Stability</b>: Google Play may collect Android crash and performance reports (Android Vitals) according to your device's usage &amp; diagnostics settings. The apps include no telemetry of their own.</li>
<li><b>Stability on iOS</b>: Apple may provide the developer with crash reports if you allow sharing device analytics. DogNAS Client includes no telemetry of its own.</li></ul>
<h3>Your controls</h3><ul>
<li>Revoke a device in DogNAS (Profiles → Authorized devices) or remove a DogNAS in DogNAS Client Lite or DogNAS Client (asks for the profile PIN).</li>
<li>Uninstalling an app deletes its data on the device. Your files in the DogNAS folder are <b>not</b> deleted — they are yours.</li></ul>
<h3>This website (dognas.app)</h3><p>The website uses <b>Google Analytics</b>, <b>only after you accept</b> in the cookie notice, to count visits and see which pages and buttons (such as the download ones) help people (page views, clicks, approximate country, device type and browser). On <b>blog articles</b> (and only there) the website also shows <b>one Google AdSense ad</b>, loaded only if you accept: Google may use cookies and identifiers to serve and measure ads, as described in <a href="https://policies.google.com/technologies/ads">Google’s advertising policies</a>. The website also uses <b>GoatCounter</b>, a <b>cookieless</b> visit counter with no personal data, which records in aggregate the pages opened, the referring site, approximate country, device type and browser, clicks on the store download buttons and the choice made in the cookie notice (accept or decline), including for visitors who decline cookies (<a href="https://www.goatcounter.com/">goatcounter.com</a>). The apps have no ads. You can decline or change your choice under “Cookie preferences” in the footer. This applies to the website only — the apps don't use Google Analytics and send no data. Learn more on <a href="https://policies.google.com/technologies/partner-sites">Google's page about data from partner sites</a>.</p>
<h3>Children</h3><p>The apps are not directed to children and collect no data from anyone.</p>
<h3>Changes and contact</h3><p>If this policy changes, the new version will be published at this same address with an updated date. Questions: <a href="mailto:EMAIL">EMAIL</a>.</p>'''),
'es': ('Política de privacidad', 'Última actualización: 21 de octubre de 2026', '''
<p>Se aplica a las tres apps: <b>DogNAS</b> (el servidor, <code>com.dognas.server</code>), <b>DogNAS Client Lite</b> (la app de acceso para Android, <code>com.dognas.client.lite</code>) y <b>DogNAS Client</b> (la app de acceso completa, para Android e iOS, <code>com.dognas.client</code>).</p>
<h3>Resumen</h3><ul>
<li>Tus archivos se quedan <b>en tus dispositivos</b>. No existe un servidor ni una nube de DogNAS.</li>
<li>Las apps <b>no recopilan, no envían ni venden</b> datos personales. Sin anuncios, cuentas, analítica ni SDK de terceros que recopilen datos.</li>
<li>Las transferencias ocurren <b>en tu red local</b>, entre tus dispositivos, cifradas (SSH/SFTP).</li></ul>
<h3>Qué se guarda y dónde</h3><p>Todo lo siguiente se queda <b>solo en el dispositivo</b> donde está instalada la app.</p>
<p><b>DogNAS (servidor)</b></p><ul>
<li>Los archivos que tú y tus dispositivos guardan en la carpeta elegida (almacenamiento interno, tarjeta SD o disco USB).</li>
<li>Nombres de los perfiles, PIN de los perfiles y contraseñas de los dispositivos vinculados — PIN y contraseñas solo como <i>hash</i> (no se pueden recuperar a partir de lo guardado).</li>
<li>El nombre que informa cada dispositivo vinculado, las fechas de vinculación y de última conexión, y un registro técnico de creación/eliminación de credenciales (solo los nombres de usuario internos), para que veas y revoques el acceso de cada dispositivo.</li>
<li>Estadísticas de uso del propio servidor (velocidad, espacio, clientes conectados), mostradas en pantalla y no enviadas a ningún lugar.</li>
<li>Tu plan (Gratis o Pro) y si el Pro vino de una compra en Google Play, para restaurarlo y volver a Gratis en caso de reembolso.</li></ul>
<p><b>DogNAS Client Lite (app de acceso)</b></p><ul>
<li>La lista de DogNAS vinculados (nombre, dirección en la red local, puerto, nombre de usuario).</li>
<li>La contraseña de cada vinculación y la huella de la clave del servidor, <b>cifradas</b> con el Android Keystore, y el <i>hash</i> del PIN de cada perfil.</li>
<li>La cola de transferencias y tus preferencias.</li></ul>
<p><b>DogNAS Client (app de acceso completa)</b></p><ul>
<li>La lista de DogNAS vinculados (nombre del servidor y del perfil, dirección en la red local, puerto, nombre de usuario) y el perfil elegido.</li>
<li>La contraseña de cada vinculación y la huella de la clave del servidor, <b>cifradas</b> por el Android Keystore o el Keychain de iOS, y el <i>hash</i> del PIN de cada perfil.</li>
<li>La cola de transferencias (nombres y rutas de los archivos, progreso) y la base de datos local que la guarda.</li>
<li>El nombre de tu dispositivo (el modelo en Android; el nombre del dispositivo en iOS), informado <b>solo a tu propio DogNAS</b> al conectar, para que muestre qué dispositivo está conectado.</li></ul>
<h3>Permisos y para qué sirven</h3><ul>
<li><b>Cámara</b> (DogNAS Client Lite y DogNAS Client): solo para leer el código QR de vinculación. Las imágenes se procesan en el dispositivo y no se guardan ni se envían.</li>
<li><b>Archivos / almacenamiento</b> (DogNAS): guardar y leer archivos en la carpeta que elijas. El acceso a todos los archivos es opcional y sirve para escribir directamente en la carpeta, más rápido; la app solo usa la carpeta DogNAS.</li>
<li><b>Red y Wi-Fi</b>: comunicación entre tus dispositivos en la red local y localización del servidor en la misma red.</li>
<li><b>Fotos y vídeos</b> (DogNAS Client): listar y leer las fotos y vídeos que eliges enviar a tu DogNAS y, si activas la copia automática (Pro), los que ella cubre. Los archivos van solo a tu DogNAS; la app no los envía a ningún otro lugar.</li>
<li><b>Almacenamiento</b> (DogNAS Client, Android 9 o anterior): guardar en la carpeta Descargas los archivos que descargas de tu DogNAS. En versiones más nuevas de Android no es necesario.</li>
<li><b>Red local</b> (DogNAS Client, iOS): iOS pide tu permiso para que la app encuentre y se conecte a tu DogNAS en el Wi-Fi de casa.</li>
<li><b>Notificaciones y servicio en primer plano</b>: en DogNAS, mantener la conexión con tus dispositivos vinculados mientras el servidor está encendido (dispositivo conectado), con una notificación fija y el botón Detener; en DogNAS Client Lite, mantener las transferencias en curso (sincronización de datos) y mostrar el progreso.</li>
<li><b>Iniciar tras reiniciar</b> (DogNAS): encender el servidor solo, si activas la opción.</li>
<li>En DogNAS Client (Android), el mismo servicio en primer plano y la notificación mantienen las transferencias en curso.</li></ul>
<h3>Servicios de Google y de Apple</h3><ul>
<li><b>Compras</b> (DogNAS Pro): las procesa Google Play. La app solo recibe la confirmación de que la compra existe; los datos de pago se quedan con Google, según la <a href="https://policies.google.com/privacy">política de privacidad de Google</a>.</li>
<li><b>Estabilidad</b>: Google Play puede recopilar informes de fallos y rendimiento de Android (Android Vitals), según la configuración de "uso y diagnóstico" de tu dispositivo. Las apps no incluyen ninguna herramienta propia de telemetría.</li>
<li><b>Estabilidad en iOS</b>: Apple puede proporcionar al desarrollador informes de fallos si permites compartir datos de análisis del dispositivo. DogNAS Client no incluye telemetría propia.</li></ul>
<h3>Tus controles</h3><ul>
<li>Revoca el acceso de un dispositivo en DogNAS (Perfiles → Dispositivos autorizados) o elimina un DogNAS en DogNAS Client Lite o en DogNAS Client (pide el PIN del perfil).</li>
<li>Desinstalar una app borra sus datos en el dispositivo. Tus archivos en la carpeta DogNAS <b>no</b> se borran — son tuyos.</li></ul>
<h3>Este sitio (dognas.app)</h3><p>El sitio usa <b>Google Analytics</b>, <b>solo después de que aceptes</b> en el aviso de cookies, para contar visitas y saber qué páginas y botones (como los de descarga) ayudan a las personas (páginas vistas, clics, país aproximado, tipo de dispositivo y navegador). En los <b>artículos del blog</b> (y solo ahí) el sitio también muestra <b>un anuncio de Google AdSense</b>, que solo se carga si aceptas: Google puede usar cookies e identificadores para mostrar y medir anuncios, según las <a href="https://policies.google.com/technologies/ads">políticas de publicidad de Google</a>. El sitio también usa <b>GoatCounter</b>, un contador de visitas <b>sin cookies</b> y sin datos personales, que registra de forma agregada las páginas abiertas, el sitio de origen, el país aproximado, el tipo de dispositivo y el navegador, los clics en los botones de descarga de la tienda y la elección hecha en el aviso de cookies (aceptar o rechazar), incluso de quienes rechazan las cookies (<a href="https://www.goatcounter.com/">goatcounter.com</a>). Las apps no tienen anuncios. Puedes rechazar o cambiar tu elección en «Preferencias de cookies», en el pie de página. Esto se aplica solo al sitio: las apps no usan Google Analytics ni envían datos. Más información en la <a href="https://policies.google.com/technologies/partner-sites">página de Google sobre datos de sitios asociados</a>.</p>
<h3>Menores</h3><p>Las apps no están dirigidas a menores y no recopilan datos de nadie.</p>
<h3>Cambios y contacto</h3><p>Si esta política cambia, la nueva versión se publicará en esta misma dirección, con la fecha actualizada. Dudas: <a href="mailto:EMAIL">EMAIL</a>.</p>'''),
}
sections = ''.join(f'<section class="legal" id="{l}"><h2>{t}</h2><p class="meta">{m}</p>{b.replace("EMAIL", EMAIL)}</section>' for l, (t, m, b) in POLICY.items())
jump = '<p class="meta"><a href="#pt">Português</a> · <a href="#en">English</a> · <a href="#es">Español</a></p>'
open(os.path.join(ROOT, 'privacy/index.html'), 'w').write(page('pt', 'DogNAS — Política de privacidade / Privacy policy', 'Política de privacidade do DogNAS, do DogNAS Client Lite e do DogNAS Client.', '<h1 style="margin-top:32px">Política de privacidade · Privacy policy · Política de privacidad</h1>' + jump + sections, '../'))
print('ok')
