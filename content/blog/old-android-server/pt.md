---
slug: transformar-android-antigo-em-servidor-de-arquivos
title: Como transformar um Android antigo em servidor NAS
summary: Aquele celular ou tablet parado na gaveta pode guardar as fotos, os vídeos e os documentos da casa pelo Wi-Fi, sem nuvem e sem mensalidade.
meta_title: Android antigo vira servidor NAS em casa | DogNAS
meta_description: Um Android antigo pode ser seu servidor NAS caseiro? Passo a passo para usar um celular ou tablet no Wi-Fi de casa, sem nuvem e sem mensalidade.
pillar: reuse
tags: [android antigo, servidor de arquivos, nas doméstico, nas caseiro, sftp, servidor nas, android nas]
cover: assets/blog/old-android-server/cover-pt.webp
cover_alt: Ilustração de um celular com Wi-Fi ao lado da tela do servidor DogNAS
social_image: assets/blog/old-android-server/social-pt.jpg
cta: server
related: [google-storage-full, android-nas-server, home-nas, old-phone-ideas, photo-auto-copy]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-14
---
**Sim, um celular Android antigo pode ser um servidor doméstico para os seus arquivos.** Ele guarda fotos, vídeos e documentos e entrega aos seus outros aparelhos pelo Wi-Fi, sem nuvem. Não é um NAS completo: não tem RAID, não vira unidade de rede do Windows e nunca deve ser a sua única cópia.

> [!takeaways]
> - **Faz:** guardar e servir arquivos em casa, parear com celulares por QR Code e PIN e ser acessado do PC por um app de SFTP.
> - **Não faz:** juntar discos, funcionar como unidade SMB/NFS/WebDAV ou funcionar fora do seu Wi-Fi de casa.
> - **Precisa de:** Android 7.0 ou mais novo, um carregador e o seu Wi-Fi de casa.

Quase todo mundo tem um celular ou tablet Android guardado na gaveta. Ele ainda liga, conecta no Wi-Fi e tem espaço de sobra. Em vez de deixá-lo parado, você pode transformá-lo em um pequeno servidor de arquivos para a sua casa: um lugar para guardar e acessar fotos, vídeos e documentos pela rede, sem nuvem e sem mensalidade.

Este guia mostra o caminho completo com o **DogNAS**, um app gratuito que faz o aparelho funcionar como servidor de arquivos na rede Wi-Fi local.

![Um Android antigo, ligado na tomada, funcionando como servidor DogNAS em casa.](assets/photos/always-on.webp)
![Um servidor DogNAS com um HD externo em um dock USB, acessado pelo celular.](assets/photos/usb-drive.webp)

## O que é um NAS e para que serve?

Um **NAS** (armazenamento conectado à rede) é um disco que fica na rede da sua casa, para que celulares e computadores guardem e busquem arquivos sem uma conta de nuvem. Um Android antigo com o DogNAS faz esse papel: o aparelho guarda os arquivos e os seus outros dispositivos acessam pelo Wi-Fi.

Para que as pessoas usam em casa:

- Guardar as fotos e vídeos da família num só lugar, sem mensalidade de nuvem.
- Passar arquivos entre o PC e o celular pelo Wi-Fi, nos dois sentidos.
- Liberar espaço num celular cheio, depois de conferir que os arquivos estão no servidor ([como liberar espaço no celular Android](/pt/blog/como-liberar-espaco-no-celular-android/)).
- Copiar as fotos do celular para o servidor de tempos em tempos ([cópia automática de fotos](/pt/blog/copiar-fotos-do-celular-para-o-seu-servidor-automaticamente/), DogNAS Client Pro, Android).

## O que você precisa

- Um celular ou tablet com **Android 7.0 ou mais recente**, que vai ficar em casa como servidor.
- O Wi-Fi da sua casa. Servidor e aparelhos que vão acessar os arquivos precisam estar na mesma rede.
- Espaço para os arquivos: a memória interna do aparelho, um cartão SD ou um HD/pendrive USB (discos USB exigem um aparelho com USB OTG).
- Um carregador, porque o servidor funciona melhor ligado na tomada.

## Passo a passo

1. **Instale o DogNAS no Android antigo.** É ele que vai guardar os arquivos. O app está na Google Play.
2. **Escolha onde guardar os arquivos** e toque em Iniciar. O servidor passa a funcionar na rede da casa.
3. **Crie um perfil para cada pessoa.** Cada perfil tem seu PIN e suas pastas, e ninguém vê os arquivos dos outros.
4. **Conecte o seu celular.** No servidor, gere o QR Code do perfil. No celular que vai usar os arquivos, abra o DogNAS Client (ou o mais leve DogNAS Client Lite), aponte a câmera para o QR Code e digite o PIN.
5. **Use no dia a dia.** Navegue pelas pastas, envie fotos e vídeos e baixe o que precisar pelo Wi-Fi de casa.

Para acessar do computador, você não precisa de um app especial: o DogNAS fala SFTP, então programas como FileZilla, WinSCP, Cyberduck e o `sftp` do OpenSSH funcionam.

## Pelo PC ou Mac

O DogNAS é acessado por SFTP, não como pasta de rede do Windows (SMB). No Windows, macOS ou Linux, use um app de SFTP gratuito: os dados de conexão estão no cartão "Como conectar seu PC ou iPhone" do servidor, e [este guia mostra como preenchê-los no FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

## Acompanhe tudo, sem complicação

O servidor mostra, em tempo real, os clientes conectados e a velocidade das transferências. No celular, o DogNAS Client mantém a fila de envios e downloads, e você reaproveita o aparelho antigo em poucos minutos.

## Quanto espaço você tem

No plano Grátis, o DogNAS gerencia até 64 GB, com o perfil Casa e mais 2 perfis, e até 3 dispositivos pareados. O DogNAS Pro é uma compra única, sem assinatura, e libera todo o armazenamento do aparelho. Se precisar de mais espaço, ligue um cartão SD ou um disco USB.

## O que considerar antes de começar

- **Depende do aparelho.** Alguns fabricantes limitam apps em segundo plano para economizar bateria. Se o servidor parar sozinho, veja as configurações de bateria do aparelho e os requisitos de compatibilidade.
- **Um disco pode falhar.** O DogNAS guarda os arquivos no armazenamento que você escolheu e não cria cópias de segurança por conta própria. Para arquivos importantes, mantenha uma cópia independente.
- **Vários discos não viram um só.** Cada disco é um armazenamento separado; o DogNAS não junta vários discos num único volume.
- **Rede local.** O acesso depende da configuração da sua rede e das credenciais do DogNAS. Os arquivos trafegam cifrados (SSH/SFTP) pela sua rede, sem passar por nuvem.

## Veja como é simples

Capturas de tela reais do app: o servidor ligado, o QR Code do perfil e os arquivos no celular.

![Servidor DogNAS online, com a transferência em andamento](assets/shots/pt/server-status.webp)
![QR Code do perfil para conectar o celular](assets/shots/pt/server-qr.webp)
![Arquivos do DogNAS no Client Lite](assets/shots/pt/lite-files.webp)
![Monitor do servidor: clientes e velocidade em tempo real](assets/shots/pt/server-monitor.webp)
![Fila de transferências no celular](assets/shots/pt/lite-transfers.webp)

## Perguntas frequentes

?? Um celular Android antigo pode ser um servidor doméstico?
Pode, para arquivos: fotos, vídeos e documentos guardados em casa e acessados pelo Wi-Fi. Para RAID, unidade de rede do Windows ou muita gente assistindo ao mesmo tempo, um NAS de verdade é a ferramenta melhor.

?? O que um servidor Android antigo não faz?
Não junta discos, não fala SMB, NFS nem WebDAV e não funciona fora do seu Wi-Fi de casa. Também não é backup: mantenha uma cópia independente do que importa.

?? Preciso de conta na nuvem ou de internet?
Não precisa de conta. Os arquivos viajam pelo Wi-Fi da sua casa entre os seus aparelhos, sem nuvem no meio.

?? Dá para acessar pelo computador?
Dá, com um app de SFTP como FileZilla, WinSCP ou Cyberduck. Ele não aparece como unidade de rede do Windows.

?? Um celular antigo basta ou preciso de um NAS de verdade?
Para fotos, documentos e passar arquivos em casa, um celular antigo basta. Para RAID, muita gente assistindo ao mesmo tempo ou contêineres, um NAS de verdade é a melhor escolha: veja [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/).

?? O servidor precisa ficar ligado na tomada?
Funciona melhor na tomada, e alguns fabricantes encerram apps em segundo plano para poupar bateria. Se o servidor parar sozinho, confira as configurações de bateria do aparelho.

## Próximo passo

Separe o Android antigo, instale o servidor e conecte o seu celular. Em poucos minutos, a gaveta vira o armazenamento da casa.

Continue lendo: [servidor NAS no Android: guia completo](/blog/servidor-nas-android-guia-completo/), [NAS doméstico sem comprar um NAS](/blog/nas-caseiro-sem-comprar-nas/), [NAS tradicional ou servidor Android](/blog/nas-tradicional-ou-servidor-android/), [TV box Android como NAS doméstico](/blog/tv-box-android-como-servidor-de-arquivos/).

O acesso ao DogNAS é por SFTP, não por pasta de rede do Windows (SMB): veja [o que é SFTP](/blog/o-que-e-sftp-como-acessar-servidor-android/).
