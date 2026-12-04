---
slug: transferir-archivos-entre-pc-y-celular-por-wifi
title: Cómo transferir archivos entre la PC y el celular por Wi-Fi, sin cable
summary: Cable, nube, apps o un servidor propio en casa: las formas de pasar archivos de la PC al celular y viceversa, y cuándo conviene cada una.
meta_title: Transferir archivos entre PC y celular por Wi-Fi | DogNAS
meta_description: Cómo pasar archivos de la PC al celular y del celular a la PC por Wi-Fi, sin cable y sin nube: comparación de métodos y paso a paso con DogNAS.
pillar: storage
tags: [transferir archivos, pc y celular, wi-fi, sftp]
cover: assets/blog/pc-phone-transfer/cover-es.webp
cover_alt: Ilustración de una computadora y un celular intercambiando archivos junto a la pantalla del DogNAS Client Lite
social_image: assets/blog/pc-phone-transfer/social-es.jpg
cta: both
related: [old-android-server, home-nas, free-phone-space, old-laptop-hdd, raid-is-not-backup]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-04
---
**Puedes pasar archivos entre tu PC y tu celular por el Wi-Fi de casa, sin cable y sin nube, manteniendo un pequeño servidor en casa al que llegan los dos.** En nuestro propio servidor, una Mac en Wi-Fi de 5 GHz envió un archivo de 2 GB en cerca de un minuto. Esta página compara las formas más comunes, muestra las cifras que medimos y explica la forma DogNAS, incluido lo que no puede hacer.

> [!takeaways]
> - El **cable** es lo más rápido, pero necesitas el cable. La **nube** pide internet y espacio en tu cuenta. Las **apps de navegador** hay que abrirlas cada vez.
> - **Un servidor en casa** (un Android viejo con DogNAS) se configura una vez, y luego la PC y el celular llegan a las mismas carpetas por Wi-Fi.
> - **Nuestras mediciones** (Mac, Wi-Fi de 5 GHz, servidor en un Galaxy S20 FE): 1 GB en 31 s y 2 GB en 59 s al enviar, 2 GB en 66 s al descargar. Desde un celular de gama media con el Client, vimos cerca de 5 a 6 MB/s.
> - La PC necesita una **app de SFTP**, DogNAS no aparece como unidad de red en Windows y **no es una copia de seguridad**.

## Las formas más comunes

| Forma | Bueno | No tan bueno |
|---|---|---|
| Cable USB | Rápido, no necesita red | Necesitas el cable, el permiso en el celular y los dispositivos juntos |
| Servicio de nube | Funciona en cualquier lugar | Usa internet y espacio de la cuenta, y el archivo pasa por servidores de terceros |
| App que abre el celular en el navegador de la PC | Sin cable | Abres la app cada vez, y la conexión suele caerse cuando se apaga la pantalla |
| Bluetooth o Wi-Fi Direct | Bueno para archivos pequeños y sueltos | Lento para archivos grandes y varía mucho entre dispositivos |
| **Un servidor de archivos en casa** | Se configura una vez y luego siempre está para todos los dispositivos | Necesita un dispositivo que siga encendido y una app de SFTP en la PC |

## Cómo hacerlo con DogNAS

DogNAS convierte un celular o tableta Android (7.0 o más nuevo) en un servidor de archivos en el Wi-Fi de casa. La PC y el celular llegan a las mismas carpetas, y los archivos viajan cifrados (SSH/SFTP) por tu red, sin pasar por una nube.

1. **Instala el servidor** en el Android que guardará los archivos y toca Iniciar.
2. **Crea un perfil** para ti, con PIN y carpetas propios.
3. **En el celular,** abre DogNAS Client (o el más ligero DogNAS Client Lite), apunta la cámara al código QR del perfil y escribe el PIN. Envía y descarga archivos desde la cola de transferencias.
4. **En la PC,** abre una app de SFTP como FileZilla, WinSCP o Cyberduck y usa los datos de conexión que el servidor muestra en su pantalla "cómo conectar tu PC o iPhone". [Los campos de cada app están en esta guía](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/). Arrastra los archivos entre las ventanas.

Lo que pones en el servidor desde la PC aparece en el celular, y lo que el celular envía aparece en la PC. Funciona en los dos sentidos, pero no es sincronización: nada se copia solo, salvo que actives la copia automática de fotos del Client, y nada se borra por ti.

![Cola de transferencias en el celular](assets/shots/es/lite-transfers.webp)
![Código QR del perfil para conectar el celular](assets/shots/es/server-qr.webp)
![Monitor del servidor: clientes y velocidad en tiempo real](assets/shots/es/server-monitor.webp)

## ¿Qué tan rápido es? Lo que medimos

Medimos nuestro propio servidor: un Samsung Galaxy S20 FE con un disco duro de 500 GB, en Wi-Fi 6 de 5 GHz (enlace de 1.200 Mbps). Del lado de la PC fue una Mac con un cliente SFTP en la misma red. Cada cifra es de una sola ejecución, así que úsala como guía.

| Prueba | Tiempo | Velocidad |
|---|---|---|
| Enviar 1 GB desde la Mac | 31 s | 34,6 MB/s |
| Enviar 2 GB desde la Mac | 59 s | 36,2 MB/s |
| Descargar 2 GB a la Mac | 66 s | 32,7 MB/s |
| Enviar 1 GB desde un celular de gama media, con el Client | cerca de 3 min | cerca de 5,6 MB/s |

La velocidad depende del celular que uses y de tu Wi-Fi: un celular viejo en Wi-Fi de 2,4 GHz, lejos del router, será mucho más lento. [Más cifras, incluidas varias transferencias a la vez, están en la guía del disco de laptop](/es/blog/reutilizar-disco-de-laptop-como-almacenamiento/).

## Qué tener en cuenta

- **Misma red.** La PC y el celular deben estar en el Wi-Fi de casa, igual que el servidor.
- **Una app de SFTP en la PC.** DogNAS habla solo SFTP, así que Windows no lo muestra como unidad de red.
- **Servidor encendido.** El dispositivo tiene que seguir encendido y conectado; algunos fabricantes limitan las apps en segundo plano, así que revisa los requisitos.
- **Espacio.** El plan Free gestiona hasta 64 GB; Pro, compra única, no tiene tope.
- **Copia de seguridad.** DogNAS guarda los archivos en el almacenamiento que elegiste y no hace copias por sí solo. Guarda una copia independiente de lo que importa: [RAID no es una copia de seguridad, y qué hacer en su lugar](/es/blog/raid-no-es-una-copia-de-seguridad-nas-domestico-sin-raid/).

## Cuándo vale la pena

Si pasas archivos entre dispositivos de vez en cuando, un cable resuelve. Si lo haces todo el tiempo, o quieres que toda la familia llegue a las mismas carpetas, un servidor propio en casa ahorra tiempo y espacio de nube. Para ver qué más hace, lee [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/).

## Preguntas frecuentes

?? ¿Necesito un cable en la primera configuración?
No. Instalas las apps, lees un código QR y escribes un PIN. Todo corre por el Wi-Fi de casa.

?? ¿Puedo pasar archivos de la PC al celular y de vuelta?
Sí, en los dos sentidos, por las carpetas del servidor. No es sincronización, así que nada se copia ni se borra a menos que lo hagas tú.

?? ¿Funciona fuera de casa?
No. DogNAS es para el Wi-Fi de casa.

?? ¿Por qué no usar solo la nube?
La nube funciona en cualquier lugar, pero usa internet, ocupa espacio en tu cuenta y manda el archivo por servidores de terceros. Un servidor en casa mantiene los archivos en un dispositivo tuyo.
