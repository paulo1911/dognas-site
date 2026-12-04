---
slug: alternativa-ao-google-fotos-em-casa-sem-mensalidade
title: Alternativa ao Google Fotos em casa, sem mensalidade: o que você ganha e o que perde
summary: Dá para guardar as suas fotos num servidor em casa em vez de pagar por espaço na nuvem. O que isso entrega, o que tira e para quem serve.
meta_title: Alternativa ao Google Fotos em casa, sem mensalidade | DogNAS
meta_description: Uma alternativa ao Google Fotos em casa, sem mensalidade: o que você ganha, o que perde (busca, compartilhamento, acesso de fora) e onde o DogNAS entra.
pillar: storage
tags: [alternativa ao google fotos, nuvem própria em casa, armazenamento de fotos, sem mensalidade, nas doméstico, android nas]
cover: assets/blog/google-photos-alternative/cover-pt.webp
cover_alt: Ilustração de uma nuvem com uma moeda ao lado da tela do DogNAS Client Lite
social_image: assets/blog/google-photos-alternative/social-pt.jpg
cta: server
related: [google-storage-full, photo-auto-copy, photos-3-2-1, cloud-subscription-savings]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-03
published: 2026-12-03
updated: 2026-12-03
---
**Dá para guardar as suas fotos num servidor em casa em vez de pagar por espaço na nuvem, mas é uma troca, não uma cópia do Google Fotos.** Em casa você ganha espaço seu, sem mensalidade e sem conta no meio. Você perde a busca por rosto ou lugar, o compartilhamento por link e o acesso de qualquer lugar. Esta página mostra os dois lados para você decidir.

> [!takeaways]
> - **Ganha:** as fotos num disco seu, sem assinatura e sem conta entre você e os arquivos.
> - **Perde:** busca inteligente, compartilhamento por link, memórias e acesso fora de casa.
> - O DogNAS copia as fotos do seu Android para um servidor pelo **Wi-Fi de casa** e as mostra no Client. Ele **não** reconhece rostos e **não** tem galeria na web.
> - Um servidor em casa **não é backup**. Mantenha uma segunda cópia do que não dá para repor.

## O que você ganha em casa e o que perde

| | Serviço de fotos na nuvem | Fotos num DogNAS em casa |
|---|---|---|
| Onde ficam os arquivos | Nos servidores de uma empresa | Num Android seu, no seu Wi-Fi |
| Custo | Faixa grátis, depois assinatura | Sem assinatura pelo serviço; o Pro é compra única |
| Acesso fora de casa | Sim | Não, só no seu Wi-Fi de casa |
| Busca por rosto, lugar ou objeto | Sim | Não, você navega pelas pastas e busca pelo nome |
| Compartilhar álbum por link | Sim | Não |
| Cópia automática do celular | Sim | Sim, só Android, no Client Pro |
| Quem cuida do disco | A empresa | Você |

Se a coluna da direita é o que você quer, continue. Se você precisa todo dia dos recursos da coluna da esquerda, mantenha a nuvem e use o servidor para o volume.

## O que o DogNAS faz com fotos

- **Copia as fotos e vídeos do celular para o seu servidor** a cada poucas horas, por álbuns ou pastas, pelo Wi-Fi. É um recurso do Client Pro no Android; veja [como a cópia automática funciona e o que testamos](/pt/blog/copiar-fotos-do-celular-para-o-seu-servidor-automaticamente/).
- **Mostra no DogNAS Client:** uma grade com miniaturas e visualizadores de fotos e vídeos.
- **Dá a cada pessoa um perfil** com PIN e pastas próprios.
- **Mantém tudo na sua rede:** nenhuma conta em nuvem entra no caminho.

O que ele **não** faz: reconhecimento de rosto ou de objetos, compartilhamento por link, galeria na web, edição nem acesso fora de casa. Ele também fala só SFTP, então não há unidade de rede no Windows; o PC usa um app de SFTP.

## Como montar

1. **Tenha um servidor.** [Um Android antigo vira um](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/); ligue na tomada, escolha onde ficam os arquivos e toque em Iniciar.
2. **Pareie o celular** com o DogNAS Client pelo QR Code e PIN do perfil.
3. **Ligue a cópia automática** em Backup (Pro, Android), ou envie álbuns à mão, o que continua grátis.
4. **Traga a biblioteca antiga** se quiser: [exporte pelo Google Takeout e leve para o servidor](/pt/blog/google-drive-fotos-cheio-guardar-em-casa/).
5. **Confira antes de apagar** qualquer coisa na nuvem, e só então libere o espaço.

## Para quem serve

- Você paga por armazenamento principalmente para guardar fotos e raramente compartilha por link.
- Você está em casa na maior parte do tempo em que vê as fotos, ou não se importa de esperar chegar.
- Você tem um Android antigo e um carregador, e aceita cuidar de um disco.

## Quem deve manter a nuvem

- Você mostra álbuns a parentes por link toda semana.
- Você busca fotos por pessoa ou lugar.
- Você precisa das fotos fora de casa, sem nada para configurar.

Um meio-termo funciona bem: manter os últimos meses na nuvem e mandar o resto para casa. [Como economizar nas assinaturas de armazenamento em nuvem](/pt/blog/como-economizar-assinaturas-de-armazenamento-em-nuvem/) cobre a parte dos custos.

> [!warning]
> Um servidor em casa não é backup. Discos falham, celulares são roubados e casas têm imprevistos. Mantenha uma cópia independente das fotos que não dá para repor: [a regra 3-2-1 em casa](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/) explica quantas cópias e onde.

## Perguntas frequentes

?? Posso usar o DogNAS no lugar do Google Fotos?
Para guardar e ver as fotos em casa, sim. Para busca por rosto, compartilhamento por link ou acesso fora de casa, não: isso continua com o serviço na nuvem.

?? É grátis?
O servidor é grátis, com 64 GB gerenciados no plano Free. A cópia automática do celular é um recurso Pro do DogNAS Client, comprado uma vez, sem assinatura.

?? Funciona no iPhone?
Dá para navegar e enviar arquivos à mão com o DogNAS Client. A cópia automática de fotos é só para Android.

?? Consigo ver as fotos quando estou fora de casa?
Não. O DogNAS funciona no seu Wi-Fi de casa e não oferece acesso remoto.

?? Perco as fotos se o celular-servidor quebrar?
Pode perder: uma única cópia em casa é frágil. Guarde uma segunda cópia em outro lugar.

## Próximo passo

Comece pela cópia que dá para conferir: [transforme um Android antigo em servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/) e depois [copie as fotos automaticamente](/pt/blog/copiar-fotos-do-celular-para-o-seu-servidor-automaticamente/). Se a ideia é nova, leia [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
