---
slug: sftp-smb-nfs-webdav-qual-protocolo-nas-caseiro
title: SFTP, SMB, NFS ou WebDAV: qual protocolo usar no NAS doméstico
summary: As quatro formas de um NAS doméstico compartilhar arquivos, em palavras simples: para que serve cada uma, onde falha e o que o DogNAS usa.
meta_title: SFTP, SMB, NFS ou WebDAV no NAS doméstico | DogNAS
meta_description: SFTP, SMB, NFS ou WebDAV para o NAS doméstico? Comparação curta do que cada protocolo faz, onde cabe e qual deles o DogNAS usa.
pillar: sftp
tags: [sftp, smb, nfs, webdav, protocolos de NAS, nas doméstico, nas caseiro, home lab]
cover: assets/blog/sftp-vs-smb/cover-pt.webp
cover_alt: Ilustração de uma caixa de NAS diante de um celular ao lado da tela do servidor DogNAS
social_image: assets/blog/sftp-vs-smb/social-pt.jpg
cta: server
related: [sftp-explained, sftp-clients, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Um NAS só serve se os seus aparelhos conseguirem falar com ele, e a "língua" que usam é o protocolo de compartilhamento de arquivos. Em casa você vai encontrar quatro: SMB, NFS, WebDAV e SFTP. Esta página explica cada um em poucas linhas, diz onde ele se encaixa e qual deles o DogNAS usa, com os limites.

> [!takeaways]
> - **SMB** é a pasta de rede do Windows: a mais fácil de navegar pelo PC, feita para uma rede doméstica de confiança.
> - **NFS** é o preferido no Linux e no Unix: rápido e leve, com pouca segurança embutida.
> - **WebDAV** funciona pela web, então um navegador ou um app pode usá-lo: prático, mais lento com muitos arquivos pequenos.
> - **SFTP** roda sobre o SSH: criptografado, uma porta só, e qualquer app SFTP serve. **O DogNAS usa só SFTP.**

## Os quatro protocolos em palavras simples

**SMB** (também chamado de CIFS ou "compartilhamento do Windows") é o que faz uma pasta compartilhada aparecer em "Rede" no Windows, e também funciona no Mac e no Linux. É a escolha padrão da maioria dos NAS de loja, porque você abre como qualquer outra pasta. Use só dentro da sua própria rede.

**NFS** vem do Unix e do Linux. Uma pasta do servidor é *montada* e parece um diretório local. É rápido e leve, por isso o pessoal de home lab gosta dele para contêineres e mídia, mas confia na rede por padrão e não combina naturalmente com o Windows.

**WebDAV** é acesso a arquivos sobre HTTP, o protocolo da web. Por isso muitos apps e alguns navegadores o usam, e é simples colocá-lo atrás de um endereço web. Costuma ser mais lento que os outros quando há muitos arquivos pequenos.

**SFTP** é a parte de transferência de arquivos do SSH, o mesmo canal criptografado usado para administrar servidores. Usa uma porta, criptografa tudo e tem apps gratuitos para todos os sistemas. O que ele não faz é aparecer sozinho como unidade de rede: você abre um app, conecta e copia.

## Lado a lado

| | SMB | NFS | WebDAV | SFTP |
|---|---|---|---|---|
| Aparece como pasta normal | Sim, no Windows, Mac e Linux | Sim, no Linux e no Mac | Às vezes, depende do app | Não, você usa um app |
| Criptografado por padrão | Depende da versão e da configuração | Não (configurações básicas) | Só se servido por HTTPS | Sim |
| Melhor em | PCs de casa | Linux, contêineres, mídia | Apps da web | Celulares, qualquer sistema, scripts |
| Portas para cuidar | Várias | Poucas | Portas da web | Uma |
| Uso doméstico típico | Navegar e abrir arquivos pelo PC | Linux e home lab | Apps que esperam um endereço web | Enviar e buscar arquivos com segurança |

## Então qual usar?

- Você quer uma pasta que apareça no Explorador de Arquivos do Windows: **SMB**.
- Você usa máquinas Linux ou contêineres: **NFS**.
- Um app que você já usa só entende endereços web: **WebDAV**.
- Você quer algo pequeno e criptografado que funcione do celular, do PC ou de um script: **SFTP**.

Muitos NAS de loja oferecem vários ao mesmo tempo. Um celular que roda um servidor de arquivos é mais simples, e isso é uma troca, não um defeito.

## O que o DogNAS usa e o que isso significa

O DogNAS fala **SFTP e mais nada**: sem SMB, sem NFS e sem WebDAV. Na prática:

1. No celular, use o DogNAS Client (ele pareia com QR Code e PIN).
2. No PC ou Mac, use um app SFTP gratuito como FileZilla, WinSCP ou Cyberduck. Os passos estão em [como acessar o DogNAS pelo FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).
3. O servidor não aparece em "Rede" no Windows nem no Finder, e é acessado pelo Wi-Fi de casa, não pela internet.

> [!warning]
> Se você precisa de uma unidade de rede do Windows, de um player de mídia que só lê SMB ou NFS, ou de RAID, um NAS tradicional é a ferramenta melhor. A comparação está em [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/).

Para fotos, documentos e passar arquivos entre o celular e o computador, o SFTP basta, e um Android antigo que você já tem faz o serviço. [O que é SFTP](/pt/blog/o-que-e-sftp-como-acessar-servidor-android/) explica o protocolo com mais detalhe.

## Perguntas frequentes

?? SFTP é a mesma coisa que FTP?
Não. O FTP envia dados sem criptografia; o SFTP roda sobre o SSH e criptografa a conexão. Dividem parte do nome e pouco mais.

?? Dá para mapear um servidor SFTP como unidade do Windows?
Não só com o Windows. Algumas ferramentas de terceiros conseguem, mas ficam fora do DogNAS, e o caminho mais simples é um app SFTP comum.

?? O SMB é inseguro?
Em si não, mas versões antigas tiveram problemas conhecidos e ele foi feito para uma rede local de confiança. Mantenha-o fora da internet e use uma versão atual.

?? Um protocolo de NAS é backup?
Não. O protocolo só decide como os arquivos viajam. Guarde uma cópia independente do que importa.

Próximo passo: [transforme um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/) ou veja [um NAS doméstico sem comprar um NAS](/pt/blog/nas-caseiro-sem-comprar-nas/).
