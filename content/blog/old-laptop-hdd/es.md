---
slug: reutilizar-disco-de-laptop-como-almacenamiento
title: Reutilizar el disco (o SSD) de una laptop vieja como NAS doméstico con un Android
summary: El disco que sobró de una laptop puede convertirse en el almacenamiento de un servidor doméstico privado que corre en un Android viejo. Qué revisar, qué necesitas, los pasos, la energía y los límites.
meta_title: Reutilizar el disco de una laptop como NAS doméstico | DogNAS
meta_description: Cómo reutilizar un disco duro o SSD de laptop como almacenamiento de NAS doméstico con un Android: revisar el disco, caja USB, OTG, energía, formato, pasos y límites.
pillar: reuse
tags: [disco de laptop, reutilizar disco viejo, caja usb, usb otg, nas doméstico, android nas, almacenamiento]
cover: assets/blog/old-laptop-hdd/cover-es.webp
cover_alt: Ilustración de un disco duro junto a la pantalla del servidor DogNAS
social_image: assets/blog/old-laptop-hdd/social-es.jpg
cta: server
related: [old-android-server, nas-vs-android, home-nas, tv-box-server, sftp-clients]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
**Sí: el disco duro o SSD de una laptop vieja puede ser el almacenamiento de un NAS doméstico que corre en un Android viejo.** Pon el disco en una caja USB, conéctalo a un Android con soporte de USB OTG, dile a DogNAS que guarde ahí los archivos, y tus otros dispositivos llegan a él por Wi-Fi. Esta página cubre qué revisar en el disco, qué necesitas, los pasos, el problema de la energía y los límites.

> [!takeaways]
> - Un **disco de laptop de 2,5"** en una **caja USB** funciona como un disco USB para el servidor Android, si el celular tiene **OTG**.
> - **Revisa el disco primero** y guarda lo que aún tenga. Un disco viejo puede fallar.
> - La **energía** es el problema habitual: un disco duro puede pedir un **hub USB con alimentación**; los SSD gastan menos.
> - **No es una copia de seguridad**, y DogNAS no junta discos. En el plan Free gestiona hasta 64 GB; Pro usa el disco entero.

![Servidor DogNAS con un disco duro externo en una base USB, accedido desde el celular.](assets/photos/usb-drive.webp)

## Por qué reutilizar un disco de laptop

Cuando cambias el disco de la laptop por un SSD, el viejo suele ir al cajón. Todavía funciona y puede tener cientos de gigabytes. Si ya tienes el disco y una caja, el costo es casi cero, y ganas mucho más espacio que el almacenamiento interno de un celular viejo.

## Revisa el disco antes de confiar en él

1. **Conéctalo a una PC** dentro de la caja y mira que aparezca y lea con normalidad.
2. **Guarda lo que quieras conservar.** Probablemente lo formatearás.
3. **Mira su salud.** Hay herramientas gratuitas que leen los datos SMART del disco; muchos sectores reasignados o errores de lectura son motivo para usar otro disco.
4. **Borra tus datos antiguos.** Un formateo rápido puede no borrar todo. Si el disco tenía archivos personales, usa un formateo completo o una herramienta de borrado antes de que vaya a otro lugar.

## Qué necesitas

- Un **disco duro o SSD de laptop de 2,5"** que aún funcione.
- Una **caja o base USB** que coincida con la conexión del disco (la mayoría de los discos de laptop son SATA; los muy viejos pueden ser IDE).
- Un **celular o tableta Android con USB OTG**, y el cable o adaptador OTG correcto. Cómo comprobar el OTG de tu celular: mira las especificaciones, o conecta un adaptador y un disco y mira si la app Archivos lo muestra.
- **DogNAS** en ese Android, que será el servidor.
- Un **hub USB con alimentación**, si el disco no gira solo con la energía del celular.

## Qué formato usar

Formatea el disco en una PC. **exFAT** es buena opción para un disco con archivos grandes, porque no tiene el límite de 4 GB por archivo; **FAT32** es el más leído, pero no guarda un archivo mayor de 4 GB. Algunos dispositivos Android también leen **NTFS**, otros no, así que prueba el tuyo antes de llevar datos.

## Paso a paso

1. Pon el disco en la caja y confirma que aparece con normalidad en una PC.
2. Conecta la caja al Android con el cable OTG (por el hub con alimentación, si hace falta).
3. En DogNAS, elige el disco USB como el lugar donde se guardan los archivos y toca Iniciar.
4. Crea los perfiles y conecta los otros dispositivos con código QR y PIN.
5. Desde una computadora, usa una app de SFTP: [campos de FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

Desde entonces, el disco es el almacenamiento de tu servidor, al que llegas por el Wi-Fi de casa.

## Qué probamos y qué no

- **En uso diario:** nuestro propio servidor de casa, un Samsung Galaxy S20 FE, guarda los archivos en un disco duro de 500 GB. No medimos velocidad ni desgaste a lo largo del tiempo, así que míralo como un ejemplo que funciona, no como un benchmark.
- **Probado:** un disco USB de 128 GB en una TV box Android. El asistente del primer uso lo ofreció, y las transferencias tuvieron la misma velocidad que el almacenamiento interno de la caja, así que el disco no era el límite ([la prueba completa](/es/blog/tv-box-android-como-servidor-de-archivos/)).
- **No medido:** la duración del disco con el tiempo ni la velocidad en una ejecución larga. El resultado depende del dispositivo, de la caja y del disco, así que prueba antes de depender de él.

## ¿Disco duro o SSD?

Un **SSD** gasta menos energía, no hace ruido y no tiene partes móviles, lo que ayuda con el puerto de un celular. Un **disco duro** suele tener más espacio y es más probable que necesite un hub con alimentación. En ambos casos, el Wi-Fi y el Android suelen ser el cuello de botella, no el disco.

## Límites que debes conocer

- **Un disco, sin redundancia.** DogNAS no junta varios discos en un volumen y no hace copias por sí solo.
- **Siempre encendido.** Un disco que gira hace ruido y calor, y se desgasta. Colócalo donde eso no moleste.
- **Solo en el Wi-Fi de casa,** y la PC usa una app de SFTP, no una unidad de red de Windows.
- **Espacio.** El plan Free gestiona hasta 64 GB aunque el disco sea mayor. Pro, compra única y sin suscripción, usa el disco entero.
- **Retirada.** Detén el servidor antes de desconectar el disco.

> [!warning]
> Un disco viejo puede fallar sin aviso. Guarda una copia independiente de lo que no puedes reponer: [la regla 3-2-1 en casa](/es/blog/fotos-sin-depender-solo-de-la-nube-regla-3-2-1/).

## ¿Vale la pena?

Si ya tienes el disco y la caja, sí: el resultado es un servidor con mucho espacio para la familia. Si fueras a comprar todo nuevo, compara con un NAS o un SSD externo y lee [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/) para decidir.

## Preguntas frecuentes

?? ¿Puedo usar cualquier disco de laptop?
La mayoría de los discos duros y SSD SATA de 2,5" cabe en una caja USB. Revisa antes la conexión: las laptops muy viejas usaban otra.

?? ¿Necesito un hub con alimentación?
A menudo para un disco duro, porque el puerto del celular puede no dar corriente suficiente. Los SSD suelen gastar menos.

?? ¿Qué formato debo usar?
exFAT para archivos grandes, o FAT32 si no tienes archivos de más de 4 GB. Algunos dispositivos también leen NTFS, otros no.

?? ¿Es más rápido que el almacenamiento interno del celular?
No cuentes con eso. En nuestra prueba de la TV box, el disco igualó al almacenamiento interno, y el Wi-Fi y el dispositivo eran el límite.

?? ¿Puedo conectar varios discos y tener un volumen grande?
No. DogNAS no junta discos. Cada uno es un almacenamiento separado.

## Siguiente paso

Para montar el servidor, empieza por [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/). Si la idea es nueva, lee [qué es un NAS y para qué sirve en casa](/es/blog/que-es-un-nas-y-para-que-sirve-en-casa/).
