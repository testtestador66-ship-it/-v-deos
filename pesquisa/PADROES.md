# O que prende a atenção: padrões testados (30/12/2026)

## Antes de ler
- **O nicho (Parte 1) não foi medido.** Falta a chave da API do YouTube. Não há nenhum número de outros canais aqui. O coletor está pronto em `nicho.py`.
- **Amostra:** 59 vídeos do Poxel com mp4 em `videos/`. As contas usam 54. Os 5 mais novos (até 2 dias) ficaram de fora.
- **Teste:** 15 vídeos separados por sorteio. Os padrões saíram dos outros 39 e foram conferidos nesses 15.
- **O que conta como acerto:** prever se o vídeo ficou acima ou abaixo da mediana dos 15. **Acerto balanceado** dá peso igual aos que foram bem e aos que foram mal: 50% é chute. Sem esse ajuste, dizer sempre "vai mal" já acertaria 8 dos 15.
- **Limite importante:** quem classificou os quadros (eu) já conhecia as views e as notas do CLAUDE.md. O teste não foi cego, então pode estar otimista.
- Testei cerca de 35 características. Com tantas, algumas parecem funcionar por sorte.
- Padrão é associação. Não prova que a causa das views é essa.

## Os padrões que sobraram: 4 de cerca de 35

### 1. A encrenca aparece no quadro 0. Confiança: média
- **O que fazer:** a imagem parada já mostra o problema na cara, no corpo e no objeto.
- **Prova:** com encrenca, mediana de 788 mil views (26 vídeos). Sem, 153 mil (28 vídeos).
  - Acima de 1 milhão: 10 dos 26 com encrenca, 3 dos 28 sem.
  - Abaixo de 100 mil: 2 dos 26 com encrenca, 7 dos 28 sem.
  - Vale antes e depois da queda do canal: 845 x 196 mil até 13/12, 665 x 92 mil depois.
- **Teste nos 15:** acertou 11, ou 71% no acerto balanceado.
- **Exemplo:** "Sorvete no freezer" (1,79 mi), "Celular debaixo da coberta" (1,01 mi).
- **Falhas:** "Bola dentro de casa" (64 mil) e "Cadê o troco?" (56 mil) tinham encrenca e foram mal. "Vamos ver" (1,6 mi) não tinha e foi bem. Dos 5 novos, "Protetor" (1,18 mi) confirma, "Pernilongo" (32 mil) e "Porque não" (48 mil) não.

### 2. Dá para entender o problema em menos de 1,5s. Confiança: baixa
- **O que fazer:** quem, onde e qual é o problema, tudo antes de 1,5s.
- **Prova:** até 0,5s, mediana de 420 mil (22 vídeos). De 0,5 a 1,5s, 305 mil (19). De 1,5s em diante, 180 mil (13).
- **Teste nos 15:** a direção se manteve, mas fraca: 276 mil para quem entende antes de 1,5s, 172 mil para o resto. A chance de ser sorte é de cerca de 8%.
- **Exemplo:** "Quem foi?" (0s) x "Dia de escola" (2,5s, 61 mil).

### 3. A situação piora 5 vezes ou mais. Confiança: baixa
- **O que fazer:** a mesma situação cresce em etapas que se veem, sem trocar de assunto.
- **Prova:** com 5 ou mais, mediana de 739 mil (10 vídeos). Com menos, 241 mil (44).
- **Teste nos 15:** 10 acertos, 64% balanceado, chance de ser sorte perto de 9%.
- **Exemplo:** "Irmão imitando você" (2,0 mi), "Pai no carro" (950 mil).
- **Falha:** 11 dos 13 vídeos acima de 1 milhão pioram só 3 ou 4 vezes. Pode ajudar, mas não é obrigatório.

### 4. Quem passou dos 3s continua até a metade. Confiança: baixa
- **O que fazer:** não deixar buraco entre 3s e o meio. Meta no Studio: no meio do vídeo, pelo menos 72% do público que havia aos 3s.
- **Prova:** acima disso, mediana de 601 mil (29 vídeos). Abaixo, 196 mil (25).
- **Teste nos 15:** 54% balanceado, quase chute. Fica na lista como medida para acompanhar, não como regra.
- **Exemplo:** "Na volta a gente compra" segura 77%.

## Onde o público sai (54 vídeos, medido)
A maior perda é no 2º segundo (cerca de 11%) e no 3º (cerca de 8%). Dos 12s em diante, cai para perto de 2% por segundo. Depois da virada as pessoas **não** saem mais do que antes dela.

## O que caiu no teste
Não previu as views nos 15 vídeos. Não quer dizer que faça mal, só que não separa sucesso de fracasso:
- **Título "Toda mãe...":** mediana de 1,33 mi, mas são só 7 vídeos e o teste deu 51%. Falta amostra.
- **Porcentagem visualizada e loop:** os vídeos abaixo de 100 mil têm 105%, e os acima de 1 milhão, 113%. No teste, chute.
- **Piada que se entende sem som:** 435 x 121 mil no total, mas 48% no teste. Continua como hipótese.
- Duração, número de cortes, tempo do primeiro corte, volume, silêncios, movimento, tamanho da primeira fala, segundo da primeira piada, segundo da virada, número de pessoas, ar livre, escola, hora de postagem e intervalo entre vídeos.

## Hipóteses, ainda sem teste
- **Comentário:** as pessoas respondem com a regra da própria casa ("a minha mãe deixava até a barriga"). Vi isso em 20 comentários do canal com 8 curtidas ou mais. É pouco.
- **Alcance:** lição, melancia, troco e bola em casa seguraram bem (109 a 116%) e tiveram poucas views. O que decide a distribuição pode não estar no vídeo.

## Mudança sugerida no CLAUDE.md (não apliquei)
1. Subir para regra número 1: "encrenca visível no quadro 0, conferida na imagem sem título".
2. Trocar "primeiro corte até 1,0s", "primeira fala de até 4 palavras" e "número de personagens" de regra para preferência. Os números não sustentam como regra.
3. Tratar porcentagem visualizada como sinal, não como garantia de views.
