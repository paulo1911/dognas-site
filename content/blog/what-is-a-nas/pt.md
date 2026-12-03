---
slug: o-que-e-um-nas-e-para-que-serve-em-casa
title: O que é um NAS e para que serve em casa?
summary: Um NAS é um armazenamento que vive na sua rede doméstica. O que é, para que serve, como difere do HD externo e da nuvem, e onde um Android antigo entra.
meta_title: O que é um NAS? Guia em palavras simples para casa | DogNAS
meta_description: O que é um NAS, para que serve em casa, como difere do HD externo e da nuvem, e o que conferir antes de escolher um.
pillar: storage
tags: [o que é nas, nas doméstico, armazenamento em rede, servidor de arquivos, servidor nas, home lab]
cover: assets/blog/what-is-a-nas/cover-pt.webp
cover_alt: Ilustração de um HD ao lado da tela do servidor DogNAS
social_image: assets/blog/what-is-a-nas/social-pt.jpg
cta: server
related: [nas-vs-android, home-nas, old-android-server, photos-3-2-1]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
Um NAS (*network-attached storage*, armazenamento ligado à rede) é um armazenamento que vive na sua rede doméstica em vez de ficar espetado em um computador só. Celulares, PCs e TVs no mesmo Wi-Fi guardam e buscam arquivos nele, sem conta em nuvem no meio. Essa é a ideia toda; o resto desta página explica para que ele serve, o que ele não é e como escolher.

> [!takeaways]
> - Um NAS é **armazenamento na sua rede**: um lugar só para os arquivos que todos os aparelhos da casa alcançam.
> - Comparado ao HD externo, ele é **compartilhado e fica sempre ligado**; comparado à nuvem, é **seu e sem mensalidade**, mas você cuida dele.
> - **NAS não é backup.** Ele guarda os arquivos; uma cópia independente os protege.
> - Você não precisa de uma caixa comprada pronta: um **Android antigo** faz o trabalho básico.

## O que é um NAS, em palavras simples

Pense num HD com um computadorzinho acoplado. O HD guarda os arquivos; o computadorzinho os oferece pela rede, e qualquer aparelho autorizado abre, salva ou apaga como se o HD estivesse ao lado. A "língua" que os aparelhos usam para conversar é um protocolo de compartilhamento, como SMB ou SFTP ([os quatro mais comuns, comparados](/pt/blog/sftp-smb-nfs-webdav-qual-protocolo-nas-caseiro/)).

## Para que serve um NAS em casa

- **Um lugar só para as fotos e vídeos da família,** em vez de espalhados por vários celulares.
- **Passar arquivos entre aparelhos** sem cabo e sem mandar para si mesmo.
- **Liberar espaço num celular cheio,** depois de conferir que os arquivos estão no NAS.
- **Guardar documentos em casa,** longe de um plano mensal de armazenamento.
- **Receber arquivos de outros aparelhos,** como câmeras e scripts que enviam pela rede.

## NAS, HD externo e nuvem

| | HD externo | NAS | Armazenamento em nuvem |
|---|---|---|---|
| Onde ficam os arquivos | Num disco que você espeta | Na sua rede doméstica | Nos servidores de uma empresa |
| Quem alcança | O computador onde ele está ligado | Todo aparelho autorizado da rede | Qualquer aparelho com a conta e internet |
| Custo mensal | Nenhum | Nenhum pelo serviço | Em geral assinatura acima de uma faixa grátis |
| Sempre disponível | Só enquanto ligado | Enquanto o NAS estiver ligado | Enquanto você tiver internet e conta |
| Quem cuida | Você | Você | A empresa |

Nenhum dos três é backup sozinho. [Fotos sem depender só da nuvem: a regra 3-2-1 em casa](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/) explica quantas cópias, em quê e onde.

## Tipos de NAS

- **Uma caixa comprada pronta,** com um ou mais discos, em geral com RAID e um painel web. É a opção mais completa e a mais cara.
- **Um PC que você monta ou reaproveita,** com um sistema de NAS. É flexível e dá trabalho e gasta energia.
- **Uma placa pequena,** como um computador de placa única com um disco. É barata, e a configuração é por sua conta.
- **Um celular ou tablet Android antigo** com um app de servidor de arquivos. Não custa nada se você já tem um, e tem limites reais. [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/) compara com honestidade.

## O que conferir antes de escolher

1. **Quanto espaço você precisa,** contando fotos e vídeos, que crescem mais rápido.
2. **Que protocolo os seus aparelhos falam.** O PC com Windows gosta de SMB; um app de celular pode conhecer só um protocolo.
3. **O que o RAID é e o que não é.** O RAID mantém o NAS funcionando se um disco falhar; ele não traz de volta um arquivo apagado e não protege contra incêndio ou roubo.
4. **Barulho, calor e energia,** já que o NAS fica ligado o dia todo.
5. **Acesso fora de casa.** Muitas caixas oferecem; isso aumenta o risco, então decida se você quer.

> [!warning]
> Um NAS é armazenamento, não backup. Discos falham, arquivos são apagados por engano e casas têm imprevistos. Mantenha uma cópia independente do que importa.

## Onde o DogNAS entra

O DogNAS transforma um **celular ou tablet Android (7.0 ou mais novo)** em um pequeno servidor de arquivos no seu Wi-Fi de casa. O resumo honesto:

- **Faz:** guardar e servir arquivos em casa, parear celulares com QR Code e PIN, dar a cada pessoa um perfil com pastas próprias e ser acessado do PC por um app de SFTP.
- **Não faz:** RAID, juntar discos, falar SMB, NFS ou WebDAV, nem funcionar fora do seu Wi-Fi de casa.

Para fotos, documentos e passar arquivos em casa, isso basta. Para RAID, unidade de rede do Windows ou muita gente assistindo ao mesmo tempo, um NAS comprado pronto é a ferramenta melhor.

## Perguntas frequentes

?? Um NAS precisa de internet?
Não. Ele funciona na sua rede doméstica. A internet só importa se você escolher acessá-lo de fora, o que aumenta o risco.

?? NAS é a mesma coisa que nuvem?
Não. O NAS é armazenamento em casa, que é seu e você cuida; a nuvem é armazenamento nos servidores de uma empresa, em geral pago acima de uma faixa grátis.

?? Preciso de RAID?
Para começar, não. O RAID ajuda o NAS a continuar funcionando quando um disco falha, mas não é backup. Uma cópia independente importa mais.

?? Um celular antigo pode ser um NAS?
Para arquivos em casa, sim, com limites. Não tem RAID e depende de o aparelho ficar ligado. Veja [como transformar um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/).

?? Qual a diferença entre NAS e HD externo?
O HD externo atende um computador por vez e só enquanto está ligado. O NAS atende todo aparelho autorizado da rede e fica ligado.

## Próximo passo

Se você tem um Android antigo na gaveta, [este passo a passo](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/) leva da instalação ao primeiro arquivo. Se ainda está decidindo, leia [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/).
