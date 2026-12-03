---
slug: sftp-smb-nfs-webdav-que-protocolo-nas-casero
title: SFTP, SMB, NFS o WebDAV: qué protocolo usar en un NAS doméstico
summary: Las cuatro formas en que un NAS doméstico comparte archivos, en palabras simples: para qué sirve cada una, dónde falla y qué usa DogNAS.
meta_title: SFTP, SMB, NFS o WebDAV en un NAS doméstico | DogNAS
meta_description: ¿SFTP, SMB, NFS o WebDAV para un NAS doméstico? Comparación corta de lo que hace cada protocolo, dónde encaja y cuál usa DogNAS.
pillar: sftp
tags: [sftp, smb, nfs, webdav, protocolos de nas, nas doméstico, nas casero, home lab]
cover: assets/blog/sftp-vs-smb/cover-es.webp
cover_alt: Ilustración de una caja de NAS frente a un celular junto a la pantalla del servidor DogNAS
social_image: assets/blog/sftp-vs-smb/social-es.jpg
cta: server
related: [sftp-explained, sftp-clients, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Un NAS solo sirve si tus dispositivos pueden hablar con él, y el "idioma" que usan es el protocolo para compartir archivos. En casa te encontrarás con cuatro: SMB, NFS, WebDAV y SFTP. Esta página explica cada uno en pocas líneas, dice dónde encaja y cuál usa DogNAS, con sus límites.

> [!takeaways]
> - **SMB** es la carpeta de red de Windows: la más cómoda de explorar desde un PC, pensada para una red doméstica de confianza.
> - **NFS** es el favorito en Linux y Unix: rápido y ligero, con poca seguridad incorporada.
> - **WebDAV** funciona por la web, así que un navegador o una app pueden usarlo: práctico, más lento con muchos archivos pequeños.
> - **SFTP** corre sobre SSH: cifrado, un solo puerto, y sirve cualquier app SFTP. **DogNAS usa solo SFTP.**

## Los cuatro protocolos en palabras simples

**SMB** (también llamado CIFS o "carpetas compartidas de Windows") es lo que hace aparecer una carpeta compartida en "Red" en Windows, y también funciona en Mac y Linux. Es la opción por defecto de la mayoría de los NAS de tienda, porque se abre como cualquier otra carpeta. Úsalo solo dentro de tu propia red.

**NFS** viene de Unix y Linux. Una carpeta del servidor se *monta* y parece un directorio local. Es rápido y ligero, por eso a la gente de home lab le gusta para contenedores y medios, pero confía en la red por defecto y no encaja de forma natural con Windows.

**WebDAV** es acceso a archivos sobre HTTP, el protocolo de la web. Por eso muchas apps y algunos navegadores pueden usarlo, y es fácil ponerlo detrás de una dirección web. Suele ser más lento que los otros cuando hay muchos archivos pequeños.

**SFTP** es la parte de transferencia de archivos de SSH, el mismo canal cifrado que se usa para administrar servidores. Necesita un puerto, cifra todo y tiene apps gratuitas para todos los sistemas. Lo que no hace es aparecer por sí solo como unidad de red: abres una app, te conectas y copias.

## Lado a lado

| | SMB | NFS | WebDAV | SFTP |
|---|---|---|---|---|
| Aparece como carpeta normal | Sí, en Windows, Mac y Linux | Sí, en Linux y Mac | A veces, depende de la app | No, usas una app |
| Cifrado por defecto | Depende de la versión y la configuración | No (configuraciones básicas) | Solo si se sirve por HTTPS | Sí |
| Mejor en | PCs de casa | Linux, contenedores, medios | Apps web | Celulares, cualquier sistema, scripts |
| Puertos que cuidar | Varios | Pocos | Puertos web | Uno |
| Uso doméstico típico | Explorar y abrir archivos desde el PC | Linux y home lab | Apps que esperan una dirección web | Enviar y traer archivos con seguridad |

## Entonces, ¿cuál usar?

- Quieres una carpeta que aparezca en el Explorador de archivos de Windows: **SMB**.
- Usas máquinas Linux o contenedores: **NFS**.
- Una app que ya usas solo entiende direcciones web: **WebDAV**.
- Quieres algo pequeño y cifrado que funcione desde el celular, el PC o un script: **SFTP**.

Muchos NAS de tienda ofrecen varios a la vez. Un celular que ejecuta un servidor de archivos es más sencillo, y eso es una concesión, no un defecto.

## Qué usa DogNAS y qué significa

DogNAS habla **SFTP y nada más**: sin SMB, sin NFS y sin WebDAV. En la práctica:

1. En el celular, usa DogNAS Client (se vincula con código QR y PIN).
2. En un PC o Mac, usa una app SFTP gratuita como FileZilla, WinSCP o Cyberduck. Los pasos están en [cómo acceder a DogNAS con FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).
3. El servidor no aparece en "Red" en Windows ni en el Finder, y se accede por el Wi-Fi de casa, no desde internet.

> [!warning]
> Si necesitas una unidad de red de Windows, un reproductor de medios que solo lee SMB o NFS, o RAID, un NAS tradicional es la herramienta mejor. La comparación está en [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/).

Para fotos, documentos y pasar archivos entre el celular y el computador, SFTP basta, y un Android viejo que ya tienes hace el trabajo. [Qué es SFTP](/es/blog/que-es-sftp-acceder-servidor-android/) explica el protocolo con más detalle.

## Preguntas frecuentes

?? ¿SFTP es lo mismo que FTP?
No. FTP envía los datos sin cifrar; SFTP corre sobre SSH y cifra la conexión. Comparten parte del nombre y poco más.

?? ¿Se puede mapear un servidor SFTP como unidad de Windows?
No solo con Windows. Algunas herramientas de terceros pueden, pero quedan fuera de DogNAS, y el camino más simple es una app SFTP normal.

?? ¿SMB es inseguro?
Por sí mismo no, pero las versiones antiguas tuvieron problemas conocidos y está pensado para una red local de confianza. Mantenlo fuera de internet y usa una versión actual.

?? ¿Un protocolo de NAS es una copia de seguridad?
No. El protocolo solo decide cómo viajan los archivos. Guarda una copia independiente de lo que importa.

Siguiente paso: [convierte un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/) o mira [un NAS doméstico sin comprar un NAS](/es/blog/nas-casero-sin-comprar-un-nas/).
