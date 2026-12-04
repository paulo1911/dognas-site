---
slug: raid-nao-e-backup-nas-domestico-sem-raid
title: "RAID não é backup: por que um servidor doméstico sem RAID ainda pode ser seguro"
summary: O RAID mantém o servidor funcionando quando um disco morre. Ele não protege de apagar um arquivo, de um incêndio ou de um roubo. O que fazer no lugar, e onde o DogNAS se encaixa.
meta_title: RAID não é backup: servidor doméstico sem RAID | DogNAS
meta_description: RAID não é backup. Do que ele protege, do que não protege e como guardar cópias dos seus arquivos em casa sem RAID, com um segundo disco e a regra 3-2-1.
pillar: storage
tags: [raid não é backup, raid ou backup, regra 3-2-1, nas doméstico, backup em casa, android nas]
cover: assets/blog/raid-is-not-backup/cover-pt.webp
cover_alt: Ilustração de uma caixa de NAS diante de um celular ao lado da tela do servidor DogNAS
social_image: assets/blog/raid-is-not-backup/social-pt.jpg
cta: server
related: [photos-3-2-1, home-nas, nas-vs-android, old-laptop-hdd, what-is-a-nas]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-04
published: 2026-12-04
updated: 2026-12-04
---
**RAID não é backup.** O RAID mantém os seus arquivos disponíveis quando um disco falha. O backup guarda uma cópia separada, à qual você pode voltar quando algo mais dá errado: uma pasta apagada, um vírus, uma queda de energia, um incêndio ou um roubo. Um servidor doméstico sem RAID e com bom hábito de backup é mais seguro do que uma caixa com RAID sem nada por trás.

> [!takeaways]
> - **O RAID protege de uma coisa só:** um disco que morre enquanto os outros continuam funcionando.
> - **Ele não protege de:** apagar ou sobrescrever um arquivo, ransomware, defeito na caixa, incêndio, enchente ou roubo. Um erro é copiado para todos os discos de uma vez.
> - **O DogNAS não tem RAID.** Ele guarda os arquivos em um só disco, então a segunda cópia é com você, e é simples de fazer.
> - **O hábito que funciona:** pelo menos **duas cópias em discos diferentes**, e uma delas **fora de casa**. É a [regra 3-2-1](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/).

## O que o RAID faz, em um minuto

O RAID junta vários discos para agirem como um só. Nas configurações comuns, um disco pode quebrar e os dados continuam legíveis, então o servidor segue funcionando enquanto você troca o disco. Isso é **disponibilidade**: menos tempo parado quando o hardware falha.

## O que o RAID não faz

O RAID espelha o que acontece com os seus dados. Se você apaga uma pasta, a exclusão vale em todos os discos. Se um vírus criptografa os arquivos, ele criptografa todos. Se a caixa é roubada ou pega fogo, todos os discos vão junto. Nenhum desses casos é um disco falhando, então o RAID não ajuda.

| O que dá errado | O RAID ajuda? | Uma cópia separada ajuda? |
|---|---|---|
| Um disco morre | Sim | Sim |
| Você apaga ou sobrescreve um arquivo | Não | Sim |
| Vírus ou ransomware | Não | Sim, se a cópia não fica sempre conectada |
| Incêndio, enchente, roubo | Não | Sim, se a cópia está em outro lugar |
| O próprio servidor falha | Não | Sim |

## Onde o DogNAS se encaixa

O DogNAS transforma um Android em servidor de arquivos no Wi-Fi de casa. Ele usa **um só local de armazenamento** (a memória do celular, um cartão SD ou um disco USB) e **não junta discos** nem os espelha. Isso é um limite, e dizemos isso. Também significa que a pergunta não é "qual RAID?", e sim "onde está a minha segunda cópia?".

## Uma segunda cópia simples, sem RAID

1. **Guarde os arquivos importantes em dois discos diferentes.** Por exemplo, o servidor DogNAS e um HD externo que fica desligado quase o tempo todo.
2. **Copie do servidor para o segundo disco** de vez em quando, com um app de SFTP no computador. [Como conectar](/pt/blog/acessar-dognas-pelo-filezilla-winscp-cyberduck-rclone/).
3. **Mantenha uma cópia fora de casa**, como um disco na casa de um parente, ou uma cópia na nuvem só dos arquivos que você não pode repor.
4. **Teste uma restauração uma vez.** Abra um arquivo da segunda cópia para ter certeza de que funciona.

Se quiser reaproveitar um disco de notebook como armazenamento do servidor, leia [reaproveitar o HD de um notebook antigo](/pt/blog/reaproveitar-hd-de-notebook-como-armazenamento/). Para a visão geral, veja [NAS tradicional ou servidor Android](/pt/blog/nas-tradicional-ou-servidor-android/).

> [!warning]
> Um servidor em casa, com ou sem RAID, não é a sua única cópia. Celulares, discos e Wi-Fi falham. Mantenha uma segunda cópia do que não dá para repor.

## Perguntas frequentes

?? O RAID 1 (espelho) é backup?
Não. São dois discos com os mesmos dados, então um arquivo apagado some dos dois. Ele protege de um disco falhar, não de erros.

?? Então por que as pessoas compram NAS com RAID?
Por disponibilidade e capacidade. Se um disco quebra, a família continua usando o servidor. É um bom recurso, desde que você não o trate como o backup.

?? O DogNAS precisa de RAID?
Não. O DogNAS guarda os arquivos em um disco e não gerencia RAID. O que importa é ter uma segunda cópia em outro lugar.

?? Com que frequência devo copiar para o segundo disco?
Com a frequência com que você aceita perder o que mudou desde a última cópia. Para fotos da família, uma vez por semana ou depois de uma viagem é um bom hábito.

## Próximo passo

Leia [fotos sem depender só da nuvem: a regra 3-2-1 em casa](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/) e depois [o que é um NAS e para que serve em casa](/pt/blog/o-que-e-um-nas-e-para-que-serve-em-casa/).
