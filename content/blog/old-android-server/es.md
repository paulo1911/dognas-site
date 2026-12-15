---
slug: convertir-android-viejo-en-servidor-de-archivos
title: Cómo convertir un Android viejo en un servidor NAS
summary: Ese celular o tablet guardado en un cajón puede almacenar las fotos, los videos y los documentos de la casa por Wi-Fi, sin nube y sin mensualidad.
meta_title: Convierte un Android viejo en servidor NAS | DogNAS
meta_description: ¿Un Android viejo puede ser tu servidor NAS casero? Guía paso a paso para usar un celular o tablet en el Wi-Fi de casa, sin nube y sin mensualidad.
pillar: reuse
tags: [android viejo, servidor de archivos, nas doméstico, nas casero, sftp, servidor nas, android nas]
cover: assets/blog/old-android-server/cover-es.webp
cover_alt: Ilustración de un celular con Wi-Fi junto a la pantalla del servidor DogNAS
social_image: assets/blog/old-android-server/social-es.jpg
cta: server
related: [google-storage-full, android-nas-server, home-nas, old-phone-ideas, photo-auto-copy]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-14
---
**Sí, un celular Android viejo puede ser un servidor doméstico para tus archivos.** Guarda fotos, videos y documentos y los entrega a tus otros dispositivos por Wi-Fi, sin nube. No es un NAS completo: no tiene RAID, no se vuelve una unidad de red de Windows y nunca debe ser tu única copia.

> [!takeaways]
> - **Hace:** guardar y servir archivos en casa, emparejarse con celulares por código QR y PIN y accederse desde una PC con una app de SFTP.
> - **No hace:** juntar discos, funcionar como unidad SMB/NFS/WebDAV ni funcionar fuera de tu Wi-Fi de casa.
> - **Necesita:** Android 7.0 o más nuevo, un cargador y tu Wi-Fi de casa.

Casi todos tenemos un celular o una tablet Android guardado en un cajón. Todavía enciende, se conecta al Wi-Fi y tiene espacio de sobra. En lugar de dejarlo parado, puedes convertirlo en un pequeño servidor de archivos para tu casa: un lugar para guardar y acceder a fotos, videos y documentos por la red, sin nube y sin mensualidad.

Esta guía muestra el camino completo con **DogNAS**, una app gratuita que hace que el dispositivo funcione como servidor de archivos en tu red Wi-Fi local.

![Un Android viejo, conectado a la corriente, funcionando como servidor DogNAS en casa.](assets/photos/always-on.webp)
![Un servidor DogNAS con un disco duro externo en un dock USB, al que se accede desde el celular.](assets/photos/usb-drive.webp)

## Qué es un NAS y para qué sirve

Un **NAS** (almacenamiento conectado a la red) es un disco que vive en la red de tu casa, para que celulares y computadores guarden y busquen archivos sin una cuenta de nube. Un Android viejo con DogNAS cumple ese papel: el dispositivo guarda los archivos y tus otros dispositivos acceden por Wi-Fi.

Para qué lo usa la gente en casa:

- Guardar las fotos y videos de la familia en un solo lugar, sin cuota de nube.
- Pasar archivos entre el PC y el celular por Wi-Fi, en los dos sentidos.
- Liberar espacio en un celular lleno, después de comprobar que los archivos están en el servidor ([cómo liberar espacio en el celular Android](/es/blog/como-liberar-espacio-en-el-celular-android/)).
- Copiar las fotos del celular al servidor cada cierto tiempo ([copia automática de fotos](/es/blog/copiar-fotos-del-celular-a-tu-servidor-automaticamente/), DogNAS Client Pro, Android).

## Qué necesitas

- Un celular o tablet con **Android 7.0 o más reciente**, que se quedará en casa como servidor.
- El Wi-Fi de tu casa. El servidor y los dispositivos que accederán a los archivos deben estar en la misma red.
- Espacio para los archivos: la memoria interna del dispositivo, una tarjeta SD o un disco/pendrive USB (los discos USB requieren un dispositivo con USB OTG).
- Un cargador, porque el servidor funciona mejor conectado a la corriente.

## Paso a paso

1. **Instala DogNAS en el Android viejo.** Es el dispositivo que guardará los archivos. La app está en Google Play.
2. **Elige dónde guardar los archivos** y toca Iniciar. El servidor empieza a funcionar en la red de tu casa.
3. **Crea un perfil para cada persona.** Cada perfil tiene su PIN y sus carpetas, y nadie ve los archivos de los demás.
4. **Conecta tu celular.** En el servidor, genera el código QR del perfil. En el celular que usará los archivos, abre DogNAS Client (o el más ligero DogNAS Client Lite), apunta la cámara al código QR e ingresa el PIN.
5. **Úsalo día a día.** Navega por las carpetas, sube fotos y videos y descarga lo que necesites por el Wi-Fi de casa.

Para acceder desde la computadora no necesitas una app especial: DogNAS habla SFTP, así que programas como FileZilla, WinSCP, Cyberduck y el `sftp` de OpenSSH funcionan.

## Desde un PC o Mac

A DogNAS se accede por SFTP, no como carpeta de red de Windows (SMB). En Windows, macOS o Linux usa una app SFTP gratuita: los datos de conexión están en la tarjeta "Cómo conectar tu PC o iPhone" del servidor, y [esta guía muestra cómo rellenarlos en FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

## Sigue todo sin complicaciones

El servidor muestra en tiempo real los clientes conectados y la velocidad de las transferencias. En el celular, DogNAS Client mantiene la cola de envíos y descargas, y reutilizas el dispositivo viejo en pocos minutos.

## Cuánto espacio tienes

En el plan Gratis, DogNAS administra hasta 64 GB, con el perfil Casa y 2 perfiles más, y hasta 3 dispositivos vinculados. DogNAS Pro es una compra única, sin suscripción, y libera todo el almacenamiento del dispositivo. Si necesitas más espacio, conecta una tarjeta SD o un disco USB.

## Qué considerar antes de empezar

- **Depende del dispositivo.** Algunos fabricantes limitan las apps en segundo plano para ahorrar batería. Si el servidor se detiene solo, revisa la configuración de batería del dispositivo y los requisitos de compatibilidad.
- **Un disco puede fallar.** DogNAS guarda los archivos en el almacenamiento que elegiste y no hace copias de seguridad por su cuenta. Para archivos importantes, mantén una copia independiente.
- **Varios discos no se vuelven uno.** Cada disco es un almacenamiento separado; DogNAS no junta varios discos en un único volumen.
- **Red local.** El acceso depende de la configuración de tu red y de las credenciales de DogNAS. Los archivos viajan cifrados (SSH/SFTP) por tu red, sin pasar por una nube.

## Mira lo simple que es

Capturas de pantalla reales de la app: el servidor encendido, el código QR del perfil y los archivos en el celular.

![Servidor DogNAS en línea, con una transferencia en curso](assets/shots/es/server-status.webp)
![Código QR del perfil para conectar el celular](assets/shots/es/server-qr.webp)
![Archivos de DogNAS en Client Lite](assets/shots/es/lite-files.webp)
![Monitor del servidor: clientes y velocidad en tiempo real](assets/shots/es/server-monitor.webp)
![Cola de transferencias en el celular](assets/shots/es/lite-transfers.webp)

## Preguntas frecuentes

?? ¿Un celular Android viejo puede ser un servidor doméstico?
Sí, para archivos: fotos, videos y documentos guardados en casa y accedidos por Wi-Fi. Para RAID, una unidad de red de Windows o mucha gente viendo contenido a la vez, un NAS de verdad es la herramienta mejor.

?? ¿Qué no hace un servidor Android viejo?
No junta discos, no habla SMB, NFS ni WebDAV y no funciona fuera de tu Wi-Fi de casa. Tampoco es una copia de seguridad: guarda una copia independiente de lo que importa.

?? ¿Necesito una cuenta de nube o internet?
No necesitas cuenta. Tus archivos viajan por el Wi-Fi de tu casa entre tus propios dispositivos, sin nube de por medio.

?? ¿Puedo acceder desde un computador?
Sí, con una app SFTP como FileZilla, WinSCP o Cyberduck. No aparece como unidad de red de Windows.

?? ¿Basta un celular viejo o necesito un NAS de verdad?
Para fotos, documentos y pasar archivos en casa, un celular viejo basta. Para RAID, mucha gente viendo contenido a la vez o contenedores, un NAS de verdad es mejor opción: mira [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/).

?? ¿El servidor tiene que estar enchufado?
Funciona mejor enchufado, y algunos fabricantes cierran las apps en segundo plano para ahorrar batería. Si el servidor se detiene solo, revisa los ajustes de batería del dispositivo.

## Próximo paso

Saca el Android viejo, instala el servidor y conecta tu celular. En pocos minutos, ese cajón se convierte en el almacenamiento de la casa.

Sigue leyendo: [servidor NAS en Android: guía completa](/blog/servidor-nas-android-guia-completa/), [NAS doméstico sin comprar un NAS](/blog/nas-casero-sin-comprar-un-nas/), [NAS tradicional o servidor Android](/blog/nas-tradicional-o-servidor-android/), [TV box Android como NAS doméstico](/blog/tv-box-android-como-servidor-de-archivos/).

El acceso a DogNAS es por SFTP, no por carpeta de red de Windows (SMB): mira [qué es SFTP](/blog/que-es-sftp-acceder-servidor-android/).
