---
slug: ip-del-servidor-casero-cambia-android-mdns
title: Servidor doméstico en Android: por qué cambia la IP y cómo resolverlo
summary: Por qué un celular que ejecuta un servidor doméstico recibe otra dirección, y tres salidas: reserva en el router, IP fija en el celular o descubrimiento por nombre (mDNS).
meta_title: La IP del servidor doméstico cambia: reserva DHCP y mDNS | DogNAS
meta_description: ¿Tu servidor doméstico dejó de conectar tras reiniciar el router? Por qué cambia la IP y cómo la reserva DHCP, la IP fija o mDNS lo resuelven en Android.
pillar: sftp
tags: [dhcp, ip fija, mdns, servidor doméstico, servidor android, home lab]
tested: Servidor DogNAS 1.1.12 en un EASYTECH E13 (Android 7.0) × DogNAS Client 1.2.0 en un Samsung Galaxy A01 Core (Android 10) · 2026-12-03
cover: assets/blog/ip-changes-mdns/cover-es.webp
cover_alt: Ilustración de una casa con una caja de almacenamiento junto a la pantalla del servidor DogNAS
social_image: assets/blog/ip-changes-mdns/social-es.jpg
cta: server
related: [sftp-clients, sftp-vs-smb, old-android-server]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Armaste un servidor doméstico en un Android viejo, todo funcionaba y, unos días después, el computador ya no lo encuentra. No se rompió nada: cambió la dirección del celular en tu red. Esta página explica por qué ocurre y las tres formas de lidiar con ello, incluido lo que probamos con DogNAS.

> [!takeaways]
> - El router reparte las direcciones (DHCP) y puede dar otra al celular tras un reinicio o una ausencia larga.
> - La salida más fiable para el PC o cualquier app SFTP es la **reserva DHCP** en el router: el celular recibe siempre la misma dirección.
> - Una **IP fija en el celular** también funciona, con una regla: elige una dirección fuera del rango DHCP del router.
> - El **descubrimiento por mDNS** permite que una app encuentre el servidor por nombre y no por dirección. DogNAS Client lo usa; las apps SFTP del PC no.

## Por qué cambia la dirección

Todo dispositivo en tu Wi-Fi necesita una dirección IP, y el router las reparte de un rango, normalmente por un tiempo limitado (una "concesión"). Cuando vence, o el router se reinicia, o el celular sale de la red un rato, el router puede darle otra. El programa que guardó la antigua sigue llamando a una puerta donde ya no vive nadie.

## Tres formas de lidiar con ello

### 1. Reserva DHCP en el router

Le dices al router: "este dispositivo (por su dirección de hardware) recibe siempre esta IP". Es la opción más limpia porque no se toca el celular. El nombre del menú varía según la marca ("reserva DHCP", "IP estática", "enlace de dirección"). Úsala cuando accedes al servidor desde un computador con FileZilla, WinSCP o Cyberduck, como en [cómo acceder a DogNAS con FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).

### 2. IP fija en el celular

En los ajustes de Wi-Fi del celular, abre las opciones avanzadas de la red y pon la IP en estática, con la dirección, la puerta de enlace (tu router) y la longitud del prefijo. Dos cuidados:

1. Elige una dirección **fuera** del rango DHCP del router, o dos dispositivos pueden acabar con la misma.
2. Una puerta de enlace o un prefijo equivocados dejan al celular sin red; si ocurre, vuelve a automático.

Lo hicimos en el servidor de prueba (un Android 7) y la nueva dirección se aplicó en pocos segundos. Funciona, pero pasas a gestionar una dirección a mano, y por eso muchos prefieren la reserva en el router.

### 3. Descubrimiento por nombre (mDNS)

mDNS es el sistema detrás de Bonjour y Avahi: los dispositivos se anuncian en la red local ("soy una impresora", "soy un servidor") y los demás los encuentran sin una lista central. El servidor DogNAS se anuncia así. Cuando la dirección guardada en DogNAS Client deja de responder, el Client busca el servidor en la red, lo reconoce por su identificador y se reconecta.

Lo que **no** hace: no ayuda a FileZilla, WinSCP ni a otra app SFTP de computador, porque no usan ese anuncio. Además es de "mejor esfuerzo": las redes que bloquean el tráfico entre dispositivos, como muchas redes de invitados o repetidores con aislamiento, pueden impedirlo.

## Qué probamos

Vinculamos un DogNAS Client (Android 10) con un servidor (Android 7) y luego cambiamos la IP del servidor de una dirección a otra en el mismo Wi-Fi, de modo que la dirección guardada en el Client dejó de responder.

| | Resultado |
|---|---|
| El Client abrió los archivos del servidor sin vincular de nuevo | Sí |
| Tiempo desde abrir la app hasta "Conectado", servidor en la dirección guardada | unos 6,5 a 7 s |
| Igual, servidor en una dirección nueva | unos 6,3 a 7,3 s |

Los tiempos incluyen el arranque de la app y la herramienta de medición, así que léelos como "sin diferencia notable", no como cifras exactas. Fue un par de dispositivos en una red doméstica. **No** probamos una red de invitados, un router con multicast bloqueado ni un iPhone.

> [!warning]
> Esto solo hace que DogNAS Client vuelva a encontrar el servidor. Para el computador, usa una reserva o una IP fija, y guarda una copia independiente de lo que importa: nada de esto es una copia de seguridad.

## ¿Cuál elegir?

- Usas el servidor también desde un **computador**: reserva DHCP.
- Solo usas el **celular**: no hay que hacer nada, el Client se reconecta solo en una red doméstica normal.
- Tu router no tiene reserva: IP fija en el celular, fuera del rango DHCP.

Siguiente paso: [convierte un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/), o mira [SFTP, SMB, NFS o WebDAV](/es/blog/sftp-smb-nfs-webdav-que-protocolo-nas-casero/) para entender por qué el computador necesita una app SFTP.

## Preguntas frecuentes

?? ¿La dirección vuelve a cambiar después de la reserva?
No, mientras la reserva siga en el router. Si restauras el router a los valores de fábrica, créala de nuevo.

?? ¿mDNS es lo mismo que un nombre ".local"?
Son parientes, pero no probamos conectar al servidor por un nombre ".local", así que no lo prometemos.

?? ¿Funciona fuera de casa?
No. Todo esto trata del Wi-Fi de casa: computador, celular y servidor en la misma red.

?? ¿El servidor tiene que estar enchufado?
Funciona mejor enchufado; si se detiene solo, revisa los ajustes de batería del celular.
