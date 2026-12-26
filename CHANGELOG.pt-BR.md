*Idioma: [English](CHANGELOG.md) · **Português***

# Histórico de versões

## 1.2.0 — ainda não lançada

**Novo**

- Uma tecla de **Sensor** mostra uma ou duas medidas ao vivo: temperatura, umidade, bateria,
  watts, volts e o que mais o aparelho medir e declarar com unidade. Um termostato mostra a
  temperatura que mede e a que foi programada. Cada medida pode vir sozinha, com ícone ou com
  um texto seu, e a segunda pode ser de outro aparelho.
- A tecla só mostra. Um toque relê os valores e não liga nem desliga nada.
- Não é preciso reescanear depois de atualizar: as medidas dos aparelhos que você já tem
  aparecem cerca de dez segundos depois que o plugin inicia.

**Corrigido**

- Se o processo de fundo do plugin parava e voltava, todas as teclas ficavam congeladas na
  última imagem até você trocar de página. Agora, elas voltam a acompanhar os aparelhos
  sozinhas.

**Bom saber**

- Sensores a pilha dormem e só avisam de tempos em tempos, então as teclas deles vão pela
  nuvem e só mudam quando o sensor acorda. O [LIMITS.pt-BR.md](LIMITS.pt-BR.md) explica.

## 1.1.1 — 26/12/2026

**Corrigido**

- Um aparelho que vai pela nuvem podia ser desligado pela tecla, e não religado, ou o
  contrário, até o próximo reescaneamento. Agora, cada toque faz o oposto do anterior.
- Mudanças feitas no app Smart Life, ou no próprio aparelho, agora chegam às teclas dos
  aparelhos que vão pela nuvem.
- Um toque num aparelho que não responde na sua rede esperava minutos, e a tecla podia
  mostrá-lo como ligado ou desligado mesmo assim. Agora, a tecla avisa em segundos, fica como
  estava, e o toque não é executado mais tarde, quando ninguém espera.
- Um aparelho que parou de responder era procurado várias vezes por minuto, sem fim. Agora, o
  plugin espera mais a cada falha, até cerca de três minutos, e tenta na hora quando você
  toca na tecla.
- Algumas tomadas e alguns interruptores nunca apareciam na lista, porque chamam o
  liga/desliga de `switch`, e não de `switch_1`. Agora aparecem, e o **Apagar tudo** também
  os desliga.

## 1.1.0 — 15/12/2026

**Novo**

- Aparelhos que aparecem na sua rede passam a usá-la sozinhos, sem *Reescanear rede*: o que
  o último escaneamento perdeu, o que estava desligado durante o pareamento, o que o roteador
  levou para outro endereço. O plugin escuta a rede por 18 segundos quando liga e depois a
  cada cinco minutos, e só troca o caminho de um aparelho que aceita a chave guardada para
  ele.

**Mais rápido**

- O *Reescanear rede* leva cerca de 20 segundos, e não mais cerca de um minuto.
- Depois que o computador liga, os aparelhos que vão pela nuvem e as cenas do seu app ficam
  prontos em cerca de 10 segundos, e não mais cerca de 40.

**Corrigido**

- Depois de reescanear, um aparelho num endereço novo só voltava quando o plugin reiniciava.

**Bom saber**

- O Windows deixa um só programa por vez escutar os aparelhos Tuya na rede. Outra
  ferramenta Tuya local no mesmo computador, como o Home Assistant, agora reveza com o
  plugin. O [LIMITS.pt-BR.md](LIMITS.pt-BR.md) explica.
- O [LIMITS.pt-BR.md](LIMITS.pt-BR.md) não diz mais que um aparelho que recusa a chave passa
  sozinho para a nuvem. Isso ainda não acontece: a tecla dele aparece sem resposta até você
  reparear o aparelho no app e reescanear.

## 1.0.1 — 21/11/2026

- O ícone do plugin traz o nome, "Tua Casa", e fica fácil de achar no app do Stream Deck.

## 1.0.0 — 08/11/2026

- Primeira versão: luzes, tomadas, interruptores de parede, persianas e cenas de aparelhos da
  plataforma Tuya® ou Smart Life®, pela sua própria rede, com o estado ao vivo em cada
  tecla.
