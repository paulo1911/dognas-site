---
slug: copiar-fotos-do-celular-para-o-seu-servidor-automaticamente
title: Copie as fotos do celular para o seu próprio servidor, automaticamente e sem nuvem
summary: Como o DogNAS Client copia as fotos e vídeos do seu Android para um servidor seu, em casa, de tempos em tempos; o que ele faz, o que não faz e como ligar.
meta_title: Copiar fotos do celular para o seu servidor, sem nuvem | DogNAS
meta_description: Fotos lotando o Android? O DogNAS Client copia fotos e vídeos novos para o seu servidor em casa pelo Wi-Fi, sem nuvem. Como configurar e o que ele não faz.
pillar: storage
tags: [cópia de fotos, fotos do android, servidor em casa, sem nuvem, cópia automática, liberar espaço]
tested: Moto e20 · Android 11 · DogNAS Client 1.2.0 copiando para um servidor DogNAS 1.1.12 num Moto G Play · 2026-12-02
cover: assets/blog/photo-auto-copy/cover-pt.webp
cover_alt: Ilustração de um celular com uma seta tirando arquivos ao lado da tela do DogNAS Client
social_image: assets/blog/photo-auto-copy/social-pt.jpg
cta: client
related: [free-phone-space, photos-3-2-1, google-storage-full, old-android-server, whatsapp-media]
status: published
translation_review: reviewed
reviewed_by: Paulo Leite
created: 2026-12-02
published: 2026-12-02
updated: 2026-12-02
---
**O DogNAS Client pode copiar sozinho as fotos e vídeos do seu Android para um servidor DogNAS em casa**, a cada poucas horas, pelo seu Wi-Fi e sem nenhuma conta de nuvem no meio. Você escolhe os álbuns, liga a opção uma vez e as fotos novas passam a ir para o seu próprio servidor. É uma cópia, não um cofre: ele acrescenta arquivos no servidor e nunca apaga nada do celular.

> [!takeaways]
> - A cópia automática é um recurso **Pro** do DogNAS Client (compra única, sem assinatura) e **só funciona no Android**. Enviar arquivos manualmente continua grátis.
> - Ela roda a cada cerca de 6 horas em segundo plano, ou quando você toca em "Fazer backup agora", e por padrão só no Wi-Fi.
> - Ela **nunca apaga** nada do celular nem do servidor e **não restaura**. Quem decide quando liberar espaço é você.
> - Sozinha, não é um backup. Guarde uma segunda cópia do que você não pode perder.

## O que ela faz, em poucas palavras

Você pareia o celular com um servidor DogNAS (um [Android antigo serve de servidor de arquivos](/pt/blog/transformar-android-antigo-em-servidor-de-arquivos/)). No Client, abra **Backup**, escolha os álbuns (ou deixe todos) e ligue **Fazer backup das fotos automaticamente**. Dali em diante o celular confere de tempos em tempos se há fotos ou vídeos que o servidor ainda não tem e os envia.

O que você recebe:

- **Uma rotina por DogNAS.** Cada servidor pareado tem as suas configurações e o seu contador.
- **Álbuns ou pastas.** Escolha álbuns específicos ou acrescente pastas comuns (por exemplo, a de um app de câmera). Os arquivos novos delas vão para `Backup/<nome do celular>/<pasta>` no seu servidor.
- **Só o que é novo, se você quiser.** "Incluir fotos que já estão no celular" decide se a primeira execução também envia as que você já tem.
- **Condições sob seu controle.** Só no Wi-Fi (padrão), só carregando, vídeos ligados ou desligados.
- **Uma tela de status** com a última execução, quantos arquivos foram copiados e quantos estão esperando.

## Passo a passo

Você precisa de um servidor DogNAS em casa, ligado, e do DogNAS Client 1.2.0 ou mais novo no celular Android. A cópia automática exige o plano Pro; o resto do Client é grátis.

1. **Pareie o celular com o servidor.** Abra o DogNAS Client, toque em Escanear QR Code, aponte a câmera para o QR Code do servidor e digite o PIN de 4 dígitos.
2. **Abra Backup** a partir do cartão do DogNAS na tela inicial do Client.
3. **Escolha os álbuns primeiro.** Toque em Álbuns. O Android pede permissão para ler fotos e vídeos: permita. Marque o álbum que quiser ou deixe "Todos os álbuns".
4. **Decida sobre as fotos que já existem.** Deixe "Incluir fotos que já estão no celular" ligado se quiser que a primeira execução envie também a sua biblioteca atual.
5. **Ligue "Fazer backup das fotos automaticamente".** Deixe "Somente no Wi-Fi" ligado, a menos que o seu plano de dados seja generoso.
6. **Toque em "Fazer backup agora"** para rodar uma vez e ver funcionando. O status mostra o número de arquivos copiados.
7. **Confira no servidor.** Abra a lista de arquivos do Client, entre na pasta de destino e abra alguns arquivos. Para álbuns, a pasta padrão se chama `Fotos do celular`, como na captura abaixo.

![Tela Backup do DogNAS Client com a cópia automática ligada, só no Wi-Fi, fotos e vídeos e um álbum selecionado.](assets/blog/photo-auto-copy/settings-pt.webp)

![As fotos copiadas no servidor DogNAS, em miniaturas, no explorador de arquivos do Client.](assets/blog/photo-auto-copy/grid-pt.webp)

## O que testamos e o que ainda não

Rodamos em celulares de verdade, com fotos de teste geradas, nunca pessoais. O Client num Moto e20 (Android 11) copiou para um servidor DogNAS num Moto G Play (Android 7.1). Em rodadas anteriores usamos também um Moto G Play e um Moto G100 (Android 12) como celulares: execução em segundo plano com o app fechado, várias rodadas encadeadas, sem duplicatas depois de reinstalar o app, retomada de um arquivo enviado pela metade e um servidor inacessível sem travar outro.

**Ainda não testamos:** Android 14 ou mais novo, uma execução longa na bateria sem carregador e uma execução real sem ninguém mexendo a cada 6 horas. Os fabricantes também limitam o trabalho em segundo plano: o Android pode atrasar uma execução por horas se o celular estiver parado ou com pouca bateria. Se precisar agora, toque em "Fazer backup agora".

> [!warning]
> A primeira cópia de uma biblioteca grande é dividida em várias execuções: no máximo 300 arquivos entram na fila por rodada, então milhares de fotos levam algumas rodadas. Em celulares antigos e Wi-Fi lento a velocidade é modesta: nos nossos testes, um vídeo de 2 GB levou cerca de uma hora entre dois celulares antigos.

## Limites que você precisa conhecer

- **Mesmo servidor e mesmo Wi-Fi.** O celular precisa alcançar o DogNAS. Fora de casa, a execução termina como "sem conexão" e tenta de novo mais tarde.
- **Uma foto salva de novo por outro app é um arquivo novo.** Ela é copiada outra vez. Se já existir no servidor um arquivo com o mesmo nome, os dois são mantidos (`foto (1).jpg`); nada é substituído.
- **Edições.** Um arquivo que você edita e salva vira uma nova versão no servidor; a antiga continua lá.
- **Sem apagar, sem restaurar.** O servidor pode encher: confira o espaço livre. Para trazer uma foto de volta ao celular, copie-a pelo Client, manualmente.
- **Só Android.** No iPhone o Client não copia fotos sozinho.
- **Plano grátis.** O plano grátis gerencia até 64 GB no servidor. O Pro libera todo o armazenamento do aparelho e, no Client, esta cópia automática.

## Usar para liberar espaço

Copiar é a primeira metade de liberar espaço. Depois de conferir que as suas fotos estão no servidor, você pode apagá-las do celular por conta própria. Não apague antes de abrir alguns arquivos no servidor e comparar as quantidades. Para a rotina completa, veja [como liberar espaço no celular Android](/pt/blog/como-liberar-espaco-no-celular-android/) e, para a mídia do WhatsApp, [este guia](/pt/blog/whatsapp-lotando-o-celular-como-liberar-espaco/).

## É uma cópia, não um cofre

Um servidor em casa é mais um lugar para as suas fotos, não o único. O disco pode falhar, e a casa pode ter incêndio ou roubo. A [regra 3-2-1 para fotos](/pt/blog/fotos-sem-depender-so-da-nuvem-regra-3-2-1/) explica como manter uma segunda cópia em outro lugar. Se a sua conta de nuvem está cheia, veja [o que fazer quando o Google Fotos lota](/pt/blog/google-drive-fotos-cheio-guardar-em-casa/).

## Perguntas frequentes

?? Preciso de nuvem ou de conta?
Não. A cópia vai do seu celular para o seu servidor pelo Wi-Fi de casa. Não há conta no meio.

?? Ela apaga as fotos do celular?
Não. Só copia. Apagar é sempre decisão sua.

?? É grátis?
Enviar arquivos manualmente é grátis. A cópia automática faz parte do Pro, uma compra única, sem assinatura.

?? Funciona no iPhone?
Ainda não. A cópia automática é só para Android.

?? Isso é um backup?
É uma cópia para um lugar que você controla. Um backup também precisa de uma segunda cópia em outro lugar, e o DogNAS não restaura nada sozinho.

## Resumo

Instale o DogNAS num Android antigo, pareie o seu celular, escolha os álbuns e ligue a cópia automática. Confira a primeira execução no servidor, guarde uma segunda cópia do que importa e só apague do celular quando tiver certeza. O DogNAS Client está no Google Play.
