---
slug: home-lab-com-orcamento-zero-android-antigo
title: Home lab com orçamento zero: o que um Android antigo faz e o que não faz
summary: Um Android antigo é o primeiro nó de um home lab, de graça: um servidor de arquivos privado acessado por SFTP. O que ele ensina, o que não faz e quando subir de nível.
meta_title: Home lab barato com um Android antigo, orçamento zero | DogNAS
meta_description: Comece um home lab com o Android antigo que você já tem: o que ele faz bem (servidor de arquivos por SFTP), o que não faz (containers, RAID, SMB) e quando subir.
pillar: reuse
tags: [home lab, home lab barato, android antigo, servidor doméstico, sftp, servidor de arquivos]
cover: assets/blog/home-lab-zero-budget/cover-pt.webp
cover_alt: Ilustração de um celular com faíscas de ideias ao lado da tela do servidor DogNAS
social_image: assets/blog/home-lab-zero-budget/social-pt.jpg
cta: server
related: [old-android-server, sftp-vs-smb, ip-changes-mdns, nas-vs-android]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
**Dá para começar um home lab com o Android antigo da gaveta, sem gastar nada, desde que você peça a ele o trabalho certo: um servidor de arquivos privado acessado por SFTP.** Ele ensina habilidades de verdade (rede, SSH, scripts, cópias) e para onde começam os containers, o RAID e as unidades de rede do Windows. Esta página lista os dois lados para você não perder um fim de semana.

> [!takeaways]
> - **Faz:** guardar arquivos em casa, parear com QR Code e PIN e responder SFTP a um PC, a um script ou a uma ferramenta como o rclone.
> - **Não faz:** rodar containers ou máquinas virtuais, juntar discos (sem RAID), falar SMB, NFS ou WebDAV, nem funcionar fora do seu Wi-Fi de casa.
> - **Custa:** nada, se você já tem o celular, um carregador e o seu Wi-Fi.
> - **É um primeiro nó, não um cofre:** mantenha uma segunda cópia de tudo o que não dá para repor.

## O que é um home lab

Um home lab é um canto da sua rede onde você experimenta: um servidor, um script, um jeito novo de guardar arquivos. Você está ali para aprender, então quebrar algo faz parte do plano. Por isso um Android antigo é um bom ponto de partida: é de graça, silencioso e difícil de machucar.

## O que um Android antigo pode ser no seu lab

- **Um servidor de arquivos.** [O DogNAS transforma o aparelho em um](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/): escolha onde os arquivos ficam e toque em Iniciar.
- **Um destino para os seus scripts.** Tudo o que fala SFTP pode enviar arquivos para ele: um script no PC, uma câmera que envia pela rede ou uma ferramenta como o rclone. [Este guia mostra os campos no FileZilla, WinSCP, Cyberduck e rclone](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).
- **Um jeito de aprender o básico.** Você conhece SSH e SFTP, entende por que [o IP de um servidor muda e como resolver](/pt/blog/ip-do-servidor-caseiro-muda-android-mdns/) e compara protocolos com [SFTP, SMB, NFS e WebDAV lado a lado](/pt/blog/sftp-smb-nfs-webdav-qual-protocolo-nas-caseiro/).

## O que ele não faz

| Você quer | Android antigo com DogNAS |
|---|---|
| Guardar e servir arquivos em casa | Sim |
| Receber arquivos de um script ou de uma câmera por SFTP | Sim |
| Rodar containers ou máquinas virtuais | Não, é um servidor de arquivos |
| Espelhar discos (RAID) ou juntá-los num volume | Não |
| Aparecer como unidade de rede do Windows (SMB) | Não, você usa um app de SFTP |
| Acessar de fora de casa | Não, só no Wi-Fi de casa |
| Funcionar meses direto sem ninguém olhar | Ainda não medimos |

A última linha é honesta: não publicamos uma execução longa sem acompanhamento, então não prometemos como um celular se comporta semanas na tomada. Bateria e calor fazem parte do projeto.

## Seu primeiro fim de semana, passo a passo

1. **Escolha o celular.** Android 7.0 ou mais novo, com carregador.
2. **Instale o servidor** e escolha onde os arquivos ficam (o aparelho, um cartão SD ou um pendrive USB com OTG).
3. **Pareie um celular** com o DogNAS Client por QR Code e PIN.
4. **Conecte um computador** com um app de SFTP e copie uma pasta.
5. **Fixe o endereço.** Reserve o IP do celular no roteador para ele parar de mudar.
6. **Teste um script.** Use o rclone ou o `sftp` para enviar uma pasta pelo terminal.

Pronto: um lab funcionando pelo preço de um carregador.

## Quando subir de nível

Quando você quiser containers, RAID, SMB ou acesso de fora, um PC antigo ou um NAS comprado pronto é a ferramenta melhor: veja [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/). O Android não se perde: ele pode continuar como um segundo nó, pequeno.

> [!warning]
> Um lab é um lugar para quebrar coisas, e o armazenamento de um celular pode falhar. Mantenha uma cópia independente do que não dá para repor: [a regra 3-2-1 em casa](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/).

## Perguntas frequentes

?? Dá para rodar Docker num Android antigo com o DogNAS?
Não. O DogNAS é um servidor de arquivos, não um lugar para rodar containers ou máquinas virtuais. Para isso você precisa de um PC ou de uma placa pequena.

?? Um Android antigo basta para um primeiro home lab?
Para aprender arquivos, SFTP, endereços e scripts, sim. Não basta para RAID, SMB ou serviços que precisam rodar o dia todo sem ninguém olhar.

?? Dá para acessar de fora de casa?
Não. O DogNAS funciona no seu Wi-Fi de casa e não oferece acesso remoto.

?? Quanto custa?
Nada, se você já tem o celular e um carregador. Um pendrive USB ou um cartão SD é opcional, para ter mais espaço.

?? Preciso saber Linux?
Não. O DogNAS se configura no app. Um app de SFTP ou um terminal só entram se você quiser conectar de um computador ou fazer scripts.

## Próximo passo

Comece por [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/). Se a ideia é nova, leia [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
