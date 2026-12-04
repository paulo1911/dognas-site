---
slug: disco-o-memoria-usb-en-red-wifi-con-android-otg
title: "Disco duro o memoria USB en la red Wi-Fi con un Android viejo (OTG)"
summary: Una memoria USB o un disco duro no tiene Wi-Fi, pero un Android con OTG puede compartirlo con todos los dispositivos de casa. Qué necesitas, los pasos, nuestras cifras y los límites.
meta_title: Disco duro o memoria USB en red Wi-Fi con Android viejo (OTG) | DogNAS
meta_description: Haz que una memoria USB o un disco externo sea accesible en tu Wi-Fi de casa con un Android con USB OTG y DogNAS: qué necesitas, pasos, velocidades y límites.
pillar: storage
tags: [disco duro en red wifi, memoria usb en red wifi, disco duro externo wifi, usb otg, memoria usb android, android nas, servidor de archivos]
cover: assets/blog/usb-flash-drive-otg/cover-es.webp
cover_alt: Ilustración de un disco duro junto a la pantalla del servidor DogNAS
social_image: assets/blog/usb-flash-drive-otg/social-es.jpg
cta: server
related: [old-laptop-hdd, raid-is-not-backup, old-android-server, tv-box-server, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-04
updated: 2026-12-04
---
**Una memoria USB o un disco duro no tiene Wi-Fi, pero un celular Android con USB OTG puede compartirlo con todos los dispositivos de casa.** El celular es el servidor y el disco es donde guarda los archivos; tus otros dispositivos llegan a ellos por el Wi-Fi de casa. Esta página cubre qué necesitas, los pasos, las cifras que medimos en nuestro servidor y dónde se detiene.

> [!takeaways]
> - El **OTG** deja que el celular actúe como anfitrión de un dispositivo USB. La mayoría de los celulares lo tiene, pero no todos.
> - Por sí solo, Android solo deja **leer y copiar** del disco. Con **DogNAS**, la carpeta del disco se comparte en tu Wi-Fi.
> - **Nuestro servidor** guarda los archivos en un **disco duro de 500 GB** conectado a un Galaxy S20 FE. Desde una Mac en Wi-Fi de 5 GHz, un archivo grande se movió a cerca de **27 a 36 MB/s**.
> - **No es una copia de seguridad**, y una memoria USB no está hecha para escritura constante. Guarda una segunda copia.

## Qué es OTG

USB OTG (*On-The-Go*) es lo que permite que el celular sea el "ordenador" de un dispositivo USB. Sin él, el puerto solo carga el celular y pasa archivos a una PC. Con él, el celular lee una memoria USB, un lector de tarjetas o un disco externo.

Comprueba el tuyo antes de comprar nada: mira las especificaciones del celular, o conecta un adaptador y un disco y mira si la app Archivos lo muestra. Algunos celulares básicos no tienen OTG.

## ¿Memoria USB o disco duro?

| | Memoria USB | Disco duro o SSD en una caja |
|---|---|---|
| Espacio | Pequeño a medio | Grande (cientos de GB o más) |
| Energía desde el celular | Suele bastar | Un disco duro puede pedir hub con alimentación; un SSD gasta menos |
| Uso constante | No está hecha para eso | Mejor, sobre todo el SSD |

Para un uso pequeño y ocasional, una memoria USB basta. Para las fotos y archivos de la familia, un disco duro o SSD es la mejor opción: [mira cómo reutilizar el disco de una laptop vieja](/es/blog/reutilizar-disco-de-laptop-como-almacenamiento/).

## Qué necesitas

- Una **memoria USB o disco externo**. FAT32 y exFAT son los formatos más seguros para Android; algunos dispositivos también leen NTFS, otros no. FAT32 no guarda un archivo mayor de 4 GB.
- Un **adaptador OTG** que coincida con el puerto del celular (USB-C o micro-USB), o un disco con ese conector.
- Un **cargador o hub con alimentación**. El puerto queda ocupado por el disco, así que usa un adaptador que también reciba energía, o deja el celular cargado antes.
- **DogNAS** en el Android que será el servidor.

## Cómo ponerlo en tu red Wi-Fi

1. **Conecta el disco** con el adaptador OTG y confirma que la app Archivos lo muestra.
2. **Instala DogNAS** y, en el asistente del primer uso, elige **"Tarjeta SD o memoria USB"**, luego elige una carpeta en el disco.
3. **Toca Iniciar.** El servidor ahora guarda los archivos en el disco.
4. **Conecta un celular** a DogNAS Client con el código QR y el PIN del perfil.
5. **Conecta una computadora** con una app de SFTP. [Esta guía muestra los campos de FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

En Android 11 o más nuevo, DogNAS puede ofrecer permitir el acceso a todos los archivos para escribir directo en la carpeta, en lugar de pasar por el selector de archivos de Android. En tarjeta SD o disco USB, cada archivo se escribe cuando termina de llegar.

## Qué probamos y qué no

- **En uso diario:** nuestro propio servidor de casa, un Galaxy S20 FE, guarda los archivos en un disco duro de 500 GB. En Wi-Fi de 5 GHz, una Mac envió 1 GB en 31 s y 2 GB en 59 s, y descargó 2 GB en 66 s. [Las cifras completas están en la guía del disco de laptop](/es/blog/reutilizar-disco-de-laptop-como-almacenamiento/). Cada cifra es de una sola ejecución, así que úsala como guía.
- **Probado:** un disco USB de 128 GB en una TV box Android ([la prueba completa](/es/blog/tv-box-android-como-servidor-de-archivos/)), y un celular Android 7 con tarjeta SD.
- **Aún no probado por nosotros:** una memoria USB pequeña en un celular con un adaptador OTG. Usa la misma opción de disco, pero el resultado depende del celular, del adaptador y de la memoria, así que no prometemos velocidad.

## Límites que debes conocer

- **Wi-Fi solo en casa.** El disco se alcanza en tu red doméstica, no desde fuera.
- **Sin unidad de red en Windows.** DogNAS habla solo SFTP, así que la PC usa una app de SFTP.
- **Energía.** Algunos discos piden más corriente de la que da el puerto del celular. Un hub con alimentación es más seguro.
- **Espacio.** El plan Free gestiona hasta 64 GB aunque el disco sea mayor; Pro, compra única, usa el disco entero.
- **Desgaste y velocidad.** Las memorias USB son lentas con muchas escrituras pequeñas y no están hechas para uso ininterrumpido.
- **Retirada.** Detén el servidor antes de quitar el disco.

> [!warning]
> Un disco puede fallar o perderse sin aviso, y tenerlo en el Wi-Fi no es una copia de seguridad. Guarda una segunda copia de lo que no puedes reponer: [RAID no es una copia de seguridad, y qué hacer en su lugar](/es/blog/raid-no-es-una-copia-de-seguridad-nas-domestico-sin-raid/).

## Preguntas frecuentes

?? ¿Puedo conectar una memoria USB a cualquier celular Android?
Solo si el celular tiene USB OTG y tienes el adaptador correcto. Muchos lo tienen, pero no todos.

?? ¿El disco tiene su propio Wi-Fi?
No. El celular con DogNAS es el servidor, y el disco guarda los archivos. Los otros dispositivos llegan a ellos por el celular, en el Wi-Fi de casa.

?? ¿Qué formato debe tener el disco?
FAT32 o exFAT son los más seguros. FAT32 no guarda archivos de más de 4 GB. Algunos dispositivos leen NTFS, otros no.

?? ¿Puedo dejar el celular cargando a la vez?
Solo con un adaptador o hub que tenga entrada de energía, porque el disco usa el único puerto del celular.

?? ¿Qué tan rápido es?
En nuestro servidor con disco de 500 GB y Wi-Fi de 5 GHz, una Mac movió un archivo grande a cerca de 27 a 36 MB/s. Una memoria USB en un celular depende de la memoria, del adaptador y del celular.

## Siguiente paso

Si tienes un disco y un Android viejo, empieza por [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/). ¿Quieres saber para qué sirve el servidor? Lee [qué es un NAS y para qué sirve en casa](/es/blog/que-es-un-nas-y-para-que-sirve-en-casa/).
