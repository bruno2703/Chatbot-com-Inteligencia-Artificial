# Resultados de Avaliação BERTScore

Este relatório avalia a precisão semântica das respostas da versão final do projeto (`RAG + BERT-PT`) em relação a um gabarito técnico extraído dos manuais.

| ID | Pergunta | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Notei algumas abelhas com as asas deformadas andando na frente da colmeia. O que pode ser isso? | 0.6361 | 0.6919 | 0.6629 |
| 2 | Qual é a melhor época para fazer a colheita do mel aqui na região? | 0.6639 | 0.7280 | 0.6945 |
| 3 | Estou vendo umas formigas atacando o apiário. Posso passar qualquer veneno em volta das caixas? | 0.6474 | 0.7096 | 0.6771 |
| 4 | Minhas abelhas estão ficando sem comida por causa da seca. Como faço alimentação artificial? | 0.6202 | 0.6617 | 0.6403 |
| 5 | O enxame está muito bravo e defensivo, atacando longe da caixa. É normal? | 0.6210 | 0.6711 | 0.6451 |
| 6 | O que é puxada de cera? | 0.6725 | 0.7108 | 0.6911 |

**Média Geral F1-Score: 0.6685**

---

## Detalhamento das Respostas vs Referência

### Questão 1
**Pergunta:** Notei algumas abelhas com as asas deformadas andando na frente da colmeia. O que pode ser isso?

**📖 Referência (Ground Truth):**
A presença de abelhas com asas deformadas é um sintoma característico da Varroose, causada pelo ácaro Varroa destructor. O ácaro ataca tanto larvas quanto abelhas adultas, podendo causar deformidades físicas, como asas roídas ou subdesenvolvidas, além de diminuir a vitalidade da colônia. Outras causas podem incluir infecções virais associadas ao ácaro ou doenças como a Nosemose em estados avançados.

**🤖 Resposta do Sistema:**
Prezado produtor,

A observação de abelhas com asas deformadas andando na frente da colmeia pode ser um indicativo de várias condições, mas é importante lembrar que as abelhas com asas deformadas geralmente não são capazes de voar. No entanto, não encontrei informações específicas nos manuais sobre a causa exata desse problema.

No entanto, podemos considerar algumas possibilidades baseadas nas informações disponíveis. Por exemplo, sabemos que as abelhas operárias são responsáveis por muitas tarefas, incluindo a coleta de pólen e néctar, e que elas usam suas pernas traseiras para transportar esses recursos de volta à colmeia (TRECHO 6 e TRECHO 9). Além disso, as abelhas têm uma estrutura complexa, com antenas que desempenham um papel crucial na percepção de odores e na comunicação (TRECHO 10).

No entanto, para abordar a questão específica das abelhas com asas deformadas, é importante considerar a possibilidade de doenças ou parasitas que afetam as abelhas. Embora não haja menção direta a esse problema nos trechos fornecidos, é fundamental manter a colmeia saudável e monitorar regularmente a presença de doenças ou parasitas.

Recomendo que você verifique a colmeia para identificar qualquer sinal de doença ou infestação por parasitas, como a cria pútrida americana, que pode afetar a saúde das abelhas (TRECHO 3). Além disso, é importante garantir que a colmeia tenha espaço suficiente para o enxame, pois a falta de espaço pode levar a problemas de saúde e bem-estar das abelhas (TRECHO 4).

Se a situação persistir ou se você tiver mais perguntas, é sempre recomendável consultar um especialista em apicultura para uma avaliação mais detalhada e orientação personalizada.

Atenciosamente,
Seu Assistente Técnico em Apicultura.

---
### Questão 2
**Pergunta:** Qual é a melhor época para fazer a colheita do mel aqui na região?

**📖 Referência (Ground Truth):**
A colheita do mel deve ser realizada preferencialmente no final da primavera e início do verão (época de safra), quando os favos estão com pelo menos 80% das células operculadas, garantindo a maturidade e baixa umidade do mel. No Semiárido, a época ideal coincide com o final das principais floradas da região, devendo-se sempre observar a abundância de reservas para a sobrevivência do enxame no período de seca.

**🤖 Resposta do Sistema:**
Prezado produtor,

A melhor época para fazer a colheita do mel na região depende de vários fatores, incluindo a florada local e a disponibilidade de néctar para as abelhas. No entanto, de acordo com o manual "SEBRAE-Apicultura-Integrada-e-Sustentavel.md" (TRECHO 2), a colheita do mel é preferencialmente realizada no final da primavera e início do verão.

Além disso, é importante considerar a florada local e a disponibilidade de néctar para as abelhas. De acordo com o TRECHO 5, a floração do kiwi, por exemplo, ocorre de novembro a dezembro, e a colheita de janeiro a fevereiro. Já a bracatinga, mencionada no TRECHO 7, tem uma florada que pode ser utilizada para iniciar a troca de favos velhos e formar novos núcleos.

Portanto, a melhor época para fazer a colheita do mel na região pode variar dependendo da florada local e da disponibilidade de néctar para as abelhas. É importante observar a atividade das abelhas e a disponibilidade de mel nas colmeias para determinar a melhor época para a colheita.

Lembre-se de que a colheita do mel deve ser realizada de forma cuidadosa para evitar danificar os favos e prejudicar a saúde das abelhas. O uso de extratores de mel é recomendado para evitar danos aos favos.

Espero que essas informações sejam úteis. Se tiver mais alguma dúvida, não hesite em perguntar.

Atenciosamente,
[Seu nome]
Assistente Técnico Especialista em Apicultura no Semiárido Brasileiro (Caatinga)

---
### Questão 3
**Pergunta:** Estou vendo umas formigas atacando o apiário. Posso passar qualquer veneno em volta das caixas?

**📖 Referência (Ground Truth):**
Não é permitido o uso de repelentes químicos de síntese ou venenos no apiário, pois contaminam os produtos das abelhas e o meio ambiente. O controle de formigas deve ser biotecnológico: limpeza da vegetação ao redor (sem herbicidas), uso de assentos (cavaletes) com as pernas protegidas por graxa, óleo ou recipientes com água, e a manutenção de colônias fortes que consigam se defender naturalmente.

**🤖 Resposta do Sistema:**
Não é recomendado usar venenos ou pesticidas em volta das caixas do apiário para controlar as formigas. Isso pode contaminar o mel e prejudicar a saúde das abelhas. Além disso, é importante lembrar que as abelhas são fundamentais para a polinização e a produção de mel, e o uso de pesticidas pode afetar negativamente a saúde delas.

Em vez disso, é recomendado adotar métodos de controle de formigas mais sustentáveis e seguros para as abelhas. Algumas opções incluem:

* Construir cavaletes contendo protetores com graxa;
* Enrolar um pedaço de lã ou algodão nos pés do cavalete ou manilha;
* Colocar óleo queimado na base do suporte da colméia.

Esses métodos podem ajudar a reduzir as possibilidades de ataque das formigas, mas é importante lembrar que elas podem criar caminhos alternativos e superar os obstáculos criados para proteger as colméias. Portanto, é fundamental manter o apiário limpo e remover madeira podre ou outros abrigos que favoreçam a presença das formigas no entorno do apiário.

Além disso, é importante lembrar que o uso de inimigos naturais para o controle de pragas é uma solução sustentável e pode ser uma opção viável para controlar as formigas e outras pragas no apiário. É sempre recomendado consultar um especialista em apicultura para obter orientação personalizada e específica para o seu apiário.

---
### Questão 4
**Pergunta:** Minhas abelhas estão ficando sem comida por causa da seca. Como faço alimentação artificial?

**📖 Referência (Ground Truth):**
A alimentação artificial é excepcional para garantir a sobrevivência. Deve-se usar mel de modo de produção biológico (preferencialmente da mesma unidade) ou xaropes de açúcar/melaços certificados. A mistura recomendada é de xarope mel/água na proporção 2:1, fornecida em alimentadores internos ou externos no final do dia para evitar pilhagem. Deve ser interrompida 15 dias antes do início da nova safra.

**🤖 Resposta do Sistema:**
Desculpe, não encontrei essa informação nos manuais. No entanto, posso fornecer algumas informações gerais sobre a importância da alimentação para as abelhas e como a seca pode afetar a disponibilidade de alimentos para elas.

De acordo com o trecho 1, as operárias são responsáveis por coletar alimentos para a colmeia. No entanto, não há informações específicas sobre como fornecer alimentação artificial para as abelhas em caso de seca.

No entanto, posso sugerir que a seca pode afetar a disponibilidade de néctar e pólen, que são fundamentais para a sobrevivência das abelhas. Além disso, a seca também pode afetar a qualidade e a quantidade de alimentos disponíveis para as abelhas.

É importante notar que a alimentação artificial pode ser necessária em casos de seca ou escassez de alimentos, mas é fundamental seguir as orientações de um especialista em apicultura para evitar danos às abelhas.

Se você está procurando por informações sobre como fornecer alimentação artificial para as abelhas, recomendo consultar um especialista em apicultura ou buscar informações em fontes confiáveis, como manuais técnicos ou artigos científicos.

Além disso, é importante lembrar que a preservação da biodiversidade e a manutenção de habitats naturais são fundamentais para a saúde das abelhas e da apicultura em geral. A preservação de florestas tropicais, como mencionado no trecho 4, é essencial para a polinização de culturas como a castanha do Brasil.

Se você tiver mais alguma pergunta ou precisar de mais informações, por favor, não hesite em perguntar. Estou aqui para ajudar!

---
### Questão 5
**Pergunta:** O enxame está muito bravo e defensivo, atacando longe da caixa. É normal?

**📖 Referência (Ground Truth):**
O comportamento defensivo pode ser acentuado por fatores externos (escassez de alimento, ataques de predadores, ventos fortes) ou genéticos (africanização). Se o ataque ocorre longe da caixa, pode indicar estresse alto ou falta de manejo adequado. Recomenda-se revisões periódicas, uso correto do fumigador, instalação em locais adequados e, se necessário, a substituição da rainha por uma de linhagem mais mansa.

**🤖 Resposta do Sistema:**
Prezado produtor,

Sim, é normal que os enxames de abelhas sejam defensivos, especialmente quando se sentem ameaçados ou perturbados. No entanto, se o enxame está atacando longe da caixa, pode ser um sinal de que a colônia está necessitando de mais espaço ou está sob estresse.

De acordo com o Trecho 9, quando o apicultor abre a colmeia e encontra abelhas ocupando o topo dos quadros e os espaços entre estes, e observa ainda que estão construindo favos entre a tampa e os quadros da melgueira, é sinal que o enxame está necessitando de mais espaço. Além disso, o Trecho 6 menciona que as mamangavas do chão brasileiras são extremamente defensivas e atacam ferozmente todos que se aproximam de seus ninhos.

Para resolver essa situação, é recomendável verificar se a colônia está necessitando de mais espaço e tomar as medidas necessárias para suprir essa necessidade. Isso pode incluir acrescentar uma melgueira sobre a colmeia ou retirar os quadros da lateral do ninho e substituí-los por outros com favos puxados ou cera alveolada, como mencionado no Trecho 9.

Além disso, é importante lembrar que as abelhas sem ferrão, como mencionado no Trecho 2, podem ser defensivas e morderem se se sentirem ameaçadas. No entanto, é importante não confundir as abelhas sem ferrão com as mamangavas do chão, que são mais agressivas.

Em resumo, é normal que os enxames de abelhas sejam defensivos, mas se o enxame está atacando longe da caixa, é importante verificar se a colônia está necessitando de mais espaço e tomar as medidas necessárias para suprir essa necessidade.

Recomendo que você verifique a colônia e tome as medidas necessárias para garantir a saúde e o bem-estar das abelhas.

Atenciosamente,
[Seu nome]
Assistente Técnico Especialista em Apicultura no Semiárido Brasileiro (Caatinga)

---
### Questão 6
**Pergunta:** O que é puxada de cera?

**📖 Referência (Ground Truth):**
A puxada de cera é o processo de construção dos favos pelas operárias a partir da secreção das glândulas cerígenas. Para estimular a puxada, o apicultor fornece lâminas de cera alveolada nos quadros. O processo ocorre quando há abundância de alimento (néctar/mel) e espaço, sendo essencial para a renovação anual de pelo menos 20% dos favos do ninho, o que melhora a sanidade e produtividade.

**🤖 Resposta do Sistema:**
Desculpe, não encontrei essa informação nos manuais. No entanto, posso fornecer informações relacionadas à produção de cera pelas abelhas e ao manejo de colmeias.

As abelhas produzem cera a partir de glândulas localizadas em suas pernas traseiras e a utilizam para construir favos dentro das colmeias. Os favos são estruturas hexagonais onde as abelhas armazenam mel e pólen, e também criam suas larvas.

No contexto do manejo de colmeias, é comum que os apicultores forneçam às abelhas estruturas de cera alveolada ou favos puxados para que elas possam se estabelecer e produzir mel e cera de forma eficiente. Isso pode ser feito adicionando uma melgueira com favos puxados ou cera alveolada à colmeia, como mencionado no Trecho 5.

Se você tiver mais alguma pergunta ou precisar de informações adicionais sobre o manejo de colmeias ou a produção de cera pelas abelhas, estou à disposição para ajudar.

---
