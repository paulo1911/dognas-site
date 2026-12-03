---
slug: ip-do-servidor-caseiro-muda-android-mdns
title: Servidor doméstico no Android: por que o IP muda e como resolver
summary: Por que um celular que roda um servidor doméstico ganha outro endereço, e três saídas: reserva no roteador, IP fixo no celular ou descoberta por nome (mDNS).
meta_title: IP do servidor doméstico muda: reserva DHCP e mDNS | DogNAS
meta_description: Seu servidor doméstico parou de conectar depois de reiniciar o roteador? Por que o IP muda e como reserva DHCP, IP fixo ou mDNS resolvem no Android.
pillar: sftp
tags: [dhcp, ip fixo, mdns, servidor doméstico, servidor android, home lab]
tested: Servidor DogNAS 1.1.12 num EASYTECH E13 (Android 7.0) × DogNAS Client 1.2.0 num Samsung Galaxy A01 Core (Android 10) · 2026-12-03
cover: assets/blog/ip-changes-mdns/cover-pt.webp
cover_alt: Ilustração de uma casa com uma caixa de armazenamento ao lado da tela do servidor DogNAS
social_image: assets/blog/ip-changes-mdns/social-pt.jpg
cta: server
related: [sftp-clients, sftp-vs-smb, old-android-server]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Você montou um servidor doméstico num Android antigo, tudo funcionava e, alguns dias depois, o computador não o encontra mais. Nada quebrou: o endereço do celular na sua rede mudou. Esta página explica por que isso acontece e as três formas de lidar com isso, incluindo o que testamos com o DogNAS.

> [!takeaways]
> - O roteador distribui os endereços (DHCP) e pode dar outro ao celular depois de um reinício ou de uma ausência longa.
> - A saída mais confiável para o PC ou qualquer app SFTP é a **reserva DHCP** no roteador: o celular recebe sempre o mesmo endereço.
> - Um **IP fixo no celular** também funciona, com uma regra: escolha um endereço fora da faixa de DHCP do roteador.
> - A **descoberta por mDNS** deixa um app achar o servidor pelo nome, não pelo endereço. O DogNAS Client usa; os apps SFTP do PC não.

## Por que o endereço muda

Todo aparelho no seu Wi-Fi precisa de um endereço IP, e o roteador os distribui de uma faixa, geralmente por um tempo limitado (uma "concessão"). Quando ela vence, o roteador reinicia ou o celular sai da rede por um tempo, o roteador pode dar outro endereço. O programa que guardou o antigo continua batendo numa porta onde ninguém mora mais.

## Três formas de lidar com isso

### 1. Reserva DHCP no roteador

Você diz ao roteador: "este aparelho (pelo endereço de hardware) recebe sempre este IP". É a opção mais limpa porque o celular não é alterado. O nome do menu varia por marca ("reserva DHCP", "IP estático", "vínculo de endereço"). Use quando você acessa o servidor de um computador com FileZilla, WinSCP ou Cyberduck, como em [como acessar o DogNAS pelo FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

### 2. IP fixo no celular

Nas configurações de Wi-Fi do celular, abra as opções avançadas da rede e defina o IP como estático, com o endereço, o gateway (o seu roteador) e o tamanho do prefixo. Dois cuidados:

1. Escolha um endereço **fora** da faixa de DHCP do roteador, ou dois aparelhos podem acabar com o mesmo.
2. Gateway ou prefixo errado tira o celular da rede; se acontecer, volte para automático.

Fizemos isso no servidor de teste (um Android 7) e o novo endereço valeu em poucos segundos. Funciona, mas você passa a cuidar de um endereço à mão, e por isso muita gente prefere a reserva no roteador.

### 3. Descoberta pelo nome (mDNS)

O mDNS é o sistema por trás do Bonjour e do Avahi: os aparelhos se anunciam na rede local ("sou uma impressora", "sou um servidor") e os outros os encontram sem uma lista central. O servidor DogNAS se anuncia assim. Quando o endereço salvo no DogNAS Client para de responder, o Client procura o servidor na rede, o reconhece pelo identificador e reconecta.

O que ele **não** faz: não ajuda o FileZilla, o WinSCP nem outro app SFTP de computador, porque eles não usam esse anúncio. Também é "melhor esforço": redes que bloqueiam o tráfego entre aparelhos, como muitas redes de convidados ou repetidores com isolamento, podem impedir.

## O que testamos

Pareamos um DogNAS Client (Android 10) com um servidor (Android 7) e depois trocamos o IP do servidor de um endereço para outro no mesmo Wi-Fi, de modo que o endereço salvo no Client deixou de responder.

| | Resultado |
|---|---|
| O Client abriu os arquivos do servidor sem parear de novo | Sim |
| Tempo da abertura do app até "Conectado", servidor no endereço salvo | cerca de 6,5 a 7 s |
| Igual, servidor num endereço novo | cerca de 6,3 a 7,3 s |

Os tempos incluem a abertura do app e a ferramenta de medição, então leia como "sem diferença perceptível", não como números exatos. Foi um par de aparelhos numa rede doméstica. **Não** testamos rede de convidados, roteador com multicast bloqueado nem iPhone.

> [!warning]
> Isso só faz o DogNAS Client achar o servidor de novo. Para o computador, use reserva ou IP fixo, e guarde uma cópia independente do que importa: nada disso é backup.

## Qual escolher?

- Você também usa o servidor pelo **computador**: reserva DHCP.
- Você só usa o **celular**: não precisa fazer nada, o Client reconecta sozinho numa rede doméstica normal.
- Seu roteador não tem reserva: IP fixo no celular, fora da faixa de DHCP.

Próximo passo: [transforme um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/), ou veja [SFTP, SMB, NFS ou WebDAV](/pt/blog/sftp-smb-nfs-webdav-qual-protocolo-nas-caseiro/) para entender por que o computador precisa de um app SFTP.

## Perguntas frequentes

?? O endereço muda de novo depois da reserva?
Não, enquanto a reserva continuar no roteador. Se você restaurar o roteador para a configuração de fábrica, crie-a de novo.

?? mDNS é o mesmo que um nome ".local"?
São parentes, mas não testamos conectar ao servidor por um nome ".local", então não prometemos isso.

?? Funciona fora de casa?
Não. Tudo aqui é sobre o Wi-Fi de casa: computador, celular e servidor na mesma rede.

?? O servidor precisa ficar na tomada?
Funciona melhor na tomada; se parar sozinho, confira as configurações de bateria do celular.
