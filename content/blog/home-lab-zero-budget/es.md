---
slug: home-lab-con-presupuesto-cero-android-viejo
title: Home lab con presupuesto cero: qué hace un Android viejo y qué no
summary: Un Android viejo es el primer nodo de un home lab, gratis: un servidor de archivos privado al que se accede por SFTP. Qué enseña, qué no hace y cuándo subir de nivel.
meta_title: Home lab barato con un Android viejo, presupuesto cero | DogNAS
meta_description: Empieza un home lab con el Android viejo que ya tienes: qué hace bien (servidor de archivos por SFTP), qué no hace (contenedores, RAID, SMB) y cuándo subir de nivel.
pillar: reuse
tags: [home lab, laboratorio doméstico, android viejo, servidor doméstico, sftp, servidor de archivos]
cover: assets/blog/home-lab-zero-budget/cover-es.webp
cover_alt: Ilustración de un celular con destellos de ideas junto a la pantalla del servidor DogNAS
social_image: assets/blog/home-lab-zero-budget/social-es.jpg
cta: server
related: [old-android-server, sftp-vs-smb, ip-changes-mdns, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
**Puedes empezar un home lab con el Android viejo del cajón, sin gastar nada, siempre que le pidas el trabajo correcto: un servidor de archivos privado al que se accede por SFTP.** Enseña habilidades reales (redes, SSH, scripts, copias) y se detiene donde empiezan los contenedores, el RAID y las unidades de red de Windows. Esta página lista los dos lados para que no pierdas un fin de semana.

> [!takeaways]
> - **Hace:** guardar archivos en casa, emparejarse con código QR y PIN y responder SFTP a una PC, a un script o a una herramienta como rclone.
> - **No hace:** ejecutar contenedores o máquinas virtuales, juntar discos (sin RAID), hablar SMB, NFS o WebDAV, ni funcionar fuera de tu Wi-Fi de casa.
> - **Cuesta:** nada, si ya tienes el celular, un cargador y tu Wi-Fi.
> - **Es un primer nodo, no una caja fuerte:** guarda una segunda copia de todo lo que no puedes reponer.

## Qué es un home lab

Un home lab es un rincón de tu red donde pruebas cosas: un servidor, un script, una forma nueva de guardar archivos. Estás ahí para aprender, así que romper algo forma parte del plan. Por eso un Android viejo es un buen punto de partida: es gratis, silencioso y difícil de dañar.

## Qué puede ser un Android viejo en tu laboratorio

- **Un servidor de archivos.** [DogNAS lo convierte en uno](/es/blog/convertir-android-viejo-en-servidor-de-archivos/): elige dónde viven los archivos y toca Iniciar.
- **Un destino para tus scripts.** Todo lo que habla SFTP puede enviarle archivos: un script en la PC, una cámara que sube por la red o una herramienta como rclone. [Esta guía muestra los campos en FileZilla, WinSCP, Cyberduck y rclone](/es/blog/acceder-a-dognas-con-filezilla-winscp-cyberduck-rclone/).
- **Una forma de aprender lo básico.** Conoces SSH y SFTP, entiendes por qué [la IP de un servidor cambia y cómo resolverlo](/es/blog/ip-del-servidor-casero-cambia-android-mdns/) y comparas protocolos con [SFTP, SMB, NFS y WebDAV lado a lado](/es/blog/sftp-smb-nfs-webdav-que-protocolo-nas-casero/).

## Qué no hace

| Quieres | Android viejo con DogNAS |
|---|---|
| Guardar y servir archivos en casa | Sí |
| Recibir archivos de un script o una cámara por SFTP | Sí |
| Ejecutar contenedores o máquinas virtuales | No, es un servidor de archivos |
| Duplicar discos (RAID) o juntarlos en un volumen | No |
| Aparecer como unidad de red de Windows (SMB) | No, usas una app de SFTP |
| Acceder desde fuera de casa | No, solo en el Wi-Fi de casa |
| Funcionar meses seguidos sin que nadie lo mire | Aún no lo hemos medido |

La última fila es honesta: no hemos publicado una ejecución larga sin supervisión, así que no prometemos cómo se comporta un celular semanas enchufado. La batería y el calor forman parte del diseño.

## Tu primer fin de semana, paso a paso

1. **Elige el celular.** Android 7.0 o más nuevo, con cargador.
2. **Instala el servidor** y elige dónde viven los archivos (el dispositivo, una tarjeta SD o una memoria USB con OTG).
3. **Empareja un celular** con DogNAS Client por código QR y PIN.
4. **Conecta una computadora** con una app de SFTP y copia una carpeta.
5. **Fija la dirección.** Reserva la IP del celular en el router para que deje de moverse.
6. **Prueba un script.** Usa rclone o `sftp` para enviar una carpeta desde la terminal.

Listo: un laboratorio funcionando por el precio de un cargador.

## Cuándo subir de nivel

Cuando quieras contenedores, RAID, SMB o acceso desde fuera, una PC vieja o un NAS comprado hecho es la herramienta mejor: mira [NAS tradicional o servidor Android](/es/blog/nas-tradicional-o-servidor-android/). El Android no se desperdicia: puede quedarse como un segundo nodo, pequeño.

> [!warning]
> Un laboratorio es un lugar para romper cosas, y el almacenamiento de un celular puede fallar. Guarda una copia independiente de lo que no puedes reponer: [la regla 3-2-1 en casa](/es/blog/fotos-sin-depender-solo-de-la-nube-regla-3-2-1/).

## Preguntas frecuentes

?? ¿Se puede ejecutar Docker en un Android viejo con DogNAS?
No. DogNAS es un servidor de archivos, no un lugar para ejecutar contenedores o máquinas virtuales. Para eso necesitas una PC o una placa pequeña.

?? ¿Un Android viejo basta para un primer home lab?
Para aprender archivos, SFTP, direcciones y scripts, sí. No basta para RAID, SMB o servicios que deben funcionar todo el día sin que nadie los mire.

?? ¿Puedo acceder desde fuera de casa?
No. DogNAS funciona en tu Wi-Fi de casa y no ofrece acceso remoto.

?? ¿Cuánto cuesta?
Nada, si ya tienes el celular y un cargador. Una memoria USB o una tarjeta SD es opcional, para tener más espacio.

?? ¿Necesito saber Linux?
No. DogNAS se configura en la app. Una app de SFTP o una terminal solo hacen falta si quieres conectar desde una computadora o hacer scripts.

## Siguiente paso

Empieza por [cómo convertir un Android viejo en un servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/). Si la idea es nueva, lee [qué es un NAS y para qué sirve en casa](/es/blog/que-es-un-nas-y-para-que-sirve-en-casa/).
