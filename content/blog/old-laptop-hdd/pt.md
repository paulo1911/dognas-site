---
slug: reaproveitar-hd-de-notebook-como-armazenamento
title: Reaproveitar o HD (ou SSD) de um notebook antigo como NAS doméstico com um Android
summary: O disco que sobrou de um notebook pode virar o armazenamento de um servidor doméstico privado rodando num Android antigo. O que conferir, o que você precisa, os passos, a energia e os limites.
meta_title: Reaproveitar o HD de notebook como NAS doméstico | DogNAS
meta_description: Como reaproveitar um HD ou SSD de notebook como armazenamento de NAS doméstico com um Android: conferir o disco, case USB, OTG, energia, formato, passos e limites.
pillar: reuse
tags: [hd de notebook, reaproveitar hd antigo, case usb, usb otg, nas doméstico, android nas, armazenamento]
cover: assets/blog/old-laptop-hdd/cover-pt.webp
cover_alt: Ilustração de um HD ao lado da tela do servidor DogNAS
social_image: assets/blog/old-laptop-hdd/social-pt.jpg
cta: server
related: [old-android-server, usb-flash-drive-otg, nas-vs-android, home-nas, tv-box-server, sftp-clients]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
**Sim: o HD ou SSD de um notebook antigo pode ser o armazenamento de um NAS doméstico rodando num Android antigo.** Coloque o disco num case USB, ligue num Android com suporte a USB OTG, diga ao DogNAS que guarde os arquivos ali, e os outros aparelhos o alcançam pelo Wi-Fi. Esta página cobre o que conferir no disco, o que você precisa, os passos, o problema da energia e os limites.

> [!takeaways]
> - Um **disco de notebook de 2,5"** num **case USB** funciona como um disco USB para o servidor Android, se o celular tiver **OTG**.
> - **Confira o disco primeiro** e salve o que ainda estiver nele. Um disco antigo pode falhar.
> - A **energia** é o problema comum: um HD pode pedir um **hub USB com alimentação**; SSDs gastam menos.
> - **Não é backup**, e o DogNAS não junta discos. No plano Free ele gerencia até 64 GB; o Pro usa o disco inteiro.

![Servidor DogNAS com um HD externo num dock USB, acessado pelo celular.](assets/photos/usb-drive.webp)

## Por que reaproveitar um disco de notebook

Quando você troca o disco do notebook por um SSD, o antigo costuma ir para a gaveta. Ele ainda funciona e pode ter centenas de gigabytes. Se você já tem o disco e um case, o custo é quase zero, e você ganha bem mais espaço do que o armazenamento interno de um celular antigo.

## Confira o disco antes de confiar nele

1. **Ligue num PC** dentro do case e veja se ele aparece e lê normalmente.
2. **Salve o que quiser guardar.** Você provavelmente vai formatá-lo.
3. **Veja a saúde dele.** Ferramentas gratuitas leem os dados SMART do disco; muitos setores realocados ou erros de leitura são motivo para usar outro disco.
4. **Apague os seus dados antigos.** Uma formatação rápida pode não apagar tudo. Se o disco tinha arquivos pessoais, use formatação completa ou uma ferramenta de apagamento antes de ele ir para outro lugar.

## O que você precisa

- Um **HD ou SSD de notebook de 2,5"** que ainda funcione.
- Um **case ou dock USB** que combine com a conexão do disco (a maioria dos discos de notebook é SATA; os bem antigos podem ser IDE).
- Um **celular ou tablet Android com USB OTG**, e o cabo ou adaptador OTG certo. [Como o OTG funciona, como conferir o seu e o passo a passo completo para pendrive ou HD](/pt/blog/hd-ou-pendrive-na-rede-wifi-com-android-otg/).
- O **DogNAS** nesse Android, que será o servidor.
- Um **hub USB com alimentação**, se o disco não girar só com a energia do celular.

## Qual formato usar

Formate o disco num PC. O **exFAT** é uma boa escolha para um disco com arquivos grandes, porque não tem o limite de 4 GB por arquivo; o **FAT32** é o mais lido, mas não guarda um arquivo maior que 4 GB. Alguns aparelhos Android também leem **NTFS**, outros não, então teste o seu antes de levar dados para lá.

## Passo a passo

1. Coloque o disco no case e confirme que ele aparece normalmente num PC.
2. Ligue o case ao Android com o cabo OTG (pelo hub com alimentação, se precisar).
3. No DogNAS, escolha o disco USB como o lugar onde os arquivos ficam e toque em Iniciar.
4. Crie os perfis e conecte os outros aparelhos com QR Code e PIN.
5. Do computador, use um app de SFTP: [campos do FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

Daí em diante, o disco é o armazenamento do seu servidor, alcançado pelo Wi-Fi de casa.

## O que testamos e o que não testamos

- **Em uso diário:** o nosso próprio servidor de casa, um Samsung Galaxy S20 FE, guarda os arquivos num HD de 500 GB. Não medimos velocidade nem desgaste ao longo do tempo, então veja como um exemplo que funciona, não como um benchmark.
- **Testado:** um HD USB de 128 GB numa TV box Android. O assistente do primeiro uso o ofereceu, e as transferências tiveram a mesma velocidade do armazenamento interno da caixa, então o disco não era o limite ([o teste completo](/pt/blog/tv-box-android-como-servidor-de-arquivos/)).
- **Medido:** os números de velocidade da próxima seção.
- **Não medido:** a duração do disco ao longo do tempo. O resultado depende do aparelho, do case e do disco, então teste antes de depender dele.

## HD ou SSD?

Um **SSD** gasta menos energia, não faz barulho e não tem partes móveis, o que ajuda com a porta de um celular. Um **HD** costuma ter mais espaço e é mais provável de precisar de um hub com alimentação. Nos dois casos, o Wi-Fi e o Android costumam ser o gargalo, não o disco.

## Qual é a velocidade? Os nossos números

Medimos o nosso próprio servidor: um Samsung Galaxy S20 FE com um HD de 500 GB, numa rede Wi-Fi 6 de 5 GHz (link de 1.200 Mbps). O cliente foi um Mac com um cliente SFTP na mesma rede de 5 GHz. Cada número é de uma execução só, então use como referência, não como benchmark.

| Teste | Tempo | Velocidade |
|---|---|---|
| Envio de 1 GB, sozinho | 31 s | 34,6 MB/s |
| Envio de 2 GB, sozinho | 59 s | 36,2 MB/s |
| Download de 1 GB, sozinho | 39 s | 27,4 MB/s |
| Download de 2 GB, sozinho | 66 s | 32,7 MB/s |
| Dois envios de 1 GB ao mesmo tempo | 64 s no total | 17 a 18 MB/s cada |
| Dois envios de 2 GB ao mesmo tempo | 127 s no total | 17 MB/s cada |
| Envio de 2 GB e download de 2 GB ao mesmo tempo | 170 s no total | 18,1 e 13,1 MB/s |

![A tela do servidor DogNAS no Galaxy S20 FE recebendo um arquivo: 2 clientes, 29,7 MB/s.](assets/blog/old-laptop-hdd/server-receiving.jpg)

- **Um arquivo por vez:** um arquivo de 1 GB leva de meio minuto a pouco menos de um minuto, e 2 GB cerca de um minuto.
- **Vários ao mesmo tempo:** o total fica perto de 35 MB/s e é dividido entre as transferências, então dois ao mesmo tempo levam cerca do dobro do tempo cada.
- **O celular e o app importam.** Num celular intermediário usando o DogNAS Client na mesma rede de 5 GHz, vimos cerca de 5,6 MB/s no envio e de 3,5 a 4,3 MB/s no download, então a velocidade que você tem depende do aparelho que usa, não só do servidor e do disco.

É bastante para fotos, documentos e um vídeo de vez em quando. Não é a velocidade de um NAS com cabo, e um celular antigo num Wi-Fi fraco (2,4 GHz, longe do roteador) será mais lento.

## Limites que você deve conhecer

- **Um disco, sem redundância.** O DogNAS não junta vários discos num volume e não faz backup sozinho.
- **Sempre ligado.** Um disco que gira faz barulho e calor, e se desgasta. Coloque o conjunto onde isso não incomode.
- **Só no Wi-Fi de casa,** e o PC usa um app de SFTP, não uma unidade de rede do Windows.
- **Espaço.** O plano Free gerencia até 64 GB mesmo que o disco seja maior. O Pro, compra única e sem assinatura, usa o disco inteiro.
- **Retirada.** Pare o servidor antes de desconectar o disco.

> [!warning]
> Um disco antigo pode falhar sem aviso. Mantenha uma cópia independente do que não dá para repor: [a regra 3-2-1 em casa](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/).

## Vale a pena?

Se você já tem o disco e o case, sim: o resultado é um servidor com bastante espaço para a família. Se for comprar tudo novo, compare com um NAS ou um SSD externo e leia [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/) para decidir.

## Perguntas frequentes

?? Posso usar qualquer disco de notebook?
A maioria dos HDs e SSDs SATA de 2,5" cabe num case USB. Confira a conexão antes: notebooks muito antigos usavam outra.

?? Preciso de hub com alimentação?
Muitas vezes para um HD, porque a porta do celular pode não dar corrente suficiente. SSDs costumam gastar menos.

?? Qual formato devo usar?
exFAT para arquivos grandes, ou FAT32 se você não tem arquivos acima de 4 GB. Alguns aparelhos também leem NTFS, outros não.

?? É mais rápido que o armazenamento interno do celular?
Não conte com isso. No nosso teste da TV box, o disco igualou o armazenamento interno, e o Wi-Fi e o aparelho eram o limite. No nosso próprio servidor com HD de 500 GB em Wi-Fi 5 GHz, um arquivo grande por vez andou a cerca de 27 a 36 MB/s.

?? Posso ligar vários discos e ter um volume grande?
Não. O DogNAS não junta discos. Cada um é um armazenamento separado.

## Próximo passo

Para montar o servidor, comece por [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/). Se a ideia é nova, leia [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
