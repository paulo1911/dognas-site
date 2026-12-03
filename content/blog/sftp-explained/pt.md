---
slug: o-que-e-sftp-como-acessar-servidor-android
title: Servidor SFTP no Android: o que é e como montar um no celular
summary: Um servidor SFTP transforma um celular Android em servidor de arquivos privado no seu Wi-Fi. O que é, o que você precisa, como conectar pelo PC e pelo celular e onde ele para.
meta_title: Servidor SFTP no Android: como montar no celular | DogNAS
meta_description: Como funciona um servidor SFTP no Android, o que você precisa, como conectar pelo PC ou celular com FileZilla, WinSCP ou Cyberduck e o que ele não faz.
pillar: sftp
tags: [servidor sftp android, sftp, ssh, filezilla, winscp, servidor de arquivos, servidor nas]
cover: assets/blog/sftp-explained/cover-pt.webp
cover_alt: Ilustração de um cadeado ao lado da tela do servidor DogNAS
social_image: assets/blog/sftp-explained/social-pt.jpg
cta: server
related: [old-android-server, sftp-clients, sftp-vs-smb, ip-changes-mdns]
status: published
translation_review: reviewed
created: 2026-10-28
published: 2026-10-28
updated: 2026-12-03
---
Um servidor SFTP no Android é um app que faz o celular responder a pedidos de arquivos de outros aparelhos no seu Wi-Fi, por uma conexão cifrada. Os arquivos ficam no celular, e um PC, um Mac ou outro celular pode listar, enviar, baixar e renomear com qualquer app de SFTP. O DogNAS é esse app: você instala num Android antigo e ele vira um pequeno servidor de arquivos privado, sem nuvem e sem mensalidade.

> [!takeaways]
> - **SFTP** é transferência de arquivos sobre SSH: tudo o que passa pelo Wi-Fi vai cifrado.
> - No Android você precisa de **um app que roda o servidor** (DogNAS) e de **um app de SFTP no outro aparelho** (DogNAS Client no celular; FileZilla, WinSCP ou Cyberduck no PC).
> - Funciona no **seu Wi-Fi de casa**, e o servidor precisa estar ligado.
> - Ele **não** aparece como unidade de rede do Windows e **não é backup**.

## O que um servidor SFTP faz

SFTP significa *SSH File Transfer Protocol*. O SSH abre um canal cifrado entre dois aparelhos; o SFTP usa esse canal para listar pastas, enviar e buscar arquivos, renomear e apagar. O servidor é o aparelho que guarda os arquivos, e o cliente é quem os pede.

Apesar do nome parecido, o SFTP não tem relação técnica com o FTP. O FTP envia dados e senha sem cifra por padrão; o SFTP cifra tudo e usa uma porta só.

## Por que usar SFTP num celular

Um Android com servidor de arquivos precisa ser pequeno, quieto e seguro numa rede doméstica. O SFTP combina com isso: uma porta para cuidar, cifra embutida e apps gratuitos para todo sistema. O preço é que ele não aparece sozinho como pasta em "Rede". Se isso importa, [SFTP, SMB, NFS ou WebDAV: qual protocolo usar no NAS doméstico](/pt/blog/sftp-smb-nfs-webdav-qual-protocolo-nas-caseiro/) compara os quatro com honestidade, inclusive o que o DogNAS não faz.

## O que você precisa

- Um celular ou tablet Android **7.0 ou mais novo** para ser o servidor.
- O seu **Wi-Fi de casa**: o servidor e os aparelhos que vão usá-lo precisam estar na mesma rede.
- Espaço para os arquivos: armazenamento interno, cartão SD, ou um pendrive/HD USB (unidades USB exigem aparelho com USB OTG).
- Um **carregador**: o servidor funciona melhor na tomada.

## Como montar

1. **Instale o DogNAS no Android que será o servidor** e escolha onde os arquivos ficam.
2. **Toque em Iniciar.** O servidor já responde no seu Wi-Fi.
3. **Crie um perfil** para cada pessoa, cada um com PIN e pastas próprios.
4. **Conecte o celular.** No DogNAS Client (ou no Client Lite, mais leve), aponte a câmera para o QR Code do perfil e digite o PIN.
5. **Conecte o computador.** Abra um app de SFTP e use os dados do cartão "Como conectar seu PC ou iPhone" do servidor: endereço, porta, usuário e senha. [Este guia mostra os campos no FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

![QR Code do perfil para conectar o celular](assets/shots/pt/server-qr.webp)
![Monitor do servidor: clientes e velocidade em tempo real](assets/shots/pt/server-monitor.webp)
![Arquivos do DogNAS no Client Lite](assets/shots/pt/lite-files.webp)

## O que dá para fazer em casa

- Guardar fotos, vídeos e documentos num lugar só e abrir pelo celular.
- Passar arquivos entre PC e celular pelo Wi-Fi, nos dois sentidos, sem cabo.
- Receber arquivos de câmeras, NVRs e scripts que enviam por SFTP.
- Copiar pastas com ferramentas como rclone ou o `sftp` do OpenSSH.

## Como a conexão é protegida

- **Caminho cifrado.** O SFTP roda sobre SSH, então outros aparelhos no mesmo Wi-Fi não leem o que trafega.
- **O servidor certo.** No pareamento pelo QR Code, a chave do servidor é fixada, e o Client sabe que fala com o seu servidor.
- **Uma credencial por aparelho.** Você revoga um aparelho quando quiser, e cada perfil só vê as próprias pastas.
- **Fora da internet.** O DogNAS é pensado para o seu Wi-Fi de casa; ele não oferece acesso remoto.

Cifrar o caminho não protege o celular em si. Use PIN e senha forte, e revogue aparelhos que você não usa mais.

## Se não conectar

- **O servidor parou.** Alguns fabricantes encerram apps em segundo plano para poupar bateria. Deixe o celular na tomada e confira as configurações de bateria.
- **Endereço errado.** O endereço do celular na rede pode mudar depois de reiniciar o roteador. [Por que o IP muda e como resolver](/pt/blog/ip-do-servidor-caseiro-muda-android-mdns/) mostra as três saídas.
- **Redes diferentes.** Servidor e aparelho precisam estar no mesmo Wi-Fi; rede de visitantes ou celular no 4G não alcançam o servidor.
- **Procurando uma unidade de rede.** O servidor não fica em "Rede" no Windows ou no Finder; abra um app de SFTP.

> [!warning]
> Um servidor SFTP não é backup. Ele só transporta arquivos, e o armazenamento de um celular pode falhar. Mantenha uma cópia independente do que importa.

## O que ele não faz

- Não junta vários discos em um volume e não tem RAID.
- Não fala SMB, NFS nem WebDAV, então players e apps que só leem esses protocolos não o usam.
- Não funciona fora do seu Wi-Fi de casa.

Se você precisa de algo disso, um NAS tradicional é a ferramenta certa: veja [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/).

## Perguntas frequentes

?? Um celular Android pode mesmo ser servidor SFTP?
Pode. Com um app como o DogNAS no Android 7.0 ou mais novo, o celular responde a pedidos SFTP no seu Wi-Fi e guarda os arquivos no armazenamento que você escolheu.

?? Preciso abrir portas no roteador?
Não. O DogNAS funciona dentro da sua rede doméstica e não precisa de redirecionamento de portas.

?? Qual app uso no computador?
Qualquer app de SFTP: FileZilla, WinSCP, Cyberduck ou o `sftp` do OpenSSH. Os campos estão no [guia de cada um](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).

?? SFTP é a mesma coisa que FTP?
Não. O FTP envia dados sem cifra; o SFTP roda sobre SSH e cifra a conexão.

?? Funciona com a tela do celular apagada?
Depende do aparelho: alguns fabricantes limitam apps em segundo plano para poupar bateria. Se o servidor parar sozinho, confira as configurações de bateria.

## Próximo passo

Pegue o Android antigo, instale o servidor e conecte o seu celular. O passo a passo completo está em [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/).
