---
slug: pendrive-no-android-otg-e-na-rede-wifi-com-dognas
title: Pendrive no Android: como usar com OTG e deixar na rede Wi-Fi com o DogNAS
summary: Um Android com USB OTG lê pendrive, e o DogNAS pode guardar os arquivos nele para outros aparelhos acessarem pelo Wi-Fi. O que você precisa, os passos e os limites.
meta_title: Pendrive no Android (OTG) e na rede Wi-Fi de casa | DogNAS
meta_description: Como usar um pendrive no Android com OTG e como deixá-lo acessível no Wi-Fi de casa com o DogNAS: o que você precisa, os passos e os limites.
pillar: storage
tags: [pendrive no android, otg, usb otg, pendrive na rede wifi, pen drive, android nas, servidor de arquivos]
cover: assets/blog/usb-flash-drive-otg/cover-pt.webp
cover_alt: Ilustração de um HD ao lado da tela do DogNAS Client Lite
social_image: assets/blog/usb-flash-drive-otg/social-pt.jpg
cta: server
related: [old-laptop-hdd, old-android-server, tv-box-server, what-is-a-nas]
status: review
translation_review: pending
created: 2026-12-03
updated: 2026-12-03
---
**Um celular Android com suporte a USB OTG lê pendrive, e com o DogNAS os arquivos dele ficam acessíveis aos seus outros aparelhos pelo Wi-Fi de casa.** O pendrive não ganha um chip de Wi-Fi: o celular é o servidor, e o pendrive é onde ele guarda os arquivos. Esta página explica o OTG, o que você precisa, os passos e onde ele para.

> [!takeaways]
> - O **OTG** deixa o celular ser o "computador" de um aparelho USB, como um pendrive. A maioria dos celulares tem, mas nem todos.
> - Sozinho, o Android deixa você **ler e copiar** do pendrive. Com o **DogNAS**, a pasta do pendrive é compartilhada no seu Wi-Fi.
> - Você precisa de um **adaptador OTG** (ou de um pendrive com plugue USB-C ou micro-USB) e de um **carregador** para o celular.
> - **Não é backup**, e o pendrive não foi feito para escrita pesada e constante. Mantenha uma segunda cópia.

## O que é OTG

USB OTG (*On-The-Go*) é o que deixa o celular ser o "computador" de um aparelho USB. Sem ele, a porta só carrega o celular e passa arquivos para um PC. Com ele, o celular lê um pendrive, um leitor de cartão ou um HD externo.

Confira o seu antes de comprar qualquer coisa: veja as especificações do celular, ou ligue um adaptador e um pendrive e veja se o app Arquivos o mostra. Alguns celulares básicos não têm OTG.

## O que você precisa

- Um **pendrive**. FAT32 e exFAT são os formatos mais seguros no Android; alguns aparelhos também leem NTFS, outros não. O FAT32 não guarda um arquivo único maior que 4 GB.
- Um **adaptador OTG** que combine com a porta do celular (USB-C ou micro-USB), ou um pendrive com esse plugue.
- Um **carregador**. A porta fica ocupada pelo pendrive, então use um adaptador ou hub que também aceite energia, ou deixe o celular carregado antes.
- O **DogNAS** no Android que será o servidor.

## Como deixar o pendrive na rede Wi-Fi

1. **Ligue o pendrive** com o adaptador OTG e confirme que o app Arquivos o mostra.
2. **Instale o DogNAS** e, no assistente do primeiro uso, escolha **"Cartão SD ou pendrive USB"**, depois escolha uma pasta no pendrive.
3. **Toque em Iniciar.** O servidor passa a guardar os arquivos no pendrive.
4. **Pareie um celular** com o DogNAS Client pelo QR Code e PIN do perfil.
5. **Conecte um computador** com um app de SFTP. [Este guia mostra os campos no FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

No Android 11 ou mais novo, o DogNAS pode oferecer a permissão de acesso a todos os arquivos, para escrever direto na pasta em vez de passar pelo seletor de arquivos do Android. Em cartão SD ou pendrive, cada arquivo é gravado quando termina de chegar.

## O que testamos e o que não testamos

- **Testado:** um HD USB de 128 GB numa TV box Android. O assistente do primeiro uso o ofereceu, e as transferências tiveram a mesma velocidade do armazenamento interno da caixa ([o teste completo](/pt/blog/tv-box-android-como-servidor-de-arquivos/)). Também rodamos o servidor num celular com Android 7 e cartão SD.
- **Ainda não testado por nós:** um celular com adaptador OTG e pendrive. Ele usa a mesma opção de unidade, mas o resultado depende do celular, do adaptador e do pendrive, então não prometemos velocidade.

## Limites que você deve conhecer

- **Só no Wi-Fi de casa.** O pendrive fica acessível na sua rede doméstica, não de fora.
- **Sem unidade de rede no Windows.** O DogNAS fala só SFTP, então o PC usa um app de SFTP.
- **Energia.** Alguns pendrives pedem mais corrente do que a porta do celular dá. Um hub com alimentação é mais seguro.
- **Desgaste e velocidade.** Pendrives são lentos em muitas gravações pequenas e não foram feitos para uso sem parar. Para algo maior ou sempre ligado, [um HD antigo de notebook num case USB](/pt/blog/reaproveitar-hd-de-notebook-como-armazenamento/) é mais robusto.
- **Retirada.** Pare o servidor antes de tirar o pendrive.

> [!warning]
> Um pendrive é fácil de perder e pode falhar sem aviso. Mantenha uma segunda cópia do que não dá para repor.

## Perguntas frequentes

?? Dá para ligar um pendrive em qualquer celular Android?
Só se o celular tiver suporte a USB OTG e você tiver o adaptador certo. Muitos têm, mas nem todos.

?? O pendrive ganha Wi-Fi próprio?
Não. O celular com o DogNAS é o servidor, e o pendrive guarda os arquivos. Os outros aparelhos os alcançam pelo celular, no Wi-Fi de casa.

?? Qual formato o pendrive deve ter?
FAT32 ou exFAT são os mais seguros. O FAT32 não guarda arquivos acima de 4 GB. Alguns aparelhos leem NTFS, outros não.

?? Dá para manter o celular carregando ao mesmo tempo?
Só com um adaptador ou hub que tenha entrada de energia, porque o pendrive usa a única porta do celular.

?? É mais rápido que o armazenamento interno do celular?
Não conte com isso. No nosso teste da TV box, um HD USB igualou o armazenamento interno; um pendrive num celular depende do pendrive, do adaptador e do celular.

## Próximo passo

Se você tem um pendrive e um Android antigo, comece por [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/). Quer entender para que serve o servidor? Leia [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
