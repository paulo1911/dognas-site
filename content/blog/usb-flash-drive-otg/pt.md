---
slug: hd-ou-pendrive-na-rede-wifi-com-android-otg
title: "HD ou pendrive na rede Wi-Fi com um Android antigo (OTG)"
summary: Um pendrive ou HD não tem Wi-Fi, mas um Android com OTG pode compartilhá-lo com todos os aparelhos da casa. O que você precisa, os passos, os nossos números e os limites.
meta_title: HD ou pendrive na rede Wi-Fi com Android antigo (OTG) | DogNAS
meta_description: Deixe um pendrive ou HD externo acessível no Wi-Fi de casa usando um Android com USB OTG e o DogNAS: o que você precisa, os passos, as velocidades reais e os limites.
pillar: storage
tags: [hd na rede wifi, pendrive na rede wifi, hd externo wifi, usb otg, pendrive android, android nas, servidor de arquivos]
cover: assets/blog/usb-flash-drive-otg/cover-pt.webp
cover_alt: Ilustração de um HD ao lado da tela do servidor DogNAS
social_image: assets/blog/usb-flash-drive-otg/social-pt.jpg
cta: server
related: [old-laptop-hdd, raid-is-not-backup, old-android-server, tv-box-server, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-04
updated: 2026-12-04
---
**Um pendrive ou HD não tem Wi-Fi, mas um celular Android com USB OTG pode compartilhá-lo com todos os aparelhos da casa.** O celular é o servidor e o disco é onde ele guarda os arquivos; os outros aparelhos os alcançam pelo Wi-Fi de casa. Esta página cobre o que você precisa, os passos, os números que medimos no nosso servidor e onde isso para.

> [!takeaways]
> - O **OTG** deixa o celular agir como anfitrião de um aparelho USB. A maioria dos celulares tem, mas nem todos.
> - Sozinho, o Android só deixa **ler e copiar** do disco. Com o **DogNAS**, a pasta do disco é compartilhada no seu Wi-Fi.
> - O **nosso servidor** guarda os arquivos num **HD de 500 GB** ligado a um Galaxy S20 FE. De um Mac em Wi-Fi 5 GHz, um arquivo grande andou a cerca de **27 a 36 MB/s**.
> - **Não é backup**, e um pendrive não foi feito para escrita constante. Mantenha uma segunda cópia.

## O que é OTG

USB OTG (*On-The-Go*) é o que permite ao celular ser o "computador" de um aparelho USB. Sem ele, a porta só carrega o celular e passa arquivos para um PC. Com ele, o celular lê um pendrive, um leitor de cartões ou um disco externo.

Confira o seu antes de comprar qualquer coisa: veja as especificações do celular, ou ligue um adaptador e um disco e veja se o app Arquivos o mostra. Alguns celulares básicos não têm OTG.

## Pendrive ou HD?

| | Pendrive | HD ou SSD num case |
|---|---|---|
| Espaço | Pequeno a médio | Grande (centenas de GB ou mais) |
| Energia vinda do celular | Costuma bastar | Um HD pode pedir hub com alimentação; um SSD gasta menos |
| Uso constante | Não foi feito para isso | Melhor, principalmente o SSD |

Para um compartilhamento pequeno e ocasional, um pendrive basta. Para as fotos e arquivos da família, um HD ou SSD é a melhor escolha: [veja como reaproveitar o disco de um notebook antigo](/pt/blog/reaproveitar-hd-de-notebook-como-armazenamento/).

## O que você precisa

- Um **pendrive ou disco externo**. FAT32 e exFAT são os formatos mais seguros para Android; alguns aparelhos também leem NTFS, outros não. O FAT32 não guarda um arquivo maior que 4 GB.
- Um **adaptador OTG** que combine com a porta do celular (USB-C ou micro-USB), ou um disco com esse conector.
- Um **carregador ou hub com alimentação**. A porta fica ocupada pelo disco, então use um adaptador que também receba energia, ou deixe o celular carregado antes.
- O **DogNAS** no Android que será o servidor.

## Como colocar na rede Wi-Fi

1. **Ligue o disco** com o adaptador OTG e confirme que o app Arquivos o mostra.
2. **Instale o DogNAS** e, no assistente do primeiro uso, escolha **"Cartão SD ou pendrive"**, depois escolha uma pasta no disco.
3. **Toque em Iniciar.** O servidor agora guarda os arquivos no disco.
4. **Conecte um celular** ao DogNAS Client com o QR Code e o PIN do perfil.
5. **Conecte um computador** com um app de SFTP. [Este guia mostra os campos do FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

No Android 11 ou mais novo, o DogNAS pode oferecer liberar o acesso a todos os arquivos para gravar direto na pasta, em vez de passar pelo seletor de arquivos do Android. Em cartão SD ou disco USB, cada arquivo é gravado quando termina de chegar.

## O que testamos e o que não testamos

- **Em uso diário:** o nosso próprio servidor de casa, um Galaxy S20 FE, guarda os arquivos num HD de 500 GB. Em Wi-Fi 5 GHz, um Mac enviou 1 GB em 31 s e 2 GB em 59 s, e baixou 2 GB em 66 s. [Os números completos estão no guia do HD de notebook](/pt/blog/reaproveitar-hd-de-notebook-como-armazenamento/). Cada número é de uma execução só, então use como referência.
- **Testado:** um HD USB de 128 GB numa TV box Android ([o teste completo](/pt/blog/tv-box-android-como-servidor-de-arquivos/)), e um celular Android 7 com cartão SD.
- **Ainda não testado por nós:** um pendrive pequeno num celular por um adaptador OTG. Ele usa a mesma opção de disco, mas o resultado depende do celular, do adaptador e do pendrive, então não prometemos velocidade.

## Limites que você deve conhecer

- **Wi-Fi só em casa.** O disco é alcançado na sua rede doméstica, não de fora.
- **Sem unidade de rede no Windows.** O DogNAS fala só SFTP, então o PC usa um app de SFTP.
- **Energia.** Alguns discos pedem mais corrente do que a porta do celular dá. Um hub com alimentação é mais seguro.
- **Espaço.** O plano Free gerencia até 64 GB mesmo que o disco seja maior; o Pro, compra única, usa o disco inteiro.
- **Desgaste e velocidade.** Pendrives são lentos em muitas gravações pequenas e não foram feitos para uso ininterrupto.
- **Retirada.** Pare o servidor antes de tirar o disco.

> [!warning]
> Um disco pode falhar ou se perder sem aviso, e ter o disco no Wi-Fi não é backup. Mantenha uma segunda cópia do que não dá para repor: [RAID não é backup, e o que fazer no lugar](/pt/blog/raid-nao-e-backup-nas-domestico-sem-raid/).

## Perguntas frequentes

?? Posso ligar um pendrive em qualquer celular Android?
Só se o celular tiver USB OTG e você tiver o adaptador certo. Muitos têm, mas nem todos.

?? O disco ganha um Wi-Fi próprio?
Não. O celular com o DogNAS é o servidor, e o disco guarda os arquivos. Os outros aparelhos os alcançam pelo celular, no Wi-Fi de casa.

?? Qual formato o disco deve ter?
FAT32 ou exFAT são os mais seguros. O FAT32 não guarda arquivos acima de 4 GB. Alguns aparelhos leem NTFS, outros não.

?? Posso deixar o celular carregando ao mesmo tempo?
Só com um adaptador ou hub que tenha entrada de energia, porque o disco usa a única porta do celular.

?? Qual é a velocidade?
No nosso servidor com HD de 500 GB e Wi-Fi 5 GHz, um Mac moveu um arquivo grande a cerca de 27 a 36 MB/s. Um pendrive num celular depende do pendrive, do adaptador e do celular.

## Próximo passo

Se você tem um disco e um Android antigo, comece por [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/). Quer saber para que serve o servidor? Leia [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
