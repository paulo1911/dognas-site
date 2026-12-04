---
slug: memoria-usb-en-android-otg-y-en-red-wifi-con-dognas
title: Memoria USB en Android: cómo usarla con OTG y ponerla en tu red Wi-Fi con DogNAS
summary: Un Android con USB OTG lee una memoria USB, y DogNAS puede guardar los archivos en ella para que otros dispositivos accedan por Wi-Fi. Qué necesitas, los pasos y los límites.
meta_title: Memoria USB en Android (OTG) y en tu red Wi-Fi | DogNAS
meta_description: Cómo usar una memoria USB en Android con OTG y cómo hacerla accesible en el Wi-Fi de casa con DogNAS: qué necesitas, los pasos y los límites.
pillar: storage
tags: [memoria usb en android, pendrive en android, otg, usb otg, memoria usb en red wifi, android nas, servidor de archivos]
cover: assets/blog/usb-flash-drive-otg/cover-es.webp
cover_alt: Ilustración de un disco duro junto a la pantalla del DogNAS Client Lite
social_image: assets/blog/usb-flash-drive-otg/social-es.jpg
cta: server
related: [old-laptop-hdd, old-android-server, tv-box-server, what-is-a-nas]
status: review
translation_review: pending
created: 2026-12-03
updated: 2026-12-03
---
**Un celular Android con soporte de USB OTG lee una memoria USB, y con DogNAS los archivos que tiene quedan accesibles para tus otros dispositivos por el Wi-Fi de casa.** La memoria no gana un chip de Wi-Fi: el celular es el servidor, y la memoria es donde guarda los archivos. Esta página explica el OTG, qué necesitas, los pasos y dónde se detiene.

> [!takeaways]
> - El **OTG** deja que el celular sea la "computadora" de un dispositivo USB, como una memoria. La mayoría de los celulares lo tiene, pero no todos.
> - Por sí solo, Android te deja **leer y copiar** desde la memoria. Con **DogNAS**, la carpeta de la memoria se comparte en tu Wi-Fi.
> - Necesitas un **adaptador OTG** (o una memoria con conector USB-C o micro-USB) y un **cargador** para el celular.
> - **No es una copia de seguridad**, y la memoria no está hecha para escritura pesada y constante. Guarda una segunda copia.

## Qué es OTG

USB OTG (*On-The-Go*) es lo que deja que el celular sea la "computadora" de un dispositivo USB. Sin él, el puerto solo carga el celular y pasa archivos a una PC. Con él, el celular lee una memoria USB, un lector de tarjetas o un disco externo.

Compruébalo antes de comprar nada: mira las especificaciones del celular, o conecta un adaptador y una memoria y mira si la app Archivos la muestra. Algunos celulares básicos no tienen OTG.

## Qué necesitas

- Una **memoria USB**. FAT32 y exFAT son los formatos más seguros en Android; algunos dispositivos también leen NTFS, otros no. FAT32 no guarda un archivo único mayor de 4 GB.
- Un **adaptador OTG** que coincida con el puerto del celular (USB-C o micro-USB), o una memoria con ese conector.
- Un **cargador**. El puerto queda ocupado por la memoria, así que usa un adaptador o hub que también acepte energía, o deja el celular cargado antes.
- **DogNAS** en el Android que será el servidor.

## Cómo poner la memoria USB en tu red Wi-Fi

1. **Conecta la memoria** con el adaptador OTG y confirma que la app Archivos la muestra.
2. **Instala DogNAS** y, en el asistente del primer uso, elige **"Tarjeta SD o unidad USB"**, y luego una carpeta en la memoria.
3. **Toca Iniciar.** El servidor pasa a guardar los archivos en la memoria.
4. **Empareja un celular** con DogNAS Client mediante el código QR y el PIN del perfil.
5. **Conecta una computadora** con una app de SFTP. [Esta guía muestra los campos en FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

En Android 11 o más nuevo, DogNAS puede ofrecer el permiso de acceso a todos los archivos, para escribir directo en la carpeta en vez de pasar por el selector de archivos de Android. En una tarjeta SD o memoria USB, cada archivo se escribe cuando termina de llegar.

## Qué probamos y qué no

- **Probado:** un disco USB de 128 GB en una TV box Android. El asistente del primer uso lo ofreció, y las transferencias tuvieron la misma velocidad que el almacenamiento interno de la caja ([la prueba completa](/es/blog/tv-box-android-como-servidor-de-archivos/)). También ejecutamos el servidor en un celular con Android 7 y tarjeta SD.
- **Aún no probado por nosotros:** un celular con adaptador OTG y memoria USB. Usa la misma opción de unidad, pero el resultado depende del celular, del adaptador y de la memoria, así que no prometemos una velocidad.

## Límites que debes conocer

- **Solo en el Wi-Fi de casa.** La memoria queda accesible en tu red doméstica, no desde fuera.
- **Sin unidad de red en Windows.** DogNAS habla solo SFTP, así que la PC usa una app de SFTP.
- **Energía.** Algunas memorias piden más corriente de la que da el puerto del celular. Un hub con alimentación es más seguro.
- **Desgaste y velocidad.** Las memorias USB son lentas con muchas escrituras pequeñas y no están hechas para uso continuo. Para algo mayor o siempre encendido, [un disco viejo de laptop en una caja USB](/es/blog/reutilizar-disco-de-laptop-como-almacenamiento/) es más robusto.
- **Retirada.** Detén el servidor antes de sacar la memoria.

> [!warning]
> Una memoria USB es fácil de perder y puede fallar sin aviso. Guarda una segunda copia de lo que no puedes reponer.

## Preguntas frecuentes

?? ¿Puedo conectar una memoria USB a cualquier celular Android?
Solo si el celular tiene soporte de USB OTG y tienes el adaptador correcto. Muchos lo tienen, pero no todos.

?? ¿La memoria USB tiene Wi-Fi propio?
No. El celular con DogNAS es el servidor, y la memoria guarda los archivos. Los otros dispositivos llegan a ellos por el celular, en el Wi-Fi de casa.

?? ¿Qué formato debe tener la memoria?
FAT32 o exFAT son los más seguros. FAT32 no guarda archivos de más de 4 GB. Algunos dispositivos leen NTFS, otros no.

?? ¿Puedo mantener el celular cargando al mismo tiempo?
Solo con un adaptador o hub que tenga entrada de energía, porque la memoria usa el único puerto del celular.

?? ¿Es más rápida que el almacenamiento interno del celular?
No cuentes con eso. En nuestra prueba de la TV box, un disco USB igualó al almacenamiento interno; una memoria en un celular depende de la memoria, del adaptador y del celular.

## Siguiente paso

Si tienes una memoria USB y un Android viejo, empieza por [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/). ¿Quieres entender para qué sirve el servidor? Lee [qué es un NAS y para qué sirve en casa](/es/blog/que-es-un-nas-y-para-que-sirve-en-casa/).
