*Idioma: [English](LAUNCH.md) · **Português***

# Kit de lançamento

Tudo o que vai para o GitHub e para fora numa versão, pronto para colar: a vitrine do
repositório, a versão para baixar e os posts que levam gente até ela. A listagem da loja da
Elgato tem arquivo próprio, o [marketplace/LISTING.pt-BR.md](marketplace/LISTING.pt-BR.md).

Os textos que vão para o GitHub e para os Reddits em inglês ficam em inglês, porque é a língua do
repositório; eles estão no [LAUNCH.md](LAUNCH.md) e não se repetem aqui. Este arquivo explica
o que cada um é e traz o que é em português: o post do Reddit brasileiro e o do LinkedIn.

As imagens são geradas, não feitas à mão: o `npm run promo` (em `streamdeck-plugin/`)
redesenha tudo a partir das mesmas funções que desenham a tecla física. Mudaram as teclas,
rode de novo.

## Configurações do repositório

| Campo | Valor |
|---|---|
| Visibilidade | Público |
| Descrição | o bloco em inglês do [LAUNCH.md](LAUNCH.md#repository-settings) — 233 dos 350 caracteres que o GitHub permite |
| Site | `https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a` |
| Tópicos | `stream-deck` `streamdeck-plugin` `elgato` `tuya` `smart-life` `smart-home` `home-automation` `local-control` `windows` |
| Prévia social | [img/social-preview-en.png](img/social-preview-en.png) — 1280×640 |
| Issues | ligadas |
| Relato privado de vulnerabilidade | ligado — o [SECURITY.pt-BR.md](../SECURITY.pt-BR.md) manda as pessoas para esse botão, e ele não existe até a opção ser ativada |

A descrição diz, em português: plugin do Stream Deck para aparelhos compatíveis com Tuya
(Smart Life, Tuya Smart) — luzes, tomadas, interruptores de parede, persianas, sensores e cenas,
comandados pela sua própria rede em cerca de 100 ms, com o estado ao vivo em cada tecla.
Windows, pt/en/es, GPL-3.0.

A prévia social só sobe à mão: *Settings → General → Social preview → Edit*. O resto da
tabela sai pelos comandos do [LAUNCH.md](LAUNCH.md#repository-settings).

A versão em português da prévia, [img/social-preview-pt.png](img/social-preview-pt.png),
não vai para o GitHub (ele aceita uma só). Ela serve para o post em português.

## A versão

| Campo | Valor |
|---|---|
| Tag | `v1.2.0` |
| Título | `Tua Casa 1.2.0` |
| Arquivo | `dist/com.felipedrummond.tuacasa.streamDeckPlugin`, gerado pelo `npm run pack` no commit da tag |

O número da tag tem de bater com o `Version` do manifest (`1.2.0.0` — o Stream Deck quer
quatro dígitos). As notas de cada versão abrem com o que mudou desde a anterior e depois
repetem a instalação e os recursos, para quem chega pela primeira vez. O histórico completo
está no [CHANGELOG.pt-BR.md](../CHANGELOG.pt-BR.md).

As notas da versão estão em inglês no [LAUNCH.md](LAUNCH.md#the-release). Dizem: o que há de
novo na 1.2.0 (a tecla de Sensor, com uma ou duas medidas ao vivo, inclusive as de um
termostato, que só mostra e nunca liga nem desliga; as teclas que se recuperam sozinhas quando
o processo de fundo reinicia; as correções da 1.1.1, para quem vem da 1.1.0; e instalar por
cima de uma versão anterior mantém as teclas e a conta pareada, sem reescanear); como instalar (baixar, dois cliques, parear com o
código de usuário e o QR, Python já dentro); as cinco ações e a rota local de ~100 ms, com a
nuvem para o que não está na rede; os requisitos; o link para o LIMITS; e o aviso de marcas
registradas.

## Posts de divulgação

Leia as regras de autopromoção de cada comunidade antes de postar; algumas pedem flair,
outras uma proporção de outras participações. Anexe a prévia social ou, melhor, o vídeo de
demonstração.

Os três posts do Reddit em inglês — r/StreamDeck, r/homeautomation (ou r/smarthome) e
r/smartlife — estão no [LAUNCH.md](LAUNCH.md#announcement-posts). O primeiro fala com quem tem
Stream Deck. O segundo fala com quem entende de automação residencial, e por isso traz as
medições. O terceiro, curto e pessoal de propósito, fala com quem usa o app Smart Life e já sabe o que
é um Stream Deck.

**Reddit em português** — r/brdev, com a flair de projeto, e as comunidades brasileiras de
Stream Deck ou de casa inteligente que estiverem ativas. Anexe a
[prévia em português](img/social-preview-pt.png):

```text
Título: Fiz um plugin gratuito que põe as luzes e tomadas Smart Life / Tuya no Stream Deck, e ele acabou de entrar na loja da Elgato

Corpo:
A minha casa roda com interruptores, tomadas e motores de persiana baratos, desses que a gente pareia pelo app Smart Life. Cansei de desbloquear o celular para acender um abajur e escrevi um plugin de Stream Deck para eles. Ele acabou de ser aprovado no Elgato Marketplace, então agora instala com um clique.

O que uma tecla faz:

- Luz e tomada: liga e desliga, com o estado ao vivo. A tecla acende quando a luz está acesa e mostra os watts quando a tomada mede. Se alguém mexe pelo celular, a tecla acompanha em poucos segundos.
- Cada tecla do interruptor de parede vira uma tecla no Deck, então um interruptor de quatro teclas vira quatro, cada uma com o seu nome.
- Persiana: abre, fecha, para ou anda um passo que você escolhe. A tecla desenha a persiana onde ela realmente está.
- Cena: dispara uma que você montou no app, ou grava o que está ligado agora e repete com um toque.
- Apagar tudo: só funciona se você segurar a tecla. Um toque sem querer não faz nada.

Os comandos vão direto pela rede de casa, sem dar a volta pela internet. Manter uma conexão aberta com cada aparelho derrubou o toque de 404 ms para 101 ms aqui em casa. O aparelho que recusa conexão local cai sozinho para a nuvem, e a tecla ganha um pontinho azul quando isso acontece.

O pareamento acontece dentro do painel do Stream Deck: você digita o código de usuário do app Smart Life, escaneia um QR com o mesmo app e pronto. Sem terminal, sem conta de desenvolvedor na Tuya, e o Python já vem dentro do plugin.

Por dentro, é TypeScript sobre o SDK do Stream Deck conversando com um processo em Python que segura as conexões locais. A IA escreveu boa parte do código, e o meu trabalho foi testar, medir e decidir.

Só para Windows. Gratuito e de código aberto (GPL-3.0), com interface em português, inglês e espanhol.

Loja da Elgato: https://marketplace.elgato.com/product/tua-casa-6cea9a78-5744-491b-886a-fbcbb99b672a
Código: https://github.com/ffapd1989/tuacasa

Quem já usa o Home Assistant com controle local da Tuya, leia o LIMITS.md antes: cada aparelho aceita uma conexão local por vez, e o pareamento usa a identidade de app que a Tuya deu à integração do Home Assistant.

Quero saber quais aparelhos funcionaram aí e quais não.
```

**LinkedIn**, com a [prévia em português](img/social-preview-pt.png):

```text
Coloquei a minha casa no Stream Deck.

Interruptores, tomadas e motores de persiana baratos, desses que funcionam pelo app Smart Life, agora respondem a uma tecla. E a tecla responde de volta: acende quando a luz está acesa, mostra quantos watts a tomada puxa e se atualiza sozinha quando alguém mexe pelo celular.

O Tua Casa conversa com os aparelhos direto pela rede de casa, sem dar a volta pela internet: cerca de 100 ms por toque. O que não aceita conexão local cai sozinho para a conta, sem ninguém precisar escolher.

O pareamento acontece dentro do próprio Stream Deck: você digita o código de usuário do app e escaneia um QR. Sem terminal, sem conta de desenvolvedor, sem instalar Python — vai tudo dentro de um arquivo só.

É gratuito e de código aberto (GPL-3.0), para Windows, com interface em português, inglês e espanhol.

https://github.com/ffapd1989/tuacasa
```

## Vídeo de demonstração

É o que faz um post funcionar, e a listagem da loja usa a mesma filmagem
([marketplace/LISTING.pt-BR.md](marketplace/LISTING.pt-BR.md#vídeo-de-demonstração)). Uma
tecla de verdade comandando um aparelho de verdade é a única coisa que as imagens geradas não
mostram.

- De 30 a 60 segundos, MP4, 1920×1080, ou um GIF de menos de 10 MB para o README
- O Deck e o cômodo no mesmo quadro, para que o toque e a luz acendendo sejam um evento só
  na tela

As tomadas, em ordem:

1. Um toque numa tecla **Luz**: o abajur do cômodo acende e a tecla acende junto.
2. O mesmo abajur apagado **pelo celular**: a tecla apaga sozinha, segundos depois.
3. Uma tecla **Persiana** tocada duas vezes: a persiana desce, e o desenho na tecla
   acompanha.
4. **Apagar tudo** segurado: tudo apaga.
5. O painel, rapidamente: a lista de aparelhos e a galeria de ícones.

O que uma gravação não pode mostrar: o código de usuário, o QR, ids de aparelho ou chaves
locais na Atividade, e nada na tela que diga onde fica a casa.

## Antes de anunciar

- [ ] Todo commit da versão enviado para a `main`
- [ ] Repositório público, com descrição, site e tópicos, e o relato privado de
      vulnerabilidade ligado (os comandos do [LAUNCH.md](LAUNCH.md#repository-settings))
- [ ] Prévia social enviada à mão
- [ ] `npm run pack` no commit da tag, e a versão criada com esse arquivo
- [ ] Instalado a partir da versão numa máquina que não seja a do autor, sem Python e sem
      Node, seguindo só o README: baixar, dois cliques, parear, tocar uma tecla. É a
      checagem que pega o passo que só funciona porque a máquina do autor já tinha algo
- [ ] O selo de download do README resolve (ele lê a versão mais recente, então só funciona
      depois que o repositório fica público)
