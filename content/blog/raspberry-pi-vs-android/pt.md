---
slug: raspberry-pi-ou-android-antigo-servidor-de-arquivos-em-casa
title: "Raspberry Pi ou Android antigo como servidor de arquivos em casa: qual serve para você?"
summary: O Raspberry Pi faz mais coisas, o Android antigo já está na sua gaveta. Uma comparação honesta do que cada um precisa, faz bem e onde para.
meta_title: Raspberry Pi ou Android antigo como servidor de arquivos | DogNAS
meta_description: Raspberry Pi ou Android antigo para um servidor de arquivos em casa? O que cada um precisa, faz bem e onde para, e como escolher sem comprar o que você não precisa.
pillar: compare
tags: [alternativa ao raspberry pi nas, raspberry pi ou android, servidor de arquivos em casa, android antigo, home lab, android nas]
cover: assets/blog/raspberry-pi-vs-android/cover-pt.webp
cover_alt: Ilustração de uma caixa de NAS diante de um celular ao lado da tela do servidor DogNAS
social_image: assets/blog/raspberry-pi-vs-android/social-pt.jpg
cta: server
related: [nas-vs-android, home-lab-zero-budget, old-android-server, raid-is-not-backup, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-04
published: 2026-12-04
updated: 2026-12-04
---
**Um Raspberry Pi faz mais coisas do que um Android antigo, mas o Android já está na sua gaveta.** Se você só quer um lugar privado em casa para guardar e compartilhar arquivos, um Android antigo com o DogNAS faz isso sem você comprar nada. Se também quer rodar outros serviços, o Raspberry Pi é a ferramenta melhor. Esta página compara os dois com honestidade, para você escolher o que serve.

> [!takeaways]
> - **Raspberry Pi:** um pequeno computador Linux. Flexível (compartilhamento SMB, RAID, contêineres, vários serviços), mas você compra as peças e configura tudo.
> - **Android antigo + DogNAS:** o aparelho já é seu, tem bateria, tela e Wi-Fi, e a configuração é um app, um QR Code e um PIN. Ele faz **acesso a arquivos por SFTP e nada além disso**.
> - **Escolha o Android** para começar com arquivos e sem compra. **Escolha o Pi** se quer um home lab com mais do que arquivos.
> - Nenhum dos dois é backup sozinho. Mantenha uma segunda cópia.

## O que cada um precisa

**Raspberry Pi.** A placa, uma fonte de alimentação, uma forma de dar boot (um cartão de memória ou um disco), uma caixa e uma conexão de rede. Depois você instala um sistema operacional e configura o compartilhamento de arquivos, em geral pelo terminal.

**Android antigo.** O celular ou tablet que você já tem, um carregador e o seu Wi-Fi de casa. Você instala o DogNAS, escolhe onde os arquivos ficam (memória interna, cartão SD ou disco USB) e conecta os outros aparelhos com um QR Code e um PIN.

## Lado a lado

| | Raspberry Pi | Android antigo + DogNAS |
|---|---|---|
| Custo para começar | Você compra a placa e os acessórios | Nada, se já tem o aparelho |
| Configuração | Instalar um sistema e configurar serviços | Instalar um app, ler um QR Code, digitar um PIN |
| O que compartilha | O que você configurar (SMB, SFTP, apps web e mais) | Arquivos por **SFTP** |
| Vários discos / RAID | Possível com configuração extra | **Não**, um só local de armazenamento |
| Rodar outros serviços | Sim (contêineres, mídia, backups etc.) | Não, é um servidor de arquivos |
| Tela e bateria | Não, você acrescenta se precisar | Já vêm no aparelho (a bateria faz parte do projeto, não é uma proteção) |
| Unidade de rede no Windows | Possível com SMB | **Não**, o PC usa um app de SFTP |
| Acesso fora de casa | Possível, com a sua configuração | **Não**, só no Wi-Fi de casa |

## Onde o Android é a melhor escolha

- **Você quer começar hoje, sem comprar nada.** O celular velho da gaveta é o projeto inteiro.
- **Você só precisa guardar e compartilhar arquivos e fotos** com quem mora em casa, usando um celular, um tablet ou um computador com um app de SFTP.
- **Você não quer aprender Linux** só para ter um lugar para os seus arquivos.

## Onde o Raspberry Pi é a melhor escolha

- **Você quer mais do que arquivos:** serviços de mídia, contêineres, automação, um pequeno servidor web.
- **Você quer uma unidade de rede no Windows (SMB)** ou vários discos funcionando como um.
- **Você gosta do projeto em si** e quer uma máquina que possa moldar como quiser.

## O que o DogNAS não faz

Preferimos dizer com clareza: o DogNAS **não oferece SMB, NFS, WebDAV nem DLNA**, **não junta discos nem faz RAID** e **não dá acesso de fora de casa**. É SFTP no Wi-Fi de casa. Se algum desses pontos é indispensável para você, um Pi, ou um NAS tradicional, é a resposta certa. [Aqui está a comparação com um NAS tradicional](/pt/blog/nas-tradicional-ou-servidor-android/).

## Você pode testar o Android primeiro

Como o Android não custa nada para testar, uma boa ordem é começar com o celular velho e ver se arquivos por SFTP bastam. Se você crescer além disso, vai saber exatamente o que quer de um Pi. Os passos estão em [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/), e [um home lab com orçamento zero](/pt/blog/home-lab-com-orcamento-zero-android-antigo/) mostra o que mais um Android antigo pode ser.

> [!warning]
> Qualquer que seja a escolha, um servidor em casa não é a sua única cópia. Discos, celulares e placas falham: [RAID não é backup, e o que fazer no lugar](/pt/blog/raid-nao-e-backup-nas-domestico-sem-raid/).

## Perguntas frequentes

?? Um Android antigo é uma alternativa de verdade a um NAS com Raspberry Pi?
Para guardar e compartilhar arquivos no Wi-Fi de casa, sim. Para qualquer coisa além de arquivos, como SMB, RAID ou outros serviços, não: para isso serve o Pi.

?? Um Android roda Docker ou servidores de mídia como um Pi?
Não com o DogNAS. Ele faz uma coisa só, acesso a arquivos por SFTP.

?? Qual é mais confiável?
Depende do hardware e de como você configura. Não testamos um Raspberry Pi, então não afirmamos nada sobre ele. Sobre o Android, [leia o que testamos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/).

?? Posso começar com o Android e trocar por um Pi depois?
Pode. Seus arquivos ficam em pastas comuns, então dá para copiá-los quando você trocar.

## Próximo passo

Comece por [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/) se a ideia é nova, ou vá direto a [transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/).
