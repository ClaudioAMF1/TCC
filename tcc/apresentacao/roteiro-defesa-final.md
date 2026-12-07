# Roteiro da defesa final (Capstone I)

Mesmo texto das notas do apresentador do arquivo `apresentacao-defesa-final.pptx`, slide a slide, na ordem das seções do texto do TCC. Tempo estimado: cerca de 13 minutos (limite da defesa: 15 minutos de apresentação e 15 de perguntas). Os slides de referências e de encerramento não têm fala. As linhas marcadas com LEMBRETE e a cola das perguntas não são para ler em voz alta.

## Slide 1: Capa

Bom dia. Meu nome é Claudio, e meu orientador é o professor Eduardo. Meu trabalho é sobre os aplicativos do governo brasileiro. Quero descobrir que código de outras empresas existe dentro deles e se o governo avisa o cidadão sobre isso.

## Slide 2: Agenda

A apresentação segue as cinco seções do texto: introdução, revisão bibliográfica, metodologia, resultados e discussão, e conclusão.

## Slide 3: Motivação

Hoje muita coisa do governo se resolve pelo celular. O Meu INSS e o Meu SUS Digital, por exemplo, passam de 50 milhões de instalações cada um. Esses aplicativos trazem componentes prontos de outras empresas, os SDKs, para mapas, notificações e estatísticas de uso. Alguns desses SDKs coletam dados de quem usa. Um cuidado desde já: achar o SDK no código não prova que ele enviou dados.

## Slide 4: 1.1 Problema de pesquisa

A pergunta da pesquisa é esta: os SDKs de rastreamento que estão nos aplicativos do governo aparecem no que o aplicativo declara ao cidadão? Ou seja, na política de privacidade e na seção “Segurança dos dados” da Google Play. Para responder, eu conto pares aplicativo–SDK. Um aplicativo com três SDKs gera três pares, e cada par é classificado separadamente.

## Slide 5: 1.2 Justificativa

Por que isso importa? Por três motivos. O primeiro é jurídico: a LGPD protege dados sensíveis, como os de saúde, e o cidadão nem sempre tem outra opção além do aplicativo oficial. O segundo é a soberania de dados: o rastreamento se concentra em poucas empresas estrangeiras, e depender delas reduz a margem do Estado para decidir sobre os dados dos seus serviços. O terceiro é de método: ferramentas diferentes acham quantidades diferentes de rastreadores, então é preciso medir essa diferença.

## Slide 6: 1.3 Objetivos

O objetivo geral é medir em quantos pares aplicativo–SDK não há declaração compatível, ou seja, nenhuma declaração que cubra o que o SDK coleta. São cinco objetivos específicos. Primeiro, revisar os 376 aplicativos oficiais e ver quanto a classificação automática errou. Segundo, baixar a versão atual de cada aplicativo e listar os SDKs com três detectores. Terceiro, ler as declarações e classificar cada par; é daí que sai o número que testa a hipótese. Quarto, registrar o tráfego de uma parte dos aplicativos num emulador. Quinto, medir se os três detectores concordam.

## Slide 7: 1.4 Hipótese

Minha hipótese vem da literatura. Andow e colegas viram que até 42% dos aplicativos não declaravam direito para onde iam os dados sensíveis. Samarasinghe e colegas, só com aplicativos de governo, viram 27% enviando informações sensíveis a terceiros ou sem criptografia. Então a hipótese é esta: em pelo menos 10% dos pares aplicativo–SDK, o que o SDK coleta não vai estar declarado, nem na política de privacidade, nem na seção “Segurança dos dados”. Os 10% ficam abaixo daqueles estudos de propósito. Eles contam o aplicativo inteiro, e eu conto cada SDK separado: um aplicativo com um SDK não declarado entre cinco conta inteiro para eles, mas para mim é um em cinco. E esse número foi fixado antes de eu olhar qualquer dado.

LEMBRETE (não precisa falar). Como analiso todos os aplicativos oficiais, e não uma amostra, a decisão usa a proporção encontrada. O intervalo de confiança de 95% só mostra a precisão; ele é calculado agrupando por aplicativo, porque os pares do mesmo aplicativo usam a mesma política. Se der menos de 10%, só dá para dizer que ficou abaixo do meu patamar, não que o governo é mais transparente que nos outros estudos. O 10% é um critério do estudo, não um limite da LGPD.

## Slide 8: 2.1 Fundamentação teórica

A fundamentação tem três partes. A primeira é o rastreamento por terceiros: SDKs que coletam dados de uso e permitem acompanhar o usuário entre serviços. A segunda é a detecção: a análise estática examina o código sem rodar o aplicativo, e a dinâmica roda o aplicativo e observa o que ele envia. A terceira é a LGPD: ela exige que o órgão informe ao cidadão o que faz com os dados e com quem compartilha. Essa informação aparece em dois lugares: na política de privacidade e na seção “Segurança dos dados” da Google Play, que o próprio desenvolvedor preenche. São essas declarações que eu comparo com o que encontro no código.

## Slide 9: 2.2 Trabalhos correlatos (1/2)

Nos trabalhos correlatos, destaco seis estudos: três neste slide e três no próximo. Binns e colegas acharam rastreamento na maioria de 959 mil aplicativos, concentrado em poucas empresas. Kollnig e colegas compararam aplicativos de antes e de depois do GDPR, a lei europeia de proteção de dados, e viram pouca mudança. E Andow e colegas compararam o que os aplicativos enviam com o que as políticas dizem. É dessa linha que vem o meu método.

## Slide 10: 2.2 Trabalhos correlatos (2/2)

Os outros três estudaram aplicativos de governo. Samarasinghe e colegas examinaram 1.166 aplicativos de 71 países, mas não mostram o Brasil separado. Carlsson e colegas compararam o tráfego de 32 aplicativos públicos da Finlândia com as políticas e acharam divergências; é o estudo mais parecido com o meu. E Serrano e colegas acharam rastreadores em 402 de 595 aplicativos da COVID-19.

## Slide 11: 2.2 O que os estudos mostram (1/2)

Algumas figuras desses estudos ajudam a ver isso. À esquerda, de Kollnig e colegas: as mesmas empresas dominam o rastreamento antes e depois do GDPR. À direita, de Zhan e colegas: cinco ferramentas de detecção chegam a taxas que vão de 3% a 60%. Por isso eu uso três detectores e meço se eles concordam.

## Slide 12: 2.2 O que os estudos mostram (2/2)

Esta outra figura é do PoliCheck, de Andow e colegas. Ele verifica, para cada fluxo de dados do aplicativo, se a política o declara direito ou não. A minha classificação segue essa ideia, só que para cada par aplicativo–SDK.

## Slide 13: 2.2.4 Lacuna e contribuição

Juntando esses estudos, vejo três lacunas, e o trabalho responde a cada uma. Primeira: no Brasil, os estudos olham um aplicativo por vez, como o Monitora Covid-19 ou o Conecte SUS; ninguém mediu o conjunto. Eu vou analisar os 376 aplicativos oficiais, federais, estaduais e municipais. Segunda: comparar o que o aplicativo declara com o que ele contém já foi feito com aplicativos comerciais e na Finlândia, mas não no governo brasileiro. Eu faço essa comparação para cada par. Terceira: ferramentas diferentes dão resultados diferentes. Eu vou medir quanto o resultado muda conforme o detector.

## Slide 14: 3 Etapas do método

O estudo é quantitativo e observacional, em seis etapas, cada uma ligada a um objetivo: seleção dos aplicativos, download, detecção dos SDKs, classificação das declarações, tráfego e análise estatística. Dois termos técnicos: o hash é a impressão digital do arquivo baixado, e o mitmproxy registra as conexões do aplicativo no emulador.

## Slide 15: 3.1 Por que só Android

Por que só Android? São três motivos. Primeiro, o alcance: o Android está em 73,76% dos celulares no Brasil. Segundo, o acesso ao código: no iPhone, os aplicativos são criptografados, e não há ferramenta pública para baixá-los em escala. Terceiro, a hipótese usa a seção “Segurança dos dados”, que só existe na Google Play. Isso não quer dizer que o iPhone seja mais seguro: a figura de Kollnig e colegas mostra rastreamento nas duas plataformas.

## Slide 16: 3.4 Detecção dos SDKs e κ de Fleiss

Para achar os SDKs, uso três detectores. O A procura o código do SDK dentro do pacote. O B procura endereços de internet escritos no pacote. Os dois usam a mesma lista de rastreadores, a do Exodus. O C faz o mesmo que o B, mas com outra lista, a da Disconnect. Para medir se eles concordam, uso o kappa de Fleiss, que desconta o acordo por acaso: se quase todo aplicativo tem rastreador, concordar é fácil. Meu limiar é 0,6, que na escala de Landis e Koch já é substancial.

LEMBRETE (não precisa falar). Fórmula por aplicativo: P i = soma de n ij vezes (n ij − 1), dividida por n vezes (n − 1), com n = 3 detectores e n ij = quantos deram a resposta j. P e = soma de p j ao quadrado, com p j = proporção de todas as respostas na categoria j. Junto do κ, reporto o IC95% e as concordâncias positiva e negativa, porque o κ fica instável quando quase todos os aplicativos estão na mesma categoria. Na revisão, a reclassificação às cegas da triagem usa o κ de Cohen, a versão para dois avaliadores, com a mesma escala.

## Slide 17: 3.5 Classificação das declarações

Esta é a parte central. Para cada par, leio a política de privacidade e a seção “Segurança dos dados” e coloco o par numa de cinco situações. Um: a política cita o SDK pelo nome. Dois: não cita o nome, mas declara o tipo de dado e a finalidade. Três: os documentos existem, mas nada cobre o que o SDK coleta. Quatro: o texto é genérico demais para decidir. Cinco: a política não foi encontrada. A conta é simples: os pares da situação três divididos pelos das situações um, dois e três. Se der 10% ou mais, a hipótese se confirma. As situações quatro e cinco ficam fora da conta, para não inflar nem esconder o problema.

## Slide 18: 3.8 Protocolo da revisão sistemática

Para a literatura, estou fazendo uma revisão sistemática, que é uma busca planejada e registrada passo a passo. Antes de buscar, escrevi um protocolo com as perguntas, as bases, as palavras de busca e os critérios, seguindo o guia de Kitchenham, e o resultado vai num fluxograma padrão, o PRISMA. Fiz 15 buscas em quatro bases, de 2018 a 2026. Para testar as buscas, separei estudos que elas tinham de encontrar, e elas acharam todos os que estão no Scopus. Como faço a seleção sozinho, no Capstone II vou repetir a triagem de 32 registros sorteados, sem olhar a minha primeira decisão, para ver se chego ao mesmo resultado.

LEMBRETE (não precisa falar). Se perguntarem: o guia de Kitchenham divide a revisão em planejamento (questões e protocolo), condução (busca, seleção, avaliação de qualidade e extração dos dados) e relatório; o PRISMA 2020 padroniza o fluxograma, da identificação dos registros e da remoção de duplicatas até a triagem, a leitura completa e os estudos incluídos. Dos quatro estudos de controle no escopo, as buscas acharam os três indexados pelo Scopus; o quarto não está nessa base.

## Slide 19: 3.11 Cronograma do Capstone II

A execução fica para o Capstone II. Em fevereiro, termino a revisão, reviso a lista de aplicativos e testo o download e o emulador. Em março, baixo os pacotes e rodo os detectores. Entre março e abril, classifico as declarações. Em abril, registro o tráfego de uma parte dos aplicativos no emulador. Em maio, faço a análise, decido sobre a hipótese e aviso os órgãos se houver algum achado grave. Em junho, escrevo, publico os dados e apresento.

## Slide 20: 4.1.1 Aplicativos selecionados

Agora, os resultados preliminares, que vêm da preparação do estudo. Para montar a lista, pesquisei 21 termos ligados a serviço público na Google Play e depois o catálogo de cada órgão. Achei 590 aplicativos, e em 396 o publicador foi classificado automaticamente como órgão público. Conferindo o nome jurídico de cada publicador, ficaram 376 oficiais: 85 federais, 199 estaduais e 92 municipais. Os outros 20 eram de empresas privadas ou de pessoas físicas. A lista ainda será revista.

## Slide 21: 4.1.2 Fonte dos pacotes

Na hora de buscar os pacotes, apareceu um problema. O AndroZoo, um acervo acadêmico de aplicativos, tinha só 92 dos 396 aplicativos do governo, 23,2%, contra 84,2% dos comerciais. Por isso, a fonte principal será a versão atual da Google Play, que é a que o cidadão instala. Vou baixá-la com o apkeep, uma ferramenta aberta. Para cada aplicativo, registro o hash, a versão, a data e, se o download falhar, o motivo. O AndroZoo fica para quem quiser repetir o estudo com os mesmos arquivos.

LEMBRETE (não precisa falar). Na mesma faixa de instalações, a razão de chances de um aplicativo do governo estar no acervo é 0,13 (IC95% de 0,07 a 0,24). Quando o aplicativo vem dividido em vários pacotes, guardo o APK base, que tem o código. O apkeep é da Electronic Frontier Foundation (EFF). Não redistribuo os pacotes.

## Slide 22: 4.1.3 Piloto dos detectores

No piloto, testei os três detectores em 20 pacotes. O A achou rastreador em 75% deles, o B em 95% e o C em 80%. O B achou mais porque procura endereços escritos no pacote: um link para o Google Maps bastou para ele apontar o Google Ads, que o A não encontrou no código. A concordância entre os três foi 0,52, abaixo do meu limiar de 0,6. Tirando as detecções do B que pareciam falsos positivos, ela sobe para 0,69. Por isso, o A, que procura o próprio código do SDK, é o candidato a detector principal. Com só 20 pacotes, isso testa o instrumento, e não a hipótese.

LEMBRETE (não precisa falar). C usa só as categorias publicidade, análise de uso e impressão digital da Disconnect. Exodus Privacy: base aberta de rastreadores, com assinaturas de código e de rede. Disconnect: lista de domínios que coletam dados, separados por categoria. A revisão das 223 detecções usou a evidência dos próprios detectores e não é uma referência independente.

## Slide 23: 4.1.5 Andamento da revisão sistemática

Na revisão, já fiz as buscas e a primeira triagem. As buscas trouxeram 396 resultados; sem os repetidos, 312. Lendo título e resumo, selecionei 148. Depois, para focar no que a hipótese testa, fiquei só com dois temas: a comparação entre o declarado e o detectado, e os aplicativos de governo. Ficaram 100: 70 com indicação de inclusão e 30 com dúvida, entre eles os estudos do Monitora Covid-19 e do Conecte SUS. No Capstone II, os 30 com dúvida passam por uma segunda triagem, e a leitura completa começa pelos 70.

## Slide 24: 4.2 e 4.3 Resultados esperados e limitações

Ao final do Capstone II, espero entregar a proporção de pares sem declaração, com a decisão sobre a hipótese; os destinos dos dados nos aplicativos observados no emulador; e um conjunto de dados que outras pessoas possam reproduzir. Das limitações, destaco três. Achar o SDK no código não prova que ele enviou dados; por isso observo o tráfego de uma parte dos aplicativos. As políticas falam de tipos de dados, e não do nome do SDK; por isso não citar o nome não conta como omissão. E uma divergência não prova infração à LGPD; é um indício.

## Slide 25: 5 Conclusão

Para concluir: o problema está definido, o método é viável e a hipótese está pronta para ser testada no Capstone II. Em uma frase: vou comparar o que os aplicativos do governo dizem ao cidadão sobre os dados com o que está dentro deles e, onde der para observar, com o que eles de fato enviam. Obrigado, e fico à disposição para as perguntas.

## Slide 26: Referências

Não é para ler. São as referências citadas nos slides, com a mesma numeração do texto do TCC (padrão IEEE do modelo do Capstone); a lista completa está no texto. Pode passar direto para o slide de encerramento.

## Slide 27: Encerramento

Slide de encerramento do template. Pode ficar na tela durante as perguntas.

## Cola para as perguntas

- Números: 590 aplicativos achados, 396 candidatos e 376 oficiais (85 federais, 199 estaduais, 92 municipais) · AndroZoo: 92 de 396 (23,2%), contra 160 de 190 comerciais (84,2%) · piloto: 75%, 95% e 80% com rastreador; κ 0,52, ou 0,69 sem os 88 possíveis falsos positivos do B · políticas acessíveis: 323 de 396 (81,6%) · nenhum dos 376 declara anúncios na Google Play, contra 33,2% dos 190 comerciais · revisão: 396 resultados, 312 sem repetidos; na triagem por título e resumo, 161 excluídos, 3 revisões para a bola de neve e 148 selecionados; com o escopo restrito a declarado × feito e governo, ficam 100 (90 pelas buscas dessas questões e 10 que voltaram na conferência pelo título e pelo resumo): 70 com indicação de inclusão, que vão direto para a leitura completa, e 30 com dúvida, que passam antes por uma segunda triagem (fevereiro).
- Por que 10%? Fixei antes de qualquer dado e não mudo depois. Fica bem abaixo da literatura (Andow 42,4%; Samarasinghe 27%) porque esses estudos contam aplicativos, e um aplicativo entra na conta se tiver um fluxo com problema; eu conto pares, e cada aplicativo costuma ter vários rastreadores (mediana de 10 domínios, de 5 empresas, em Binns et al.), então a taxa por par tende a ser menor. Ao mesmo tempo, 1 em cada 10 SDKs sem declaração num serviço público já é falha de transparência recorrente. O resultado principal é a proporção com IC95%; os 10% só a transformam em decisão. Se ficar abaixo, não dá para dizer que o governo é mais transparente que nos outros estudos, só que ficou abaixo do meu patamar. Não é limite da LGPD.
- Como a hipótese vira medida? Está na Tabela 3 do texto: a unidade é o par aplicativo–SDK; a variável, declaração compatível ou ausente; a medida, a proporção de pares sem declaração, com IC95% agrupado por aplicativo; o critério, 10%. Sensibilidade, concordância dos detectores (κ de pelo menos 0,6), descrição dos aplicativos e tráfego têm linhas próprias, sem teste de hipótese.
- Por que decidir pela proporção, e não pelo intervalo de confiança? Porque analiso todos os aplicativos oficiais, e não uma amostra. O intervalo mostra a precisão e entra como ressalva se incluir os 10%.
- O que você chama de soberania digital? Para Belli et al. (2025), é a capacidade de entender, desenvolver e regular as tecnologias digitais, com controle sobre dados, softwares, hardwares e redes. Depender de SDKs, nuvem e redes de terceiros reduz essa margem, e quem tem jurisdição sobre os nós dessas redes pode obter informações ou negar acesso (Farrell e Newman, 2019). No projeto, uso um recorte operacional: o Estado saber e decidir para onde vão os dados dos seus serviços. SDK estrangeiro indica dependência; dado no exterior, só com o tráfego observado.
- Onde a LGPD obriga o órgão a declarar? Transparência (Art. 6º, VI); informação sobre o uso compartilhado e a finalidade (Art. 9º, V); e, no poder público, informar a previsão legal, a finalidade e as práticas, em veículos de fácil acesso (Art. 23, I). A lei não exige o nome do SDK; exige informar o tratamento e o compartilhamento.
- Por que só Android? 73,76% dos celulares no Brasil (StatCounter, out. 2026); no iPhone os aplicativos são criptografados e não há ferramenta pública para baixá-los em escala (Kollnig et al., 2022); a seção “Segurança dos dados” é da Google Play. Não quer dizer que o iPhone seja mais seguro.
- Como vai observar o tráfego sem celular Android? No emulador do Android Studio, no computador, com o mitmproxy registrando as conexões. Abro cada aplicativo sem login, sem conta pessoal. Se um aplicativo não funcionar no emulador, registro o motivo e reporto quantos foram.
- Por que uma hipótese só? Para concentrar o trabalho no que dá para provar no Capstone II: as declarações. A comparação dos aplicativos com dados sensíveis saiu do projeto.
- O κ de 0,52 não é baixo? É moderado. Por isso a concordância entre detectores é uma checagem do instrumento, com limiar de 0,6, e não uma hipótese.
- A classificação das políticas não fica subjetiva? Os critérios das cinco situações serão fixados antes da coleta, com exemplos para separar “informação insuficiente” de “ausência de declaração compatível”. Por sugestão do orientador, posso usar mais de um LLM numa primeira classificação e conferir eu mesmo os casos em que eles divergem; a regra fica registrada no plano de análise, antes da coleta.
- Ter o SDK no aplicativo prova que dados foram enviados? Não. O envio só é observado na análise de tráfego de uma parte dos aplicativos.
- Quais são os riscos? Bloqueio do download na Google Play (teste em cinco aplicativos em fevereiro); aplicativo que não roda no emulador (motivo registrado e proporção reportada); κ instável com prevalência alta (reporto também as concordâncias positiva e negativa); política genérica (as cinco situações da classificação); achado grave (comunicação prévia ao órgão e, se couber, ao CTIR Gov e à ANPD, com o orientador).
- Por que a revisão caiu de 1.531 para 396? Exigi um termo do tema no título, comecei em 2018, quando o GDPR passou a valer e a LGPD foi sancionada, e tirei a questão sobre detecção de bibliotecas, que ficou como fundo no referencial. Os estudos de controle dentro desse escopo continuaram sendo achados.
- Você já leu os artigos da revisão? Ainda não. Fiz as buscas e a triagem por título e resumo, que selecionou 148 registros; com o escopo restrito às duas questões centrais, ficaram 100. No Capstone II, em fevereiro, os 30 com dúvida passam por uma segunda triagem, pela introdução e pela conclusão, e a leitura completa começa pelos 70 com indicação de inclusão, antes de qualquer resultado.
- Como garante a triagem, se fez sozinho? Vou triar de novo 32 registros sorteados (10% dos 312), sem ver a decisão anterior, e comparar as duas classificações pelo κ de Cohen; abaixo de 0,6, sorteio outros 32.
- Por que a revisão ficou só com duas questões? Para concentrar a leitura no que a hipótese testa: o confronto entre o declarado e o detectado e os aplicativos de governo. A prevalência de rastreadores é contexto, e a parte jurídica se apoia na LGPD e nos guias da ANPD. Não cortei só pela busca de origem: conferi pelo título e pelo resumo os 58 que vieram só das buscas retiradas, e 10 voltaram, como os estudos do Monitora Covid-19, do Conecte SUS e do NZ COVID Tracer. Os estudos só de prevalência continuam citados no texto.
- Quantos estudos você espera incluir? Ainda não dá para dizer: o número sai da segunda triagem e da leitura completa, com os critérios do protocolo. Por isso o fluxograma só tem contagens até a triagem.
- Por que 67 referências? São 36 artigos sobre o tema, 3 textos sobre soberania digital e 28 de leis, guias da ANPD, documentação da Google Play, ferramentas e métodos (estatística e protocolo da revisão).
- De onde vêm as figuras? Dos artigos citados, de acesso aberto, com a fonte embaixo de cada uma: Kollnig et al. (2021 e 2022), Andow et al. (2020) e Zhan et al. (2022). O gráfico das empresas de rastreamento é refeito a partir da Tabela 1 de Binns et al. (2018).
- Se não souber: “Isso ainda não medi; está previsto para o Capstone II.”
