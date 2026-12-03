---
slug: copiar-fotos-del-celular-a-tu-servidor-automaticamente
title: Copia las fotos del celular a tu propio servidor, automáticamente y sin nube
summary: Cómo DogNAS Client copia las fotos y videos de tu Android a un servidor tuyo, en casa, cada cierto tiempo; qué hace, qué no hace y cómo activarlo.
meta_title: Copiar fotos del celular a tu servidor, sin nube | DogNAS
meta_description: ¿Fotos llenando tu Android? DogNAS Client copia las fotos y videos nuevos a tu servidor en casa por Wi-Fi, sin nube. Cómo configurarlo y qué no hace.
pillar: storage
tags: [copia de fotos, fotos de android, servidor en casa, sin nube, copia automática, liberar espacio]
tested: Moto e20 · Android 11 · DogNAS Client 1.2.0 copiando a un servidor DogNAS 1.1.12 en un Moto G Play · 2026-12-02
cover: assets/blog/photo-auto-copy/cover-es.webp
cover_alt: Ilustración de un celular con una flecha sacando archivos junto a la pantalla del DogNAS Client
social_image: assets/blog/photo-auto-copy/social-es.jpg
cta: client
related: [free-phone-space, photos-3-2-1, google-storage-full, old-android-server, whatsapp-media]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-02
published: 2026-12-02
updated: 2026-12-02
---
**DogNAS Client puede copiar por sí solo las fotos y videos de tu Android a un servidor DogNAS en casa**, cada pocas horas, por tu Wi-Fi y sin ninguna cuenta de nube de por medio. Eliges los álbumes, activas la opción una vez y las fotos nuevas pasan a tu propio servidor. Es una copia, no una caja fuerte: añade archivos al servidor y nunca borra nada del celular.

> [!takeaways]
> - La copia automática es una función **Pro** de DogNAS Client (compra única, sin suscripción) y **solo funciona en Android**. Enviar archivos a mano sigue siendo gratis.
> - Se ejecuta cada unas 6 horas en segundo plano, o cuando tocas "Copiar ahora", y por defecto solo con Wi-Fi.
> - **Nunca borra** nada del celular ni del servidor y **no restaura**. Tú decides cuándo liberar espacio.
> - Por sí sola no es un respaldo. Guarda una segunda copia de lo que no puedas reemplazar.

## Qué hace, en pocas palabras

Vinculas el celular con un servidor DogNAS (un [Android viejo sirve como servidor de archivos](/es/blog/convertir-android-viejo-en-servidor-de-archivos/)). En el Client abres **Copia de seguridad**, eliges los álbumes (o dejas todos) y activas **Copiar fotos automáticamente**. A partir de ahí el celular revisa cada cierto tiempo si hay fotos o videos que el servidor aún no tiene y los envía.

Lo que obtienes:

- **Una rutina por DogNAS.** Cada servidor vinculado tiene sus propios ajustes y su propio contador.
- **Álbumes o carpetas.** Elige álbumes concretos o añade carpetas normales (por ejemplo, la de una app de cámara). Los archivos nuevos de ellas van a `Backup/<nombre del celular>/<carpeta>` en tu servidor.
- **Solo lo nuevo, si quieres.** "Incluir fotos que ya están en el móvil" decide si la primera ejecución también envía las que ya tienes.
- **Condiciones bajo tu control.** Solo Wi-Fi (por defecto), solo mientras carga, videos activados o desactivados.
- **Una pantalla de estado** con la última ejecución, cuántos archivos se copiaron y cuántos esperan.

## Paso a paso

Necesitas un servidor DogNAS en casa, encendido, y DogNAS Client 1.2.0 o más nuevo en el celular Android. La copia automática requiere el plan Pro; el resto del Client es gratis.

1. **Vincula el celular con el servidor.** Abre DogNAS Client, toca Escanear código QR, apunta la cámara al código QR del servidor y escribe el PIN de 4 dígitos.
2. **Abre Copia de seguridad** desde la tarjeta del DogNAS en la pantalla de inicio del Client.
3. **Elige primero los álbumes.** Toca Álbumes. Android pide permiso para leer fotos y videos: permítelo. Marca el álbum que quieras o deja "Todos los álbumes".
4. **Decide qué hacer con las fotos que ya existen.** Deja "Incluir fotos que ya están en el móvil" activado si quieres que la primera ejecución envíe también tu biblioteca actual.
5. **Activa "Copiar fotos automáticamente".** Deja "Solo con Wi-Fi" activado, salvo que tengas un plan de datos generoso.
6. **Toca "Copiar ahora"** para ejecutarla una vez y verla funcionar. El estado muestra el número de archivos copiados.
7. **Comprueba en el servidor.** Abre la lista de archivos del Client, entra en la carpeta de destino y abre algunos archivos. Para los álbumes, la carpeta predeterminada se llama `Fotos do celular` (el nombre está en portugués sea cual sea el idioma de la app), como en la captura de abajo.

![Pantalla Copia de seguridad de DogNAS Client con la copia automática activada, solo Wi-Fi, fotos y videos y un álbum seleccionado.](assets/blog/photo-auto-copy/settings-es.webp)

![Las fotos copiadas en el servidor DogNAS, en miniaturas, en el explorador de archivos del Client.](assets/blog/photo-auto-copy/grid-es.webp)

## Qué probamos y qué no

Lo ejecutamos en celulares reales, con fotos de prueba generadas, nunca personales. El Client en un Moto e20 (Android 11) copió a un servidor DogNAS en un Moto G Play (Android 7.1). En rondas anteriores usamos también un Moto G Play y un Moto G100 (Android 12) como celulares: ejecución en segundo plano con la app cerrada, varias rondas encadenadas, sin duplicados tras reinstalar la app, reanudación de un archivo enviado a medias y un servidor inaccesible sin bloquear a otro.

**Aún no probamos:** Android 14 o más nuevo, una ejecución larga con batería sin cargador y una ejecución real sin intervención cada 6 horas. Los fabricantes también limitan el trabajo en segundo plano: Android puede retrasar una ejecución por horas si el celular está inactivo o con poca batería. Si lo necesitas ya, toca "Copiar ahora".

> [!warning]
> La primera copia de una biblioteca grande se reparte en varias ejecuciones: como máximo 300 archivos entran en la cola por ronda, así que miles de fotos tardan algunas rondas. En celulares viejos y con Wi-Fi lento la velocidad es modesta: en nuestras pruebas un video de 2 GB tardó cerca de una hora entre dos celulares viejos.

## Límites que debes conocer

- **Mismo servidor y mismo Wi-Fi.** El celular tiene que alcanzar el DogNAS. Fuera de casa, la ejecución termina como "sin conexión" y vuelve a intentarlo más tarde.
- **Una foto guardada de nuevo por otra app es un archivo nuevo.** Se copia otra vez. Si ya existe en el servidor un archivo con el mismo nombre, se conservan los dos (`foto (1).jpg`); nada se reemplaza.
- **Ediciones.** Un archivo que editas y guardas se convierte en una versión nueva en el servidor; la anterior sigue ahí.
- **Sin borrar, sin restaurar.** El servidor puede llenarse: revisa el espacio libre. Para traer una foto de vuelta al celular, cópiala desde el Client, a mano.
- **Solo Android.** En iPhone el Client no copia fotos por sí solo.
- **Plan gratis.** El plan gratis gestiona hasta 64 GB en el servidor. Pro libera todo el almacenamiento del aparato y, en el Client, esta copia automática.

## Para liberar espacio

Copiar es la primera mitad de liberar espacio. Cuando hayas comprobado que tus fotos están en el servidor, puedes borrarlas del celular por tu cuenta. No borres antes de abrir algunos archivos en el servidor y comparar las cantidades. Para la rutina completa, mira [cómo liberar espacio en el celular Android](/es/blog/como-liberar-espacio-en-el-celular-android/) y, para los archivos de WhatsApp, [esta guía](/es/blog/whatsapp-llenando-el-celular-liberar-espacio/).

## Es una copia, no una caja fuerte

Un servidor en casa es un lugar más para tus fotos, no el único. El disco puede fallar y la casa puede sufrir un incendio o un robo. La [regla 3-2-1 para fotos](/es/blog/fotos-sin-depender-solo-de-la-nube-regla-3-2-1/) explica cómo mantener una segunda copia en otro sitio. Si tu cuenta de nube está llena, mira [qué hacer cuando Google Fotos se llena](/es/blog/google-drive-fotos-lleno-guardar-en-casa/).

## Preguntas frecuentes

?? ¿Necesito nube o una cuenta?
No. La copia va de tu celular a tu servidor por el Wi-Fi de casa. No hay ninguna cuenta de por medio.

?? ¿Borra mis fotos del celular?
No. Solo copia. Borrar siempre depende de ti.

?? ¿Es gratis?
Enviar archivos a mano es gratis. La copia automática forma parte de Pro, una compra única, sin suscripción.

?? ¿Funciona en iPhone?
Todavía no. La copia automática es solo para Android.

?? ¿Esto es un respaldo?
Es una copia en un lugar que tú controlas. Un respaldo también necesita una segunda copia en otro sitio, y DogNAS no restaura nada por sí solo.

## Resumen

Instala DogNAS en un Android viejo, vincula tu celular, elige los álbumes y activa la copia automática. Comprueba la primera ejecución en el servidor, guarda una segunda copia de lo importante y borra del celular solo cuando estés seguro. DogNAS Client está en Google Play.
