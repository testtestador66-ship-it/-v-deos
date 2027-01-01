# Manual do canal Poxel (shorts 3D low poly estilo PS2)

Este repositório é a base do fluxo automático do canal do YouTube "Poxel" (@poxelito-s8j).
Ele guarda o motor de renderização, os exemplos e os vídeos finais (pasta `videos/`), que o Metricool baixa pelo link público do GitHub para postar.

O dono do canal é o MaAn. Fale sempre em português do Brasil, direto e curto, sem travessões (—).


## NATURALIDADE (28/12, pedido do MaAn, VALE ACIMA DE TODAS AS REGRAS DE CÂMERA E ROSTO)

O MaAn disse que os vídeos estão estranhos: os personagens olham para a câmera quando falam com outra pessoa e se movem duro. A causa foi a regra "rosto sempre de frente", que fica CANCELADA.
- **Quem fala olha para com quem fala.** Nunca para a lente. Olhar para a câmera só em uma piada de "você viu isso?", no máximo 1 vez por vídeo e por até 0,6s.
- **Quem está em 3/4 é a CÂMERA, não o personagem.** Ela fica a uns 40 graus da linha do olhar, e os dois olhos aparecem mesmo com ele olhando para o lado. Perfil em plano aberto, com os dois no quadro, pode.
- **Use `motor/natural.js`** (cole depois do common.js) em todo personagem de toda cena:
  - `vivo(st, t, { seed, olhos, plano, fala, ouve, gesto })` antes do `applyState`. `plano` é a lista de para onde ele olha em cada instante. Os olhos chegam antes, depois a cabeça, depois o tronco. Também faz respiração, troca de peso, gesto na fala e aceno de quem ouve. Um `seed` diferente por personagem.
  - `camFala(cabeça, alvo, { lado })` para quem fala e `camDupla(cabeçaA, cabeçaB)` para os dois. As duas câmeras do mesmo lado da linha entre os personagens.
  - Corpo meio virado para o outro: `yaw = faceTo(eu, outro) * .3` a `.5`. Nunca os dois de frente para a lente, lado a lado.
- **Todo olhar tem motivo:** pessoa, objeto da cena ou lugar de onde veio o som. Quando algo acontece, os olhares chegam em tempos diferentes (0,1 a 0,3s entre um e outro).
- **Ninguém fica só parado falando.** Cada um faz uma coisa comum enquanto conversa (desembrulhar, mastigar, ajeitar a mochila, sentar). O gesto acompanha a frase e volta ao repouso.
- **Expressão no tamanho certo:** cara exagerada só no pico da piada, 1 ou 2 vezes por vídeo. No resto, normal. Se todo mundo grita e arregala o olho o tempo todo, nada é engraçado.
- **Humor:** conversa que uma criança teria de verdade, com frase curta e resposta seca. A graça vem da situação, da pausa (0,3 a 0,6s antes da resposta), da contradição e da retomada de uma fala de antes. Nada de explicar a piada, frase de efeito ou todos gritando.
- **Vozes:** tom de conversa. Só 1 ou 2 falas gritadas por vídeo.
- **Conferir no grid:** em cada quadro de conversa, para quem cada um está olhando? Se a resposta for "para a câmera", refaça.

## CURTIDAS E COMENTÁRIOS (21/12, vale acima de tudo que contrariar isto)

Medido nos 2.172 comentários e nas curtidas dos últimos 28 dias (Windsor).

**Comentários por 10 mil views (total do vídeo):** moletom 4,8; segredo 3,8; sala sem professora 2,1; careca 2,1; vacina 1,2 | novela 0,5; praia 0,4; dono da bola 0,4; sorvete 0,1; feira 0,1. Ter muitas views não traz comentário: o que traz é o roteiro. Os campeões têm uma destas 3 coisas:
1. **Bordão para imitar**: uma fala curta, estranha ou gritada, que a pessoa copia no comentário ("OLHA O PASTEL, 2 POR 5!", "CARECAAA!", "deixa eu passar a mão", "o Pedro dorme de chupeta!"). Todo roteiro traz 1 bordão de 2 a 5 palavras, dito 2 vezes, de preferência por um personagem secundário.
2. **"Qual deles é você?"**: 3 ou mais personagens reagindo cada um de um jeito à mesma situação (vacina: o que chora, o que foge, o corajoso). A pessoa comenta qual ela era. Usar em pelo menos 1 a cada 3 vídeos.
3. **Resposta que muda de casa para casa**: um limite, número ou regra que cada família tem diferente (praia: "a minha deixava até a barriga"). A frase central precisa ter essa medida.

**Pergunta:** "Sua mãe também fazia isso?" e "Quem aí já...?" quase não têm resposta, porque só cabe "sim". A pergunta precisa ser respondida com UMA palavra ou número e ter lados: "Até onde sua mãe deixava?", "Você era o 1, o 2 ou o 3?". Uma pergunta por vídeo, igual na caixa, na descrição e no comentário fixado. Todo prompt entrega também: descrição com a pergunta na 1ª linha e o texto do comentário fixado.

**Curtidas:** caíram de 14,2 para 12,5 por mil visualizações intencionais (vídeos de 24 a 30/11 x 14 a 19/12). As maiores taxas (já vou 16,3; pede dinheiro 15,9; dono da bola 15,4; futebol de rua 15,3; vacina 15,1) têm um injustiçado por quem a pessoa torce e um troco no final. As menores (nota boa 10,4; xarope 10,7) terminam com o adulto ganhando ou sem troco. Regra: o Lucas (ou quem sofreu) ganha alguma coisa no fim, mesmo pequena.
- Nunca pedir curtida na tela ou na fala.
- "O outro faz igual" (pai, mãe ou irmão repete o erro, papéis trocados no último plano) foi a virada de quase todos os vídeos de dezembro e está GASTA. No máximo 1 a cada 4 vídeos.

**Erros de continuidade que o público apontou:**
- **Pedro mudou de cor e de cabelo entre os vídeos.** Fixo daqui em diante: pele `#e8b48a` (mais clara que a do Lucas), cabelo castanho liso `#4a2a1a`, camiseta verde. Lucas: pele `#c98a5a`, cabelo preto, camiseta vermelha. Conferir os dois lado a lado no grid.
- **A capa de crochê do sofá parece teia de aranha.** Não usar mais; trocar por manta listrada ou almofadas.
- Em cena de escola, TODOS os alunos de uniforme, inclusive o Lucas.

## FÓRMULA POXEL (leia primeiro)

**01/12: VOLTAR AO JEITO DE ANTES.** A média caiu de 300 mil para menos de 100 mil depois de 26/11, quando entraram regras rígidas (molde de 3 rodadas, 20 a 25s, final cortado em 0,5s), horários de postagem aleatórios e postagem automática pelo Metricool. Volta: vídeos de 22 a 26s (ver item 8), humor natural, variedade de formatos, e o MaAn posta direto pelo app do YouTube. Use as regras abaixo como guia, não como molde.

Tirada de todos os vídeos do canal (views de 28 dias e primeiras 18h, nov/2026).

**O que os sucessos têm em comum** (novela 2,4M, "vou chamar seu pai" 1,1M, mãe pergunta da escola 1M, "na volta a gente compra" ~1M, madrugada 990k, sala sem professora 880k, casa do amigo 760k, vó chega 730k, viagem de carro ~580k, "você não é todo mundo" 580k, "já vou, mãe!" 530k+, careca 490k):
1. **Situação que TODO brasileiro viveu na infância**, vista pelo filho. A pessoa pensa "minha mãe era igualzinha" no primeiro segundo.
2. **Frase famosa da mãe (ou do pai/vó) no título**, entre aspas: "Toda mãe: '<frase>'". Ou "Todo/Toda <pessoa> quando...", "A sala quando...", "Aquele amigo que...".
3. **Escalada**: a situação vai piorando de forma crescente e natural (não precisa ser sempre 3 rodadas da mesma frase).
4. **Virada com hipocrisia ou vingança**: o adulto faz o que proibia, ou o filho usa a frase contra ele, ou outro da casa faz igual.
5. **Loop leve** ligando o fim ao começo quando couber, com a reação final visível antes do corte seco (ver SISTEMA DE LOOP).
6. **Frame 0 com a situação clara**: o filho pedindo, o objeto do pedido visível, primeira fala antes de 0,3s.
7. **Visual caprichado e real**: cenário brasileiro cheio e colorido (cozinha de piso xadrez, rua com lojas e calçada de pedra portuguesa, sala com novela na TV), câmera acompanhando a ação, metade dos planos abertos, imagem clara.
8. **22 a 26 segundos (alvo 24s).** YouTube Studio (03/12): os maiores virais têm 22 a 27s e 115 a 127% de retenção; "Arruma esse quarto" com 34s caiu para 86%. Antes disso, pela conta do Windsor: Dados reais de retenção (03/12): os 3 vídeos acima de 124% visualizado (novela 128%, Já vou 126%, Na volta 125%) têm 27 a 29s; os abaixo de 90% (fim de semana, pai quando quebra, DVD) têm 34 a 40s.
9. **Humor natural, sem forçar**, sem contadores na tela, e uma pergunta leve no final para puxar comentário.


**Ritmo (pedido do MaAn em 02/12): cortes rápidos, frenético na medida.** Algo novo a cada 1 a 1,5s (corte, punch-in, objeto entrando, expressão mudando). Plano de 0,6 a 1,5s, nunca abaixo de 0,5s (o olho precisa ler a ação) e nunca acima de 2,5s (só o final). Câmera sempre com movimento leve (push-in ou deriva lenta). Som em cada corte. Respiro de até 0,5s depois de cada piada.

**NÃO REPETIR TEMAS (03/12).** Antes de escrever, compare com TODOS os títulos do canal (Windsor) e com o historico.md. Não pode repetir: o tema, o objeto central (geladeira, telefone, videogame com mãe), nem o tipo de virada já usado. Viradas já gastas: mãe comendo escondida (tem comida em casa, festa), mãe/pai fazendo o que proibiu no mesmo lugar, "era sábado". Varie também quem é o foco: nem todo vídeo é sobre a mãe (irmãos, amigos, pai, vó, turma, vizinhos).

**VARIAR O FORMATO (o MaAn reclamou que os vídeos estavam todos iguais).** A fórmula são princípios, não um molde. Nunca use o mesmo formato duas vezes seguidas (confira o historico.md). Formatos que já viralizaram no canal:
- A. **Frase repetida em 3 rodadas** ("Na volta a gente compra", "Já vou, mãe!", "Vamos ver").
- B. **"Todo/Toda X:" com vários momentos clássicos** em sequência rápida, com vários personagens ("Todo futebol de rua", "Toda viagem de carro em família", "Todo trabalho em grupo").
- C. **Grupo e caos coletivo** ("A sala quando a professora sai"): várias crianças, uma regra quebrada, alguém chega.
- D. **Missão quase sem fala** ("Beber água de madrugada", biscoito): ação, suspense e sons, poucas falas.
- E. **"Aquele amigo que..."** com uma mania e todo mundo reagindo ("careca", "moletom", "pede um gole", "não sabe guardar segredo").
- F. **Adulto absorvido** ("Toda mãe vendo novela"): o mundo desaba e o adulto não liga.
Varie também o lugar (casa, rua, escola, casa da vó, carro, praia) e o elenco (Pedro, vó, pai, Seu Jorge, a turma), não só mãe e Lucas na cozinha.

**O que flopa (evitar sempre)**:
- Fantasia e sobrenatural ("se tudo virasse realidade" 14k, monstro 27k, Ice Gurt, backrooms) e cortes fantasiosos ou literais (hotel imaginário 40k).
- Títulos em primeira pessoa ou com emoji e drama ("QUEBREI O VASO... 😱", "Tirei 2 no boletim...", "Como eu me sentia...": todos abaixo de 5k). Compilados e vídeos longos (3k).
- Situações de nicho (balança da farmácia, extensão, loja sem clientes) e datas comemorativas (foto de natal 52k).
- Tema visita (24k duas vezes). Profissões só funcionam pela mãe ("Toda mãe no médico"), não sozinhas.
- Execução fraca: só rostos conversando, cenário vazio, imagem escura, câmera atrás de cabeça, final parado sem loop ("Vou contar pra mãe!" 59k, "Leva um casaquinho!" 70k).

## ANÁLISE DO YOUTUBE STUDIO (03/12, vale mais que qualquer suposição)

- 28 dias: 32,6 mi de views, 27,2 mil inscritos, 73% continuaram assistindo, 107% visualizado médio.
- **Gancho**: nos virais a fala entra no quadro 0 e 75 a 78% continuam. "Todo filho em dia de escola" demorou 2s para falar e caiu para 62,8%; "grupo da família" 61,8%. Primeira fala SEMPRE em até 0,2s e a premissa entendida no 1º segundo.
- **Público em idade escolar**: temas de escola, videogame e pedidos/permissões absurdas funcionam; temas de adulto (grupo da família, fake news, contas) não.
- **Escalada absurda com frase-chave**: uma frase repetida ("Uhum", "Vamos ver") com pedidos cada vez mais exagerados (só nas falas, sem corte fantasioso). Termine no auge da piada e emende no começo sem pausa.
- **Personagens fixos**: o público chama o protagonista de Lucas e pede continuações. Sempre os mesmos: Lucas, a mãe, o Pedro (irmão mais velho/amigo), a professora, o Seu Jorge.
- **Completar a piada**: deixe uma brecha que o público possa imitar nos comentários (ex.: "Mãe, posso trazer um buraco negro pra casa? Uhum"). A pergunta da caixa convida a isso.
- **Gancho visual nos 2 primeiros segundos (Studio, 04/12, sobre o vídeo do tio)**: a primeira fala já vem com uma ação exagerada (pulando, subindo em algo, braços abertos) e o primeiro corte entra até 0,7s, para uma reação exagerada de quem ouve. Nada de plano parado com alguém só falando.
- **Loop como conversa contínua**: a última fala tem que CHAMAR a primeira, como se uma pessoa passasse a palavra para a outra (ex.: o tio termina com "Né, Pedrinho? Conta pra eles!" e o vídeo recomeça com o Pedro dizendo "Meu tio trabalha na fábrica de videogame!"). Repetir a mesma frase não basta.
- **Título no padrão que o público reconhece**: ligue o tema ao universo da escola ou da família ("Todo amigo mentiroso na escola:", "Todo irmão...", "Toda mãe: '...'"). "Aquele amigo que..." sozinho para menos gente.
- **Studio 04/12 (1º dia)**: novela 1,92M (77% / 128%), Na volta 1,2M (74,9% / 124,5%), Vamos ver 675 mil (78,2% / 122,9%) x festa 290 mil (73,7% / 101,9%), arruma esse quarto 286 mil (74,3% / 86,7%), vacina (96,4%), dia de escola 29 mil (62,5% / 97,5%). Os recentes saíram com 31 a 35s mesmo com o prompt pedindo menos: **duração acima de 26s é erro de entrega. Confira com ffprobe e, se passar, encurte (corte respiros e pausas entre falas) antes de publicar.**
- **Começar no auge**: o quadro 0 já mostra o conflito acontecendo (não a preparação dele).
- **Fadiga de formato**: vários "Toda mãe / Todo pai" seguidos fazem o público prever a piada. Alterne: grupo/escola ("A sala quando..."), amigos, irmãos. **Sem continuações** (o MaAn não quer "... 2", 04/12): sempre tema novo. Nunca dois títulos seguidos com a mesma abertura.
- **Títulos diretos (04/12, pedido do MaAn)**: os mais vistos têm 3 a 6 palavras e a identificação vem na primeira palavra: "Toda mãe vendo novela", "Beber água de madrugada", "A sala quando a professora sai", "Toda mãe: 'vou chamar seu pai!'". Formato: QUEM + SITUAÇÃO ou QUEM + 'FRASE'. Nada de título comprido, explicativo ou com duas ideias.
- **Quadro 0 é a capa do vídeo** (o feed mostra ele parado antes de tocar): plano limpo, o rosto do protagonista legível e inteiro (sem tapar a cena, ver 17/12), expressão exagerada já no pico, o objeto do conflito grande e no centro, cores fortes com contraste, algo já em movimento (objeto caindo, braço no ar), push-in rápido de 110% para 100% nos primeiros 0,4s. Nada cobrindo rosto, título ou objeto.
- **Desafio no início (05/12, pedido do MaAn)**: nos primeiros 2,5s, logo abaixo do título, um texto curto de 3 a 7 palavras que dá ao público uma TAREFA que só se resolve no final e que pede um comentário (ex.: "Qual confissão foi a pior? 👇", "Repara no que a mãe esconde 👀", "Quem tem razão: o pai ou o Lucas?"). Nunca "espera o final" nem promessa vazia: o desafio tem que se cumprir no vídeo. Entra com pop junto com a primeira fala e sai sem fade aos 2,5s. Em vídeos com esse desafio, não use a caixa de pergunta da virada.
- **Efeitos sonoros REAIS (05/12)**: nada de som sintetizado com numpy (bipe, chiado). Ordem de preferência:
  1. **Conector Higgsfield (catálogo Epidemic Sound, sons profissionais gravados)**: `search_sound_effects` com a descrição em inglês, escolha pelo título e duração, `download_sound_effect` (qualidade normal) e baixe o link com curl. Licença: um download vale para UM vídeo; baixe de novo em cada vídeo novo, NÃO guarde esses arquivos em sfx/lib e não faça commit deles. Corte o trecho útil com ffmpeg.
  2. **ElevenLabs Sound Effects** (`motor/sfx_eleven.py`, precisa de ELEVENLABS_API_KEY e acesso a api.elevenlabs.io): para sons muito específicos que não existirem no catálogo. Esses podem ficar em `sfx/lib/` e ser reaproveitados.
  3. Arquivos que o MaAn mandar.
  Mixe no sfx.py do vídeo com fade de 10 ms e sincronia no quadro exato da ação. Ambiente de fundo também real (sala, rua, escola), em loop sem emenda. Se a rede bloquear o download, avise o MaAn com o domínio bloqueado.
- **Postagem**: 1 Short por dia (teste desde 18/12), entre 12h e 16h ou perto das 19h.

## ROTAÇÃO DE ESTRUTURA (04/12: "evite sempre o mesmo padrão, satura")

Os últimos roteiros repetiram o mesmo esqueleto: frase-chave 3 vezes, escalada, virada, corte no meio do gesto, pergunta na caixa, Pedro culpado, título "Toda X:". Isso satura. Regras:
- Cada vídeo usa UMA estrutura desta lista, e ela não pode ter aparecido nos 3 últimos vídeos do historico.md (registre a estrutura no historico):
  1. **Frase-chave em rodadas** (no máximo 1 a cada 4 vídeos).
  2. **Montagem de momentos clássicos**: 5 a 7 piadas curtas e independentes do mesmo tema, vários personagens, sem frase repetida.
  3. **Missão quase sem fala**: suspense, som e ação física, no máximo 3 falas.
  4. **Mal-entendido**: uma frase entendida errado vira uma bola de neve até o fim.
  5. **Reação em cadeia**: uma ação pequena e real desencadeia um efeito dominó pela casa ou pela escola.
  6. **Comparação lado a lado**: tela dividida, "Na casa do amigo x Na minha casa", "Na escola x Em casa", o mesmo momento nos dois lados.
  7. **Adulto absorvido**: o mundo desaba e o adulto não liga.
  8. **Mania de um personagem**: todo mundo reagindo a ela.
- Varie também, de um vídeo para o outro: o protagonista (Lucas, Pedro, mãe, pai, vó, professora, Seu Jorge, a turma), quem leva a culpa, o lugar, a hora do dia, o tipo de loop (fala, ação, som ou imagem) e o tipo de virada. A caixa de pergunta aparece em no máximo metade dos vídeos.
- Frase-chave repetida e "Toda/Todo" no título não são obrigatórios.

**08/12: "não quero vídeos que parecem cópias, que só mudam os personagens".** Trocar personagem ou lugar NÃO torna uma ideia nova. Comece pela MECÂNICA da piada e confira se ela é diferente das últimas 6: negociação, esconderijo/farsa, vergonha alheia/injustiça, mal-entendido, reação em cadeia, mania, adulto absorvido, frase em rodadas, brecha na regra, plano que dá errado, troca de papéis... Desafio no início, caixa de pergunta e o tipo de loop entram só quando a ideia pede, não como molde fixo. Antes de escrever o prompt completo, se houver dúvida, mande 3 ideias de 2 linhas com mecânicas diferentes para o MaAn escolher.

**09/12: "quero algo que todo mundo já viveu, não coisas fictícias".** Cada momento do vídeo tem que ser algo que a pessoa REALMENTE viveu na infância e reconhece na hora (mãe errando o nome dos filhos, fingir que tá dormindo no carro, shampoo no olho, "esqueci o que ia falar"). Nada de gag inventada ou improvável (contrato assinado, receita lida na apresentação, avalanche de guarda-roupa, cachorro de lençol). Teste: "isso já aconteceu comigo ou com alguém da minha casa?" Se a resposta for "não", corta. O exagero fica só na reação (expressão, tom), não no acontecimento.

**09/12: OS 3 PRIMEIROS SEGUNDOS (reforço pedido pelo MaAn).** Todo prompt traz uma linha do tempo de 0,0 a 3,0s quadro a quadro:
- 0,0s: a primeira fala e um SOM DE IMPACTO juntos, já no pico do problema (nada de preparação).
- até 0,4s: push-in rápido de 110% para 100% no quadro 0.
- até 0,7s: primeiro corte, para a reação exagerada de outra pessoa.
- até 1,5s: segundo corte, mostrando o tamanho do problema (o objeto, o lugar, todo mundo envolvido).
- até 3,0s: terceiro acontecimento, que piora a situação e faz a pessoa querer ver o que vem depois.
- Em 3s, três coisas diferentes acontecem e a premissa está 100% clara sem som. O texto na tela é só o título (mais o desafio, quando houver).

**09/12 (Studio, primeiras 2h): o que limita as views é o "continuaram assistindo" nos primeiros segundos.**
- Melhor: "Mãe na praia: 'Só até o joelho!'" 241,6 mil em 2h, 78,36% continuaram (7,3x a mediana em 50h). Quadro 0 com cenário vibrante e diferente (praia), o filho já pedindo com o objeto à vista (boias) e a frase famosa da mãe chegando em 1s.
- Piores: "Toda apresentação de trabalho" 31,7 mil, 57,06% (abertura neutra "Bom dia, o nosso trabalho é sobre...", primeira piada só aos 7s); "Vale nota?" 45,8 mil, 69,40% (queda entre 0,5 e 1,5s, a pergunta não gerou curiosidade); "Fofoca na sala" 39,1 mil e "Quando a luz acaba" 38,2 mil, 73%.
- Regras: (1) a primeira fala JÁ É o conflito ou a frase mais forte do vídeo, nunca uma introdução; a primeira risada vem até 2s. (2) Menos sala de aula: no máximo 1 vídeo de escola a cada 4; prefira família, irmãos, praia, rua, casa da vó. (3) Manter duração e ritmo atuais (o visualizado médio passa de 100%).

**12/12 (Studio, 1ª hora de "Mãe chamando pelo nome completo"): 11 mil views (típico 29 a 46 mil), 70,63% continuaram (típico 73 a 76%), 101,8% visualizado (típico 109 a 112%).** Os comentários entenderam a piada, mas o quadro 0 não vendeu. Diagnóstico: quem gritava (a mãe) estava pequena no fundo, o conflito era só um som (nada visível), três vídeos seguidos dentro de casa, e o final explicava tudo (blusa) e terminava com corrida, sem motivo para rever.
- (Substituído em 17/12, ver abaixo: o rosto gigante em primeiro plano piorou o gancho.)
- **O conflito precisa ser VISÍVEL no quadro 0**, não só ouvido: um objeto, uma bagunça, uma ação (como as boias da praia). Sem texto de impacto no meio da tela (o MaAn tirou da feira): o texto na tela é só o título e as legendas.
- **Alternar cenários**: depois de 2 vídeos dentro de casa, o próximo é fora (praia, rua, quintal, piscina, carro, feira, padaria).
- **Loop sem desfecho resolvido**: o último plano termina no meio de uma pergunta ou de uma ameaça que a primeira fala responde, e o corte é no máximo 0,3s depois da última sílaba. Nada de corrida ou ação de transição entre a última fala e o corte.

**13/12 (Studio, 28 dias): 52,3 mi de views, +34,8 mil inscritos, 73% continuaram, duração média caiu de 34s para 30s.**
- Topo: "Toda mãe vendo novela" 7,65M (75,9%) e "Mãe na praia: 'só até o joelho!'" 3,62M (75,6%). Fundo: "Todo médico" 59,7%, "Todo irmão: 'Vou contar pra mãe!'" 62,9%, "Toda mãe quando você fala tô entediado" 65,4% (todos abaixo de 200 mil), "A mãe sempre acha tudo" com 36s.
- Conclusão: o que separa sucesso de fracasso é o "continuaram assistindo" acima de 73%. Fórmula mais forte agora: **MÃE (ou pai/vó) + LUGAR VIBRANTE + FRASE FAMOSA** ("Mãe na praia: '...'", "Mãe na feira: '...'"), situação universal de família, frase mais marcante no quadro 0, 22 a 27s. Temas específicos (médico, tédio) e ganchos lentos ficam para trás.

**13/12 (Studio, guia completo):** título no topo desde o quadro 0 situando a premissa, sem entregar a piada final; corte toda pausa entre falas; enquadramento muda a cada 2 a 3s; meta de "continuaram assistindo" acima de 75%.

**13/12 (MaAn): o visual atual (cenários, roupas, título, enquadramentos, cores) fica como está.** Não mude o estilo dos vídeos. Quando pedir animação melhor, melhore só o movimento dos personagens (gestos, expressões, boca, andar, reações), dentro do estilo e dos modelos de sempre.

**17/12 (corrigido à noite com os números da semana, Windsor 7 dias).** Os que foram bem: "Perdido na feira" 1,07M (119% visualizado), "Mãe quando você tá descalço" 752 mil (108%), "Sorvete no freezer" 671 mil (117%), "Celular debaixo da coberta" 423 mil (117%). Os que foram mal: "Vai perder a fome!" e "Levantou, perdeu o lugar!". A regra de "abertura calma com pedido" que entrou à tarde ERROU e foi retirada. O que separa os dois grupos:
1. **Quadro 0 no AUGE de um flagrante ou de uma descoberta**: o Lucas levantando o pote de sorvete eufórico (todo mundo já sabe que é feijão), o rosto iluminado pelo celular com a mãe na porta, o pé descalço com a mãe apontando, o Lucas perdido na multidão. A pessoa sabe na hora o que vai acontecer e fica para ver. Pedido calmo com resposta previsível ("posso comer bolacha?" / "vai perder a fome") não prende.
2. **Rosto do protagonista legível e com emoção no pico** (euforia, susto, culpa) + o OBJETO do conflito bem visível no mesmo quadro (pote, celular, chinelo). Pode ser plano médio com o rosto grande, desde que a cabeça esteja inteira e nada tape.
3. **Proibido**: personagem cortado pela borda ou de nuca em primeiro plano tapando quem fala (erro do "Levantou"), plano aberto parado com todo mundo duro (erro do "Vai perder a fome").
4. **A câmera mostra quem está falando durante a fala inteira**; corte só entre falas; nunca o ouvinte "falando" a fala do outro.
5. **Closes com a cabeça inteira**, abaixo do título; nada de close extremo de rosto enchendo a tela.
6. **O tema precisa ter algo em jogo**: um flagrante, uma descoberta, uma mentira que vai ser pega. Disputa pequena sem surpresa (lugar no sofá) e "não pode / tá bom" não seguram.

**18/12 (Studio): o problema recente é ALCANCE e cansaço do público fiel, não retenção.** "Vai perder a fome!" segurou 75,24% (acima do típico) e "Todo dono da bola" 77,10% nas 2 primeiras horas, mas o alcance ficou abaixo. Espectadores frequentes assistiram só 13s ("fome") e 4s ("controle"), contra 24s dos novos: quem já segue o canal reconhece o mesmo estilo e passa. (Correção de 21/12: inscritos são só 2,9% das views, então isso pesa pouco no alcance; 97% de quem vê não é inscrito.)
- **Postagem: 1 Short por dia** (teste), no mesmo horário, em vez de 2.
- **Cada vídeo precisa parecer diferente do anterior já no quadro 0**: outro lugar (rua, praia, feira, escola, carro, casa da vó), outra hora do dia, outro protagonista e outro tipo de plano de abertura. Evitar dois vídeos seguidos na cozinha/sala com mãe e Lucas.
- Formatos variados entre si (mania de amigo, grupo, flagrante, descoberta, frase em rodadas), nunca o mesmo dois dias seguidos.

**19/12 (Studio, 4h de "A sala quando bate o sinal"): gancho ótimo (78,40% continuaram, acima do típico), mas 102,4% visualizado (típico 106 a 109%).** Houve um buraco de quase 4s no meio (do pedido do banheiro, aos 7 a 9s, até "vou apagar", aos 13s). Regras:
- **Meio enxuto**: nunca mais de 1,5s sem fala ou piada; uma piada a cada 3s até a virada. Ação sem fala (copiar, olhar o relógio) só em plano de até 1s.
- **A virada chega até 16s** e o vídeo acaba logo depois (22 a 24s).
- **Loop**: a última fala termina e o corte vem em até 0,2s; o último quadro tem o mesmo enquadramento e a mesma pose do quadro 0, para o recomeço parecer continuação.

**20/12 (Studio, 3h de "Bola dentro de casa"): retenção boa (72,9% continuaram, 111% visualizado), alcance baixo (15 mil em 2h, típico 43 a 57 mil).** O título só descrevia a situação, sem tensão, e a primeira fala ("Segura, Pedro!") não identifica nada sozinha. Regras:
- **Título com a FRASE do conflito** quando ela existir, de preferência a proibição ou bronca famosa do adulto: "Mãe: 'Não joga bola dentro de casa!'" em vez de "Bola dentro de casa". Título só de situação apenas quando a situação já é um meme sozinha ("Sorvete no freezer", "Perdido na feira").
- **A primeira fala carrega a identificação**: se o quadro 0 é a ação (chute), a frase famosa entra logo em seguida (até 1s), de preferência gritada de fora ("NÃO JOGA BOLA DENTRO DE CASA!" da mãe no quintal) junto com o chute.

**20/12 à noite (8h de "Bola dentro de casa"): 114% visualizado (acima do típico) e 73,4% continuaram, mas só 39 mil views (típico 85 a 278 mil) e 268 likes (típico 580 a 1.800).** O loop e a história seguram; faltou alcance (título sem tensão, ver acima) e RECOMPENSA no fim: "um culpa o outro" é esperado e não dá vontade de curtir nem mandar para alguém.
- **A virada precisa surpreender**: algo que a pessoa não previu e que dá vontade de marcar alguém ("é igualzinho meu irmão"). Ex.: quem levou a culpa no fim não é quem a gente esperava; o adulto revela que fazia o mesmo; a mentira é desmontada por um detalhe bobo.
- Antes de fechar o roteiro, teste: "a virada é previsível pelo título?" Se sim, troque.

**21/12 (Studio, 3 primeiras horas dos 5 últimos): "Sinal" 78,5%, "Dono da bola" 77,6%, "Vai perder a fome" 78,0% continuaram x "Mãe no mercado: 'já volto!'" 72,9% e "Bola dentro de casa" 73,4%.** Visualizado bom em todos (105 a 121%). Canal em alta: 52,6 mi em 28 dias (+278%).
- Os três de 78% abriam com a FRASE de autoridade reconhecível já no 0,0s ("O sinal é pra mim, não pra vocês!", a bronca da mãe). Os de 73% abriam com ação ou fala que não identifica nada sozinha. **A primeira fala no 0,0s é a frase que todo mundo já ouviu**, mesmo quando o quadro 0 é uma ação.
- **Não repetir objeto ou tema na mesma semana** (dois de bola em 2 dias derrubou o segundo). Confira os 7 últimos títulos antes de escolher.
- **Alternar o foco**: no máximo 2 vídeos de mãe seguidos; o próximo é com outro protagonista (pai, vó, irmãos, amigos, professora, Seu Jorge).

**22/12 (mesmo dia: "Tia, o Lucas pode brincar?" 359 mil em cerca de 9h x "Engolir semente de melancia" 35 mil em cerca de 4h30, com mais gente pulando).** Comparação das aberturas (causas prováveis, não provadas):
- **Melancia:** o primeiro plano ficou 2,2s sem corte, com os dois quase parados e a mesma cara. O problema (engolir a semente) já tinha acontecido fora da tela. **Tia:** 4 crianças com reações diferentes, corte em 1,7s para a mãe brava com uma frase que todo mundo já ouviu, e uma consequência clara ("tá de castigo!").
- **O quadro 0 mostra o ACONTECIMENTO, não a conversa sobre ele.** Ex.: o Lucas engole e arregala os olhos no quadro 0, e a frase do outro entra por cima.
- **Primeiro corte até 1,0s, conferido no arquivo final.** Se a primeira fala for mais longa, dividir em 2 planos (quem fala, depois quem ouve), ou encurtar a fala para até 5 palavras.
- **Título com a frase do conflito** ("Vai nascer na sua barriga!"), não a descrição da situação.
- **Um Short por dia de verdade.** O segundo saiu 5h depois de um que estava subindo. Se o primeiro estiver acima do típico, guardar o segundo para o dia seguinte.
- **O que funcionou e fica:** a pergunta "Que mentira te contaram quando criança?" rendeu 4,2 comentários por 10 mil views, contra 0,3 do "Tia". Pergunta que pede uma lembrança específica funciona.

**24/12: "Pai no carro: 'Quem soltou?!'" fez 460 mil em cerca de 22h (melancia: 55 mil em 1 dia e meio).** Repetir os princípios, não o tema: o acontecimento no quadro 0 junto com a frase conhecida no título, primeiro corte até 1,0s, vários personagens com reações diferentes, virada que não dá para prever e última fala que puxa a primeira. Os comentários seguem baixos (0,3 por 10 mil views).

**24/12 à noite: "Mãe na lição: 'Sete vezes oito?!'" foi mal em alcance: 43 mil em 8h30.** Quem viu gostou: 9,9 curtidas por mil views (Tia 7,1; carro 6,2) e 2,1 comentários por 10 mil (os dois ficam entre 0,2 e 0,3). A piada e a pergunta funcionaram, o vídeo não foi distribuído. Causas prováveis, não provadas:
- **Turma x dupla no quadro 0 (vídeos de 18 a 24/12):** com turma ou família inteira (Tia 801 mil, carro 636 mil, dono da bola 621 mil, sinal 288 mil) x com 1 ou 2 em destaque (mercado 144 mil, melancia 58 mil, bola em casa 57 mil, lição 43 mil). Amostra pequena, e antes disso duplas já viralizaram (sorvete, celular). Teste: os próximos 3 vídeos abrem com 4 ou mais personagens, cada um com uma reação.
- **Mãe e Lucas dentro de casa:** pausar por pelo menos 5 vídeos. Preferir rua, recreio, carro, praia, quadra.
- **Postagem:** saiu 24h depois do "Pai no carro", que ainda subia, e na véspera de Natal. Evitar dia de festa.
- **Pergunta com resposta exata** ("Qual conta você nunca decorou?") e um erro que o público quer corrigir: manter.

**26/12: "Presente de Natal: 'É roupa!'" fez 461 mil em cerca de 22h, o mesmo ritmo do "Pai no carro".** Abriu com 6 personagens. Desde 18/12, os 5 vídeos que abrem com turma ou família inteira passaram de 290 mil e os 4 com 1 ou 2 em destaque ficaram abaixo de 155 mil. Continuar abrindo com 4 ou mais personagens reagindo cada um de um jeito, variando lugar e mecânica.

**27/12: "Tocar a campainha: 'Corre!'" fez 123 mil em cerca de 21h (Natal 461 mil e carro 460 mil em cerca de 22h).** Tinha 4 personagens no quadro 0, primeiro corte rápido e virada surpresa. **Abrir com grupo ajuda, mas não basta.** Hipótese, com amostra pequena:
- Os que subiram (Tia, carro, Natal) abrem com uma FRASE que quase toda família brasileira já ouviu e com um constrangimento ou uma acusação. "Corre!" sozinho não diz nada, e nem todo mundo tocou campainha.
- Era a mesma rua, com a mesma turma, 4 dias depois do "Tia, o Lucas pode brincar?".
- **Teste antes de escrever:** lendo só a frase do título, sem a situação, a pessoa já sabe quem fala e onde? Se não, trocar o tema.
- Os 5 comentários mostram que "Você tocava ou só corria?" foi fraca. Preferir pergunta de lembrança específica.

**27/12 à tarde: "Tio: 'É pavê ou pacumê?!'" fez 13 mil em 4h15, a pior largada recente (melancia: 35 mil em 4h30).** Tinha frase famosa, família inteira e abertura corrigida. **As teorias "abrir com grupo" (24 e 26/12) e "frase famosa basta" (27/12) falharam no teste e deixam de ser regra.** Quem viu curtiu bastante (260 curtidas), então o conteúdo não foi o problema principal.
- **O canal caiu por volume, não por taxa de acerto.** De 10 a 17/12, com cerca de 2 por dia, 7 de 15 vídeos passaram de 500 mil. De 18 a 26/12, com cerca de 1 por dia, 4 de 10. A taxa é parecida (47% x 40%), mas saíram menos vídeos. As views por dia foram de 2,1 mi (30/11 a 13/12) para 0,8 mi (20 a 25/12). O teste de 1 Short por dia não melhorou o resultado de cada vídeo. Voltar a 2 por dia (12:00 e 19:00, lugares e temas diferentes) é a recomendação; quem decide é o MaAn.
- **O que os maiores desde 13/12 têm em comum:** sorvete 1,78 mi, feira 1,52 mi, descalço 1,23 mi e celular 1,0 mi abrem com o Lucas grande, no máximo um adulto, UM objeto, fundo limpo e título curto de situação. O público percebe a encrenca antes do Lucas. (Tia, 1,08 mi, é a exceção com turma.)
- **Próximo teste:** Lucas em encrenca, 1 ou 2 personagens, 1 objeto, leitura em meio segundo. No quadro 0, nada de mesa cheia, plateia ou objeto que não faça parte da piada. É hipótese: bola em casa, melancia e lição também tinham dupla e foram mal.
- Não prometer desempenho antes de postar. Pedir sempre o "continuaram assistindo" do Studio para separar gancho fraco de pouca distribuição.

**28/12: "Cadê o troco do pão?" fez 39 mil em cerca de 16h.** **Correção com o Studio (15h): 81,8% continuaram assistindo, o maior número registrado neste manual (típico 75,7 a 76,9%), e 111,3% visualizado.** A abertura simples (Lucas grande, um adulto, um objeto, pergunta conhecida no 0,0s, primeiro corte em 0,7s) FUNCIONOU para segurar e vira o padrão de abertura. O que ficou baixo foi o alcance (40 mil; típico 56 a 221 mil) e os comentários (5). Gancho forte sozinho não garante distribuição. Conta refeita com os 67 Shorts desde 18/11 (sem compilados), a maior amostra até aqui:
- **Títulos "Toda mãe..." são os que mais acertam:** 10 de 13 passaram de 500 mil (77%) e 7 de 13 passaram de 1 milhão. Os outros títulos: 22 de 54 passaram de 500 mil (41%). Comparando só o mesmo período (18/11 a 05/12), dá 77% x 43%, então não é só efeito da época. **O último "Toda mãe..." foi em 05/12.** Voltar a usar em cerca de 1 a cada 2 ou 3 vídeos, sempre com frase ou situação nova.
- **Visualizado médio:** de 13 a 25/12, dos 7 vídeos com 115% ou mais, 6 passaram de 650 mil (feira, celular, sorvete, dono da bola, Tia, carro; a exceção foi bola em casa). O loop pesa: a última fala tem que ser uma pergunta que a primeira fala responde.
- O número de personagens no quadro 0 não explica as views, mas a abertura simples foi a que mais segurou. Preferir ela, salvo quando a cena pedir turma.
- Nos comentários deste vídeo há pedido por temas de escola. Fazer 1 nos próximos 4 vídeos.
- Conferir o título na hora de postar: este saiu "no pão" em vez de "do pão".

**28/12 à tarde: "Toda mãe: 'Porque não!'" largou fraco: 11 mil em 1h40 (típico 43 a 57 mil em 2h).** Quem viu gostou: 252 curtidas e 11 comentários (cerca de 10 por 10 mil views, a maior taxa registrada aqui). "O que sua mãe nunca deixava?" é o modelo de pergunta a seguir. Ainda é cedo, conferir com 24h e 48h.
- **A queda é do canal inteiro no feed de Shorts, não de um vídeo:** o feed foi de 1,6 a 3,3 mi de views por dia (30/11 a 11/12) para 0,4 a 1,0 mi (20 a 25/12). O feed de inscritos caiu mais: de 17 mil para 3 mil por dia, com mais inscritos no canal. Isso é compatível com cansaço do formato, mas não prova.
- **Os últimos 7 roteiros (lição, Natal, campainha, pavê, troco, porque não, e em parte o carro) têm o MESMO esqueleto:** frase gritada no 0,0s, bate-boca, alguém desmente, o Lucas dá a última palavra, caixa de pergunta, loop de fala. Mudar frase e lugar não é variar. **Próximos 3 vídeos com estrutura diferente:** montagem de momentos clássicos, adulto absorvido, mania de um personagem. Foram esses os formatos de novela 8,1 mi, irmão imitando 2,0 mi e viagem de carro 1,9 mi.
- Não mudar regra por causa de um vídeo com poucas horas. Avaliar em blocos de 3 a 5 vídeos.

**28/12 à noite: "Todo recreio:" fez 7,3 mil em 4h15, a pior largada até aqui, com a maior taxa de curtidas (31 por mil views) e cerca de 10 comentários por 10 mil.** Foi o primeiro com a seção NATURALIDADE: olhares e movimento aprovados, MANTER.
- **Os 4 vídeos de 27 e 28/12 (pavê, troco, porque não, recreio) foram mal, com roteiros, aberturas e estruturas diferentes.** O ponto em comum é o ritmo de 2 por dia, que voltou em 27/12. A recomendação de voltar a 2 por dia fica SUSPENSA: 1 por dia, às 12:00, até o canal reagir. Não está provado que a causa seja essa.
- **Abertura do recreio era fraca (erro do roteiro):** a turma saindo da sala não mostra problema nenhum, e a primeira piada ("Dá um pedaço?") só chega perto dos 7s. Conversa natural NÃO dispensa o gancho: o conflito aparece no 1º segundo e a primeira piada chega até 3s.
- Conferir no Studio: coluna Restrições (direitos autorais dos efeitos sonoros), "feito para crianças" e "continuaram assistindo".

**29/12 (comparação quadro a quadro: praia, sorvete e irmão imitando x pavê e troco do pão).** Duração (21 a 25s) e número de cortes (11 a 25) são parecidos nos dois grupos, então o problema não é a edição. A diferença visível está no roteiro. É hipótese, com amostra pequena (carro e Natal eram de conversa e foram bem):
- **Uma brincadeira só, que se VÊ no corpo ou no objeto e piora a cada etapa** (o Lucas cada vez mais fundo no mar, cada pote é uma decepção, cada gesto copiado). Os fracos são gente parada lado a lado, trocando desculpas, com a história mudando de assunto.
- **Teste do mudo:** sem som e sem legenda, dá para entender a piada e ver que está piorando? Se não, trocar a ideia.
- **Poucas falas:** até 45 palavras no vídeo, até 6 por fala.
- **A virada é uma ação** (entrar ajoelhado no mar, fazer o irmão se oferecer para a louça), não uma revelação falada.
- Não criar regra nova por causa de um vídeo só. Avaliar os próximos 3 a 5 com este modelo.

**29/12 à tarde: "Toda mãe passando protetor" fez 27 mil em cerca de 2h20 (porque não: 11 mil em 1h40; recreio: 7 mil em 4h15; típico: 43 a 57 mil em 2h).** Melhor que os 4 anteriores, ainda abaixo do típico. O MaAn aprovou. É o 1º teste do modelo "uma brincadeira visual que piora": seguir com ele.
- **ASSUNTO DE INTERESSE DE TODOS (pedido do MaAn, regra fixa):** criança, adulto e avó, de qualquer região, precisam ter vivido a situação. Teste: "minha mãe, meu irmão e meu avô entendem e já passaram por isso?" Se um deles ficar de fora, trocar o tema.

**29/12 às 17:30: protetor subiu para 101 mil em 4h50 (1.915 curtidas); "Pernilongo de madrugada" fez 8 mil em 1h30, com mais gente pulando (MaAn, Studio).** Causas prováveis do pernilongo, não provadas (erros do roteiro, não da execução):
- **Quadro 0 não mostra a situação:** close torto do rosto, sem cama nem noite reconhecíveis (o prompt pedia luar muito claro e parece dia).
- **Bicho grande andando na boca e zumbido no primeiro segundo:** imagem e som que incomodam dão vontade de passar. Não abrir vídeo com nojo ou som irritante.
- **"Ele voltou!" depende de algo que a pessoa não viu.** A primeira fala tem que fazer sentido sozinha.
- **Saiu 3h20 depois do protetor, que estava subindo.** Um por dia, e esperar o anterior parar de subir.

**30/12 às 12:30: "Toda mãe passando protetor" passou de 1,17 milhão em cerca de 24h.** Pernilongo 32 mil em 20h30. Sacolas 5 mil em 30 min (cedo demais para avaliar). O modelo "uma brincadeira visual que piora" acertou 1 de 2 até aqui.
- **Gancho medido em 11 vídeos (volume, início do som e movimento nos 2 primeiros segundos):** não separa bem os que seguraram dos outros. Só os fracos bola em casa e apresentação começaram com som atrasado (220 ms) e baixo. Som e corte certos são o mínimo, não o gancho.
- **O que se vê no quadro 0 dos que seguraram:** a encrenca já no auge e legível na cara e no corpo (bochechas cheias de bala com a mãe em cima, professora furiosa com a turma em pé, mãe puxando o Lucas pela regata).
- **Erro do "sacolas":** o quadro 0 mostra o Lucas com 4 sacolas e a mãe calma. Isso é o começo da história, não a encrenca. Abrir com o estado mais exagerado que o loop permitir.
- **Antes de gravar as vozes:** renderizar 2 ou 3 opções de quadro 0 e o MaAn escolhe.

**30/12: CADA PALAVRA PRENDE (pedido do MaAn, regra fixa para todo roteiro).**
- **Primeira fala:** até 4 palavras, entendida sozinha, e deixa uma pergunta na cabeça de quem ouve ("o que ele fez?", "vai dar errado?"). Nunca instrução calma ou explicação.
- **Quadro 0:** a encrenca no auge, na cara e no corpo do protagonista. Teste: a imagem parada, sem título e sem legenda, faz perguntar "o que aconteceu aqui?". Se não, refazer.
- **Toda fala faz uma destas 3 coisas:** piora o problema, abre uma pergunta ou dá o troco. Se der para tirar a fala e a história continuar igual, tirar.
- **A palavra mais forte vem no fim da frase**, e o corte vem logo depois dela.
- **Sempre uma pergunta aberta:** só responder uma depois de abrir a próxima, até a última fala, que reabre a primeira.
- **Entrega do roteiro:** tabela com fala, o que ela faz (piora, abre ou troco) e a pergunta que fica aberta. Linha sem função sai.

**01/01: GANCHO (regra aprovada pelo MaAn depois de "Pai abrindo o pote", 65% continuaram; típico 73 a 78%).**
- No 0,0s alguém já está encrencado, e a primeira fala é a bronca, a acusação ou a pergunta que todo mundo já ouviu.
- Esforço, tentativa ou preparação não abre vídeo.
- A cena mais exagerada do roteiro vai para o primeiro segundo.
- Antes de produzir o resto, o MaAn aprova os 3 primeiros segundos em movimento e com som.

## SISTEMA DE LOOP (03/12: retenção abaixo da média; obrigatório em todo vídeo)

**Retenção por vídeo (Windsor, 03/12):** novela 128% (28,6s), Já vou 126% (27,5s), Na volta 125% (26,9s), Vamos ver 116% (24s), vó chega 115% (32s), vou chamar seu pai 114% (28,6s), todo mundo 112% (28s), madrugada 108% (28,5s). Abaixo de 90%: mãe no fim de semana 84% (35s), pai quando algo quebra 84% (34s), DVD 77% (39s). Conclusão: vídeo curto (22 a 26s), uma situação só, piada a cada 3 a 4s, loop.

Objetivo: a pessoa não perceber onde o vídeo recomeça (meta: acima de 120% visualizado).
1. **Roteiro em círculo**: escreva o final primeiro. O último plano tem o MESMO enquadramento do frame 0 (mesma câmera, mesmo cenário, mesmo objeto), de preferência com os papéis trocados (quem mandava agora é mandado).
2. **Ponte de fala**: a última fala repete ou puxa a primeira (ex.: termina com o filho dizendo a frase da mãe; recomeça com a mãe dizendo a mesma frase).
3. **Primeira fala em 0,0 a 0,2s**, sem respiro antes. Nos 3 primeiros segundos acontecem pelo menos 3 coisas (fala, ação, reação).
4. **Final (13/12, Studio)**: corte SECO no pico da última reação ou fala, no máximo 0,3s depois da última sílaba, com o personagem ainda em movimento. Sem respiro, sem fade, sem tela preta, sem outro.
5. **Pergunta para comentário**: aparece por 1,5s no meio da virada, não no último segundo (a caixa no fim avisa que acabou e a pessoa arrasta). A mesma pergunta vai na descrição e no comentário fixado (ver CURTIDAS E COMENTÁRIOS para o tipo de pergunta).
6. **Som contínuo**: música e som ambiente sem fade no fim nem no começo; a música tem duração em compassos inteiros para emendar; o ambiente dos últimos 0,3s é o mesmo dos primeiros 0,3s.
7. **Teste obrigatório**: `bash /home/claude/-v-deos/motor/loop_test.sh final.mp4` e olhar `loop_seam.jpg`. Se der para ver onde recomeça (pulo de cenário, de luz, de volume ou silêncio), corrija.

## Fluxo de cada execução agendada (1 short por dia)

0. **Ver o que já está agendado**: rode getScheduledPosts no Metricool (blogId `8384272`, dia de hoje). Se 12:00 e/ou 19:00 já tiverem post, faça só os vídeos dos horários livres. Se os dois estiverem ocupados, avise o MaAn e pare.

1. **Ler o desempenho** (só às segundas-feiras, ou se não houver `analise.md` desta semana): puxe pelo Windsor.ai (conector `youtube`, campos `video_title` e `views`, últimos 28 dias) e escreva em `analise.md` o que subiu e o que caiu. Use isso para escolher os temas.
2. **Escrever 2 roteiros novos** seguindo as REGRAS DE ROTEIRO abaixo. Confira `historico.md` para não repetir tema.
3. **Vozes automáticas (preferencial).** Se `ELEVENLABS_API_KEY` existir e `curl -s -o /dev/null -w "%{http_code}" https://api.elevenlabs.io/v1/models -H "xi-api-key: $ELEVENLABS_API_KEY"` devolver 200, escreva `falas.json` ({"chave": ["personagem", "[emoção] texto"]}, personagens: mae, lucas, pedro, pai, vo, tia, jorge) e rode `python3 /home/claude/-v-deos/motor/vozes_eleven.py falas.json` dentro da pasta do vídeo. Ele grava `vox/<chave>.wav` e `vox/dur.json`. Ouça mentalmente pela duração: se uma fala sair muito curta ou longa demais para o texto, gere só ela de novo uma vez. Pule o passo 4.
   **Se não houver chave ou acesso**, mande os textos das vozes para o MaAn (SendUserMessage e PushNotification), um bloco por personagem, no formato do ElevenLabs com `[pausa longa]` entre as falas. Vozes: Mãe = Jessica, Lucas = VALF, Pedro/irmão = "Lucas - Laid-back", Pai/médico = Thiago, Vó/professora/diretora = Lucinda, Tia/visita = Roberta, Seu Jorge/zelador/vô = Sergio. Peça um mp3 por personagem e avise que as vozes automáticas não estão funcionando (chave ou domínio faltando).
4. **Esperar os mp3** (só no modo manual). Quando chegarem, separe as falas com ffmpeg silencedetect (n=-38dB, d=0.4; ignore trechos menores que 0,3s ou mais baixos que -30 dB), corte com silenceremove + afade (d=0.02) + loudnorm, salve em `vox/<chave>.wav` e grave `vox/dur.json`.
5. **Montar o vídeo** copiando `exemplos/visita/` para uma pasta nova em /home/claude/<nome> (ajuste os caminhos `/home/claude/vai` e a porta do http.server nos scripts). O cronograma T sai das durações reais das falas.
6. **Revisar** com `bash pv.sh <tempos>` (um tempo por plano) e olhar o `grid.jpg`. Corrigir até passar no CONTROLE DE QUALIDADE.
7. **Renderizar** (`node render.js shots`), juntar, mixar (`sfx.py`), legendar (`caps.sh`), gerar `sheet.jpg` (um quadro a cada 0,7s) e conferir de novo.
8. **Publicar**: copie o mp4 final para `videos/AAAA-MM-DD_<slug>.mp4`, faça commit e push na `main`. NÃO agende no Metricool: o MaAn posta direto pelo app do YouTube (desde 01/12), sempre nos mesmos horários (12:00 e 19:00).
9. **Mandar o vídeo final** para o MaAn com SendUserFile, com título, horário e o link do planner do Metricool, e registrar em `historico.md` (data, título, tema, horário).

Se algo falhar (render, push, Metricool), corrija e tente de novo uma vez. Se falhar de novo, avise o MaAn com o erro exato e pare.

## Regras de roteiro (vêm dos dados do canal)

- Temas que mais funcionam: **mãe em casa** vista pelo filho (novela 2,3M, "vou chamar seu pai" 1,1M, "você não é todo mundo" 577k), vó, escola, e situações de infância brasileira (madrugada 994k, vizinho da bola 624k). Também vale família, irmãos, rua, amigos de infância. Evite profissões e fantasia sem ligação com a vida real.
- Título curto: "Toda mãe: '<frase dela>'", "Todo/Toda <pessoa> quando...", "Aquele amigo que...".
- **Frame 0** com rosto e ação: um personagem fala uma frase de conflito antes de 0,5s.
- **Exagero visual crescente** que funciona sem som. Frase repetida só quando a estrutura escolhida for a de rodadas (ver ROTAÇÃO DE ESTRUTURA).
- **Virada** de um destes tipos: o filho passa a perna no adulto; o adulto vira criança na frente da autoridade dele; outra pessoa da casa faz igual. Termina em piada, nunca em momento fofo.
- **Loop**: a última fala ou ação emenda no frame 0 (de preferência a mesma frase na boca de outra pessoa).
- 22 a 26 segundos (alvo 24s). Pergunta leve em caixa escura por 1,5s durante a virada (ver SISTEMA DE LOOP), não no último segundo.
- Personagens: só os do motor (mãe, Lucas de camiseta vermelha, Pedro, tia, vó, pai, Seu Jorge), nas mesmas proporções dos exemplos. Iluminação simples do motor, sem bloom ou luzes coloridas.



## Gancho e loop (dados do YouTube Studio, 29/11)

Primeiras 18h: "Na volta a gente compra" 969 mil (75% continuaram, 121% visualizado), "Já vou, mãe!" 274 mil (73%, 121%), "Vou contar pra mãe!" 74 mil (69%, 101%), "Leva um casaquinho!" 70 mil (72%, 102%), "Aqui não é hotel!" 40 mil (72%, 93%).
- **Quem passa de 120% visualizado viraliza.** Isso só acontece quando a última fala emenda direto na primeira e o vídeo recomeça sem a pessoa perceber.
- **Final**: ver SISTEMA DE LOOP (corte seco até 0,3s depois da última fala, no pico da reação). Nada de plano morto nem despedida.
- **Frame 0 mostra a situação, não só um rosto**: em 1 segundo dá pra entender onde estão e o que está em jogo (o filho pedindo algo para a mãe e o objeto visível). Primeira fala começa antes de 0,3s.
- A primeira fala de preferência é do filho pedindo algo (o público se identifica com o filho).
- Meta: "continuaram assistindo" acima de 74%.

## Estilo visual (obrigatório, aprendido com os vídeos de 26 a 28/11, que fizeram só 40 a 70 mil)

Os vídeos que só alternam rostos conversando em cenário vazio vão mal. O que viraliza ("Você não é todo mundo", 578 mil) tem:
- **Nada de cortes fantasiosos ou literais** (hotel imaginário, binóculo, telescópio, esqueleto, foguete). O MaAn confirmou que isso quebra os vídeos. O humor vem da situação real da casa e das reações: cara de "sério?" do filho para a câmera, a mãe ficando vermelha, o objeto do pedido, o filho implorando cada vez mais.
- **Cenários cheios e coloridos**: piso xadrez ou de madeira com tapete, azulejos coloridos, móveis, objetos, quadros, plantas. Nada de parede lisa sozinha.
- **Planos abertos**: no máximo metade dos planos em close. Mostre o corpo, o cenário e a ação.
- **Imagem clara**: sem vinheta escura nas bordas, exposição 1.3.
- Ação física em todo plano (mexer em algo, andar, gesticular), não só boca mexendo.
- Ver `motor/common.js` (personagens e helpers) e `exemplos/hotel/` (cozinha xadrez, estrutura de cena) como base. Não copie os cortes de hotel.

## Controle de qualidade (obrigatório antes de publicar)

**Erros vistos no "Todo filho em dia de escola" (01/12), que valem para todos:**
- A piada física do roteiro TEM que aparecer na tela (ex.: a coberta puxada com o filho agarrado). Se o roteiro diz uma ação, ela vira um plano aberto de 1 a 2s com movimento claro. Nunca pule o gag.
- Toda virada de tempo ou lugar precisa de um texto grande no meio da tela por 1s ("Sábado, 6:00"), senão ninguém entende a virada.
- Frame 0 em plano aberto com os dois personagens inteiros e de frente, cabeça e rosto dentro do quadro.
- Close parado no máximo 2s; close de quem NÃO está falando só como reação curta (até 1s).
- Ninguém de costas para a câmera em plano nenhum, nem em plano de ambientação.
- Pergunta final com fonte grande (mínimo 48px) e caixa larga, legível no celular.
- **Posição da caixa de pergunta (28/12, pedido do MaAn): mais em cima.** Centro da caixa em cerca de 0.66 da altura e borda de baixo no máximo em 0.72 (y 1380 de 1920), porque a interface do YouTube cobre a parte de baixo. Nunca em cima de rosto.

- Os dois olhos e a boca de quem fala aparecem, com a CÂMERA em 3/4. O personagem olha para o outro, não para a lente (ver NATURALIDADE).
- Nenhuma cabeça, braço, porta ou parede entre a câmera e o rosto de quem fala. Câmera nunca dentro de objetos.
- Cabelo nunca cobre os olhos ou a boca. Nada de cabeça cortada.
- Sinal do giro de cabeça: `hy` positivo vira para a esquerda do personagem.
- Legendas Inter Black 68px, no máximo 4 palavras, em 0.77 da altura, nunca em cima de rosto. Título no topo.
- Sem silêncio maior que 0,5s (`ffmpeg -af silencedetect=n=-35dB:d=0.5`).
- Portas abrindo não podem passar na frente da câmera; personagens não somem no meio de um plano.

## Ferramentas no ambiente

node + playwright (chromium), python3 + numpy, ffmpeg, fonte /usr/share/fonts/opentype/inter/Inter-Black.otf. Se o playwright faltar: `npm i -g playwright && npx playwright install chromium`.
