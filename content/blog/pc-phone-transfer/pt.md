---
slug: transferir-arquivos-entre-pc-e-celular-pelo-wifi
title: Como transferir arquivos entre o PC e o celular pelo Wi-Fi, sem cabo
summary: Cabo, nuvem, apps ou um servidor seu em casa: veja os jeitos de passar arquivos do PC para o celular e de volta, e quando cada um compensa.
meta_title: Transferir arquivos entre PC e celular pelo Wi-Fi | DogNAS
meta_description: Como passar arquivos do PC para o celular e do celular para o PC pelo Wi-Fi, sem cabo e sem nuvem: comparação dos métodos e passo a passo com o DogNAS.
pillar: storage
tags: [transferir arquivos, pc e celular, wi-fi, sftp]
cover: assets/blog/pc-phone-transfer/cover-pt.webp
cover_alt: Ilustração de um computador e um celular trocando arquivos ao lado da tela do DogNAS Client Lite
social_image: assets/blog/pc-phone-transfer/social-pt.jpg
cta: both
related: [old-android-server, home-nas, free-phone-space, old-laptop-hdd, raid-is-not-backup]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-04
---
**Você pode passar arquivos entre o PC e o celular pelo Wi-Fi de casa, sem cabo e sem nuvem, mantendo um pequeno servidor em casa que os dois alcançam.** No nosso próprio servidor, um Mac em Wi-Fi 5 GHz enviou um arquivo de 2 GB em cerca de um minuto. Esta página compara os jeitos mais comuns, mostra os números que medimos e explica o jeito DogNAS, incluindo o que ele não faz.

> [!takeaways]
> - O **cabo** é o mais rápido, mas você precisa do cabo. A **nuvem** pede internet e espaço na sua conta. Os **apps de navegador** precisam ser abertos toda vez.
> - **Um servidor em casa** (um Android antigo com o DogNAS) é configurado uma vez, e depois o PC e o celular alcançam as mesmas pastas pelo Wi-Fi.
> - **Nossas medições** (Mac, Wi-Fi 5 GHz, servidor num Galaxy S20 FE): 1 GB em 31 s e 2 GB em 59 s no envio, 2 GB em 66 s no download. De um celular intermediário com o Client, vimos cerca de 5 a 6 MB/s.
> - O PC precisa de um **app de SFTP**, o DogNAS não aparece como unidade de rede no Windows e **não é backup**.

## Os jeitos mais comuns

| Jeito | Bom | Nem tão bom |
|---|---|---|
| Cabo USB | Rápido, não precisa de rede | Precisa do cabo, da permissão no celular e dos aparelhos lado a lado |
| Serviço de nuvem | Funciona em qualquer lugar | Usa internet e espaço da conta, e o arquivo passa por servidores de terceiros |
| App que abre o celular no navegador do PC | Sem cabo | Você abre o app toda vez, e a conexão costuma cair quando a tela apaga |
| Bluetooth ou Wi-Fi Direct | Bom para arquivos pequenos e avulsos | Lento para arquivos grandes e varia muito entre aparelhos |
| **Um servidor de arquivos em casa** | Configurado uma vez, depois sempre lá para todos os aparelhos | Precisa de um aparelho que fique ligado e de um app de SFTP no PC |

## Como fazer com o DogNAS

O DogNAS transforma um celular ou tablet Android (7.0 ou mais novo) em servidor de arquivos no Wi-Fi de casa. O PC e o celular alcançam as mesmas pastas, e os arquivos viajam criptografados (SSH/SFTP) pela sua rede, sem passar por uma nuvem.

1. **Instale o servidor** no Android que vai guardar os arquivos e toque em Iniciar.
2. **Crie um perfil** para você, com PIN e pastas próprios.
3. **No celular,** abra o DogNAS Client (ou o DogNAS Client Lite, mais leve), aponte a câmera para o QR Code do perfil e digite o PIN. Envie e baixe arquivos pela fila de transferências.
4. **No PC,** abra um app de SFTP como FileZilla, WinSCP ou Cyberduck e use os dados de conexão que o servidor mostra na tela "como conectar seu PC ou iPhone". [Os campos de cada app estão neste guia](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/). Arraste os arquivos entre as janelas.

O que você coloca no servidor pelo PC aparece no celular, e o que o celular envia aparece no PC. Funciona nos dois sentidos, mas não é sincronização: nada é copiado sozinho, a não ser que você ligue a cópia automática de fotos do Client, e nada é apagado por você.

![Fila de transferências no celular](assets/shots/pt/lite-transfers.webp)
![QR Code do perfil para conectar o celular](assets/shots/pt/server-qr.webp)
![Monitor do servidor: clientes e velocidade em tempo real](assets/shots/pt/server-monitor.webp)

## Qual é a velocidade? O que medimos

Medimos o nosso próprio servidor: um Samsung Galaxy S20 FE com um HD de 500 GB, em Wi-Fi 6 de 5 GHz (link de 1.200 Mbps). Do lado do PC foi um Mac com um cliente SFTP na mesma rede. Cada número é de uma execução só, então use como referência.

| Teste | Tempo | Velocidade |
|---|---|---|
| Enviar 1 GB do Mac | 31 s | 34,6 MB/s |
| Enviar 2 GB do Mac | 59 s | 36,2 MB/s |
| Baixar 2 GB para o Mac | 66 s | 32,7 MB/s |
| Enviar 1 GB de um celular intermediário, pelo Client | cerca de 3 min | cerca de 5,6 MB/s |

A velocidade depende do celular que você usa e do seu Wi-Fi: um celular antigo em Wi-Fi 2,4 GHz, longe do roteador, será bem mais lento. [Mais números, inclusive várias transferências ao mesmo tempo, estão no guia do HD de notebook](/pt/blog/reaproveitar-hd-de-notebook-como-armazenamento/).

## O que considerar

- **Mesma rede.** O PC e o celular precisam estar no Wi-Fi de casa, assim como o servidor.
- **Um app de SFTP no PC.** O DogNAS fala só SFTP, então o Windows não o mostra como unidade de rede.
- **Servidor ligado.** O aparelho precisa ficar ligado e conectado; alguns fabricantes limitam apps em segundo plano, então confira os requisitos.
- **Espaço.** O plano Free gerencia até 64 GB; o Pro, compra única, não tem limite.
- **Backup.** O DogNAS guarda os arquivos no armazenamento que você escolheu e não faz backup sozinho. Mantenha uma cópia independente do que importa: [RAID não é backup, e o que fazer no lugar](/pt/blog/raid-nao-e-backup-nas-domestico-sem-raid/).

## Quando vale a pena

Se você passa arquivos entre aparelhos de vez em quando, um cabo resolve. Se faz isso o tempo todo, ou quer que a família toda alcance as mesmas pastas, um servidor seu em casa economiza tempo e espaço de nuvem. Para ver o que mais ele faz, leia [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/).

## Perguntas frequentes

?? Preciso de um cabo na primeira configuração?
Não. Você instala os apps, lê um QR Code e digita um PIN. Tudo roda pelo Wi-Fi de casa.

?? Posso passar arquivos do PC para o celular e de volta?
Pode, nos dois sentidos, pelas pastas do servidor. Não é sincronização, então nada é copiado nem apagado a menos que você faça.

?? Funciona fora de casa?
Não. O DogNAS é para o Wi-Fi de casa.

?? Por que não usar só a nuvem?
A nuvem funciona em qualquer lugar, mas usa internet, ocupa espaço na sua conta e manda o arquivo por servidores de terceiros. Um servidor em casa mantém os arquivos num aparelho seu.
