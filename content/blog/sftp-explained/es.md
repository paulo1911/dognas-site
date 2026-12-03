---
slug: que-es-sftp-acceder-servidor-android
title: Servidor SFTP en Android: qué es y cómo montar uno en el celular
summary: Un servidor SFTP convierte un celular Android en un servidor de archivos privado en tu Wi-Fi. Qué es, qué necesitas, cómo conectar desde la PC y el celular y dónde se detiene.
meta_title: Servidor SFTP en Android: cómo montarlo en el celular | DogNAS
meta_description: Cómo funciona un servidor SFTP en Android, qué necesitas, cómo conectar desde la PC o el celular con FileZilla, WinSCP o Cyberduck y qué no hace.
pillar: sftp
tags: [servidor sftp android, sftp, ssh, filezilla, winscp, servidor de archivos, servidor nas]
cover: assets/blog/sftp-explained/cover-es.webp
cover_alt: Ilustración de un candado junto a la pantalla del servidor DogNAS
social_image: assets/blog/sftp-explained/social-es.jpg
cta: server
related: [old-android-server, sftp-clients, sftp-vs-smb, ip-changes-mdns]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
Un servidor SFTP en Android es una app que hace que el celular responda a pedidos de archivos de otros dispositivos de tu Wi-Fi, por una conexión cifrada. Los archivos se quedan en el celular, y una PC, una Mac u otro celular puede listar, subir, descargar y renombrar con cualquier app de SFTP. DogNAS es esa app: la instalas en un Android viejo y se convierte en un pequeño servidor de archivos privado, sin nube y sin mensualidad.

> [!takeaways]
> - **SFTP** es transferencia de archivos sobre SSH: todo lo que viaja por el Wi-Fi va cifrado.
> - En Android necesitas **una app que ejecute el servidor** (DogNAS) y **una app de SFTP en el otro dispositivo** (DogNAS Client en el celular; FileZilla, WinSCP o Cyberduck en la PC).
> - Funciona en **tu Wi-Fi de casa**, y el servidor tiene que estar encendido.
> - **No** aparece como unidad de red de Windows y **no es una copia de seguridad**.

## Qué hace un servidor SFTP

SFTP significa *SSH File Transfer Protocol*. SSH abre un canal cifrado entre dos dispositivos; SFTP usa ese canal para listar carpetas, enviar y buscar archivos, renombrar y borrar. El servidor es el dispositivo que guarda los archivos, y el cliente es quien los pide.

Aunque el nombre se parezca, SFTP no tiene relación técnica con FTP. FTP envía datos y contraseña sin cifrar por defecto; SFTP cifra todo y usa un solo puerto.

## Por qué usar SFTP en un celular

Un Android con servidor de archivos tiene que ser pequeño, silencioso y seguro en una red doméstica. SFTP encaja: un puerto que cuidar, cifrado incorporado y apps gratuitas para todo sistema. El costo es que no aparece solo como carpeta en "Red". Si eso importa, [SFTP, SMB, NFS o WebDAV: qué protocolo usar en un NAS doméstico](/es/blog/sftp-smb-nfs-webdav-que-protocolo-nas-casero/) compara los cuatro con honestidad, incluido lo que DogNAS no hace.

## Qué necesitas

- Un celular o tableta Android **7.0 o más nuevo** para ser el servidor.
- Tu **Wi-Fi de casa**: el servidor y los dispositivos que lo usarán deben estar en la misma red.
- Espacio para los archivos: almacenamiento interno, tarjeta SD, o una memoria o disco USB (las unidades USB requieren un dispositivo con USB OTG).
- Un **cargador**: el servidor funciona mejor enchufado.

## Cómo montarlo

1. **Instala DogNAS en el Android que será el servidor** y elige dónde se guardan los archivos.
2. **Toca Iniciar.** El servidor ya responde en tu Wi-Fi.
3. **Crea un perfil** para cada persona, cada uno con su PIN y sus carpetas.
4. **Conecta el celular.** En DogNAS Client (o en Client Lite, más ligero), apunta la cámara al código QR del perfil y escribe el PIN.
5. **Conecta la computadora.** Abre una app de SFTP y usa los datos de la tarjeta "Cómo conectar tu PC o iPhone" del servidor: dirección, puerto, usuario y contraseña. [Esta guía muestra los campos en FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

![Código QR del perfil para conectar el celular](assets/shots/es/server-qr.webp)
![Monitor del servidor: clientes y velocidad en tiempo real](assets/shots/es/server-monitor.webp)
![Archivos de DogNAS en Client Lite](assets/shots/es/lite-files.webp)

## Qué puedes hacer en casa

- Guardar fotos, videos y documentos en un solo lugar y abrirlos desde el celular.
- Pasar archivos entre PC y celular por Wi-Fi, en los dos sentidos, sin cable.
- Recibir archivos de cámaras, NVR y scripts que envían por SFTP.
- Copiar carpetas con herramientas como rclone o el `sftp` de OpenSSH.

## Cómo se protege la conexión

- **Camino cifrado.** SFTP corre sobre SSH, así que otros dispositivos del mismo Wi-Fi no leen lo que viaja.
- **El servidor correcto.** Al emparejar con el código QR se fija la clave del servidor, y el Client sabe que habla con tu servidor.
- **Una credencial por dispositivo.** Puedes revocar un dispositivo cuando quieras, y cada perfil solo ve sus propias carpetas.
- **Fuera de internet.** DogNAS está pensado para tu Wi-Fi de casa; no ofrece acceso remoto.

Cifrar el camino no protege el celular en sí. Usa PIN y una contraseña fuerte, y revoca los dispositivos que ya no uses.

## Si no conecta

- **El servidor se detuvo.** Algunos fabricantes cierran apps en segundo plano para ahorrar batería. Deja el celular enchufado y revisa los ajustes de batería.
- **Dirección equivocada.** La dirección del celular en la red puede cambiar tras reiniciar el router. [Por qué cambia la IP y cómo resolverlo](/es/blog/ip-del-servidor-casero-cambia-android-mdns/) cubre las tres salidas.
- **Redes distintas.** Servidor y dispositivo deben estar en el mismo Wi-Fi; una red de invitados o un celular con datos móviles no lo alcanzan.
- **Buscando una unidad de red.** El servidor no está en "Red" de Windows ni de Finder; abre una app de SFTP.

> [!warning]
> Un servidor SFTP no es una copia de seguridad. Solo transporta archivos, y el almacenamiento de un celular puede fallar. Guarda una copia independiente de lo que importa.

## Qué no hace

- No junta varios discos en un volumen y no tiene RAID.
- No habla SMB, NFS ni WebDAV, así que reproductores y apps que solo leen esos protocolos no lo usan.
- No funciona fuera de tu Wi-Fi de casa.

Si necesitas algo de eso, un NAS tradicional es la herramienta correcta: mira [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/).

## Preguntas frecuentes

?? ¿Un celular Android puede ser realmente un servidor SFTP?
Sí. Con una app como DogNAS en Android 7.0 o más nuevo, el celular responde pedidos SFTP en tu Wi-Fi y guarda los archivos en el almacenamiento que elegiste.

?? ¿Tengo que abrir puertos en el router?
No. DogNAS funciona dentro de tu red doméstica y no necesita redirección de puertos.

?? ¿Qué app uso en la computadora?
Cualquier app de SFTP: FileZilla, WinSCP, Cyberduck o el `sftp` de OpenSSH. Los campos están en la [guía de cada una](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

?? ¿SFTP es lo mismo que FTP?
No. FTP envía datos sin cifrar; SFTP corre sobre SSH y cifra la conexión.

?? ¿Funciona con la pantalla del celular apagada?
Depende del dispositivo: algunos fabricantes limitan las apps en segundo plano para ahorrar batería. Si el servidor se detiene solo, revisa los ajustes de batería.

## Siguiente paso

Saca el Android viejo, instala el servidor y conecta tu celular. El paso a paso completo está en [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/).
