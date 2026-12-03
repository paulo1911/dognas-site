---
slug: como-liberar-espaco-no-celular-android
title: Como liberar espaço no celular Android sem perder suas fotos
summary: Limpe o que sobra no Android e leve fotos e vídeos para um lugar seguro fora do celular, sem pagar mensalidade de nuvem.
meta_title: Como liberar espaço no celular Android | DogNAS
meta_description: Dicas para liberar espaço no Android: cache, apps, duplicados, WhatsApp e como mandar fotos e vídeos para um servidor seu em casa, sem nuvem.
pillar: storage
tags: [liberar espaço, armazenamento, android, fotos e vídeos]
cover: assets/blog/free-phone-space/cover-pt.webp
cover_alt: Ilustração de um celular com uma seta tirando arquivos ao lado da tela do DogNAS Client Lite
social_image: assets/blog/free-phone-space/social-pt.jpg
cta: client
related: [google-storage-full, old-android-server, pc-phone-transfer, cloud-subscription-savings, photo-auto-copy]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
"Armazenamento quase cheio" aparece sempre na hora errada: na festa, na viagem, quando você ia gravar um vídeo. A boa notícia é que dá para recuperar bastante espaço em poucos minutos, e para tirar do celular o que pesa mais sem perder nada.

## Comece pelo que é fácil

Os caminhos mudam conforme o fabricante e a versão do Android, mas as ideias são as mesmas:

- **Use a ferramenta do próprio Android.** Em Configurações, procure Armazenamento e a opção de liberar espaço. O app Files, do Google, também sugere o que apagar.
- **Limpe o cache dos apps** que mais ocupam espaço, em Configurações, Apps.
- **Desinstale o que você não usa.** Apps parados ocupam espaço e ainda se atualizam sozinhos.
- **Apague duplicados** e downloads antigos, como instaladores, PDFs e prints repetidos.
- **Revise o WhatsApp** e outros mensageiros: fotos, vídeos e áudios de grupos costumam ocupar gigabytes.

Isso recupera espaço, mas é provisório. As fotos e os vídeos continuam sendo o que mais pesa, e a pergunta passa a ser: para onde levar tudo isso?

## Levar fotos e vídeos para fora do celular

As opções mais comuns são a nuvem, o computador e um cartão ou disco externo. A nuvem é prática, mas o espaço é limitado e, depois dele, vem a mensalidade. Um servidor seu em casa resolve sem mensalidade: o celular manda os arquivos pelo Wi-Fi, e eles ficam guardados no seu armazenamento.

### Com o DogNAS

O DogNAS transforma um Android que está sobrando (7.0 ou mais recente) em um servidor de arquivos da casa. No seu celular, use o DogNAS Client (ou o mais leve DogNAS Client Lite), que é gratuito:

1. Instale o servidor no Android antigo e crie o seu perfil.
2. No celular que está sem espaço, abra o DogNAS Client, aponte a câmera para o QR Code do perfil e digite o PIN.
3. Envie as fotos e os vídeos para o DogNAS pela fila de transferências.
4. **Confira se os arquivos chegaram ao servidor** antes de apagar qualquer coisa do celular.

![Tela inicial do DogNAS Client Lite](assets/shots/pt/lite-home.webp)
![Fila de transferências no celular](assets/shots/pt/lite-transfers.webp)
![Arquivos do DogNAS no Client Lite](assets/shots/pt/lite-files.webp)

## Cuidados importantes

- **Confira antes de apagar.** Abra algumas fotos e vídeos no servidor antes de liberar o espaço do celular.
- **Mantenha uma cópia independente.** O DogNAS guarda os arquivos no armazenamento que você escolheu e não faz backup por conta própria. Para o que é insubstituível, tenha uma segunda cópia em outro lugar.
- **Só na sua rede.** O acesso é pelo Wi-Fi de casa, então o servidor precisa estar ligado e conectado quando você quiser enviar ou baixar.
- **Limite do plano Grátis.** O DogNAS gerencia até 64 GB; o Pro, compra única sem assinatura, libera o armazenamento inteiro do aparelho.

## Resumo

Limpe o cache, os apps e os duplicados, depois mande fotos e vídeos para um lugar seu. Se você ainda não tem onde guardar, [use um Android antigo como servidor de arquivos](/blog/transformar-android-antigo-em-servidor-de-arquivos/) e deixe o celular leve.

Se o aviso de espaço cheio vem do Google, veja também [como tirar tudo do Drive e do Fotos e guardar em casa](/pt/blog/google-drive-fotos-cheio-guardar-em-casa/).

Novo: [copie as fotos do celular para o seu servidor automaticamente](/pt/blog/copiar-fotos-do-celular-para-o-seu-servidor-automaticamente/) (DogNAS Client Pro, Android).
