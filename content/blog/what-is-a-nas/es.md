---
slug: que-es-un-nas-y-para-que-sirve-en-casa
title: ¿Qué es un NAS y para qué sirve en casa?
summary: Un NAS es un almacenamiento que vive en tu red doméstica. Qué es, para qué sirve, en qué se diferencia de un disco externo y de la nube, y dónde encaja un Android viejo.
meta_title: ¿Qué es un NAS? Guía en palabras simples para el hogar | DogNAS
meta_description: Qué es un NAS, para qué sirve en casa, en qué se diferencia de un disco duro externo y de la nube, y qué revisar antes de elegir uno.
pillar: storage
tags: [qué es un nas, nas doméstico, almacenamiento en red, servidor de archivos, servidor nas, home lab]
cover: assets/blog/what-is-a-nas/cover-es.webp
cover_alt: Ilustración de un disco duro junto a la pantalla del servidor DogNAS
social_image: assets/blog/what-is-a-nas/social-es.jpg
cta: server
related: [nas-vs-android, home-nas, old-android-server, photos-3-2-1]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Un NAS (*network-attached storage*, almacenamiento conectado a la red) es un almacenamiento que vive en tu red doméstica en lugar de estar enchufado a una sola computadora. Celulares, PC y televisores del mismo Wi-Fi guardan y buscan archivos en él, sin una cuenta de nube de por medio. Esa es toda la idea; el resto de esta página explica para qué sirve, qué no es y cómo elegir.

> [!takeaways]
> - Un NAS es **almacenamiento en tu red**: un solo lugar para los archivos al que llegan todos los dispositivos de la casa.
> - Frente a un disco externo es **compartido y está siempre encendido**; frente a la nube es **tuyo y sin mensualidad**, pero tú lo cuidas.
> - **Un NAS no es una copia de seguridad.** Guarda tus archivos; una copia independiente los protege.
> - No necesitas una caja comprada hecha: un **Android viejo** hace el trabajo básico.

## Qué es un NAS, en palabras simples

Piensa en un disco duro con una computadora pequeña acoplada. El disco guarda los archivos; la computadora pequeña los ofrece por la red, y cualquier dispositivo autorizado los abre, guarda o borra como si el disco estuviera al lado. El "idioma" con que los dispositivos conversan es un protocolo de uso compartido, como SMB o SFTP ([los cuatro más comunes, comparados](/es/blog/sftp-smb-nfs-webdav-que-protocolo-nas-casero/)).

## Para qué sirve un NAS en casa

- **Un solo lugar para las fotos y videos de la familia,** en vez de repartidos en varios celulares.
- **Pasar archivos entre dispositivos** sin cables y sin enviártelos a ti mismo.
- **Liberar espacio en un celular lleno,** después de comprobar que los archivos están en el NAS.
- **Guardar documentos en casa,** lejos de un plan mensual de almacenamiento.
- **Recibir archivos de otros dispositivos,** como cámaras y scripts que envían por la red.

## NAS, disco externo y nube

| | Disco duro externo | NAS | Almacenamiento en la nube |
|---|---|---|---|
| Dónde están los archivos | En un disco que enchufas | En tu red doméstica | En los servidores de una empresa |
| Quién llega a ellos | La computadora a la que está conectado | Todo dispositivo autorizado de la red | Cualquier dispositivo con la cuenta e internet |
| Costo mensual | Ninguno | Ninguno por el servicio | Suele ser una suscripción por encima de un tramo gratis |
| Siempre disponible | Solo mientras está conectado | Mientras el NAS esté encendido | Mientras tengas internet y cuenta |
| Quién lo cuida | Tú | Tú | La empresa |

Ninguno de los tres es una copia de seguridad por sí solo. [Fotos sin depender solo de la nube: la regla 3-2-1 en casa](/es/blog/fotos-sin-depender-solo-de-la-nube-regla-3-2-1/) explica cuántas copias, en qué y dónde.

## Tipos de NAS

- **Una caja comprada hecha,** con uno o más discos, normalmente con RAID y un panel web. Es la opción más completa y la más cara.
- **Una PC que armas o reutilizas,** con un sistema de NAS. Es flexible, da trabajo y gasta energía.
- **Una placa pequeña,** como una computadora de placa única con un disco. Es barata, y la configuración corre por tu cuenta.
- **Un celular o tableta Android viejo** con una app de servidor de archivos. No cuesta nada si ya tienes uno, y tiene límites reales. [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/) los compara con honestidad.

## Qué revisar antes de elegir

1. **Cuánto espacio necesitas,** contando fotos y videos, que crecen más rápido.
2. **Qué protocolo hablan tus dispositivos.** Una PC con Windows prefiere SMB; una app de celular puede conocer solo un protocolo.
3. **Qué es el RAID y qué no es.** El RAID mantiene el NAS funcionando si falla un disco; no recupera un archivo borrado ni protege contra un incendio o un robo.
4. **Ruido, calor y electricidad,** porque el NAS está encendido todo el día.
5. **Acceso fuera de casa.** Muchas cajas lo ofrecen; aumenta el riesgo, así que decide si lo quieres.

> [!warning]
> Un NAS es almacenamiento, no una copia de seguridad. Los discos fallan, los archivos se borran por error y las casas tienen imprevistos. Guarda una copia independiente de lo que importa.

## Dónde encaja DogNAS

DogNAS convierte un **celular o tableta Android (7.0 o más nuevo)** en un pequeño servidor de archivos en tu Wi-Fi de casa. El resumen honesto:

- **Hace:** guardar y servir archivos en casa, emparejar celulares con código QR y PIN, dar a cada persona un perfil con sus propias carpetas y accederse desde una PC con una app de SFTP.
- **No hace:** RAID, juntar discos, hablar SMB, NFS ni WebDAV, ni funcionar fuera de tu Wi-Fi de casa.

Para fotos, documentos y pasar archivos en casa, alcanza. Para RAID, una unidad de red de Windows o mucha gente viendo contenido a la vez, un NAS comprado hecho es la herramienta mejor.

## Preguntas frecuentes

?? ¿Un NAS necesita internet?
No. Funciona en tu red doméstica. Internet solo importa si eliges acceder desde fuera, lo que aumenta el riesgo.

?? ¿Un NAS es lo mismo que la nube?
No. El NAS es almacenamiento en casa, tuyo, que tú cuidas; la nube es almacenamiento en los servidores de una empresa, normalmente de pago por encima de un tramo gratis.

?? ¿Necesito RAID?
Para empezar, no. El RAID ayuda a que el NAS siga funcionando cuando falla un disco, pero no es una copia de seguridad. Una copia independiente importa más.

?? ¿Un celular viejo puede ser un NAS?
Para archivos en casa, sí, con límites. No tiene RAID y depende de que el dispositivo siga encendido. Mira [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/).

?? ¿Qué diferencia hay entre un NAS y un disco duro externo?
El disco externo atiende una computadora a la vez y solo mientras está conectado. El NAS atiende a todo dispositivo autorizado de la red y está siempre encendido.

## Siguiente paso

Si tienes un Android viejo en un cajón, [este paso a paso](/es/blog/convertir-android-viejo-en-servidor-de-archivos/) te lleva de la instalación al primer archivo. Si aún dudas, lee [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/).
