# O que falta

Atualização: 01/12/2026.

## O que a disciplina exige

| Exigência | Data | Situação |
|---|---|---|
| Simulação de defesa: 15 min de apresentação e 10 de perguntas | terça, 24/11, por volta das 10h30 | Feita. Os comentários da professora Patrícia foram aplicados ao texto e aos slides em 25/11 |
| Projeto em PDF no Canvas, no modelo do IDP | até 03/12 | Texto reescrito em 25/11 (hipótese única, revisão afunilada, plataforma Android, κ explicado, emulador na análise dinâmica) e passado em 26/11 para o modelo LaTeX oficial do Capstone (cinco seções, XeLaTeX, citações IEEE); PDF recompilado. Em 27/11, o projeto compilou no Overleaf e recebeu correções de diagramação (títulos sozinhos no pé da página, tabelas isoladas, endereços e hifenização das referências, "SDKs" na capa e siglas por extenso) e passou de 70 para 63 referências, com 36 artigos sobre o tema; a classe do modelo (`configs/idp-model.cls`) foi traduzida para o português, com o abstract e as keywords em inglês antes do resumo; PDF com 52 páginas. Em 1º/12, depois da comparação com outro TCC da turma: a fundamentação teórica (2.1) passou de cerca de 1.100 para 2.700 palavras, com a nova 2.1.4 sobre as declarações de privacidade (política e seção "Segurança dos dados"); entrou a lista de abreviaturas e siglas; a folha de aprovação ficou sem a data e sem a linha do terceiro membro; 64 referências (nova: ajuda da Google sobre a "Segurança dos dados"); PDF com 56 páginas; slides regenerados com a nova numeração. A declaração de uso de IA da Seção 3.9 foi retirada a pedido do autor, que informou que o orientador está ciente do uso, dispensou a declaração e avisou a professora da disciplina. Na revisão final de 1º/12 (texto inteiro e os 34 slides), entraram só ajustes pequenos: LGPD por extenso no resumo, o AndroZoo explicado no resumo e no abstract, as sete finalidades da "Segurança dos dados" separadas por ponto e vírgula e, na fala do slide 10, as declarações de privacidade. Depois, a pedido do autor, que ainda não leu os textos da revisão, o texto e os slides passaram a relatar a revisão só até a triagem (148 selecionados: 97 I e 51 T); a 2.2.4 virou "Lacuna e contribuição", sem a tabela das propostas de inclusão; e o protocolo ganhou a versão 2.2, com a segunda triagem dos registros T antes da leitura completa no Capstone II. Em seguida, também a pedido do autor, a versão 2.3 restringiu a revisão às questões declarado × detectado e governo (`scripts/revisao_afunilamento_v23.py`). Depois de uma leitura crítica externa do texto, os 58 selecionados que só tinham vindo das buscas retiradas foram conferidos pelo título e pelo resumo, porque a origem da busca, sozinha, não prova que um registro seja irrelevante: 10 voltaram, entre eles os estudos do Monitora Covid-19, do Conecte SUS e do NZ COVID Tracer, e ficam 100 (70 I e 30 T), com 48 fora. Na mesma rodada, entraram a Tabela 3, que liga a hipótese e os objetivos às variáveis, às medidas e aos critérios (Seção 3.7), e uma justificativa mais completa do patamar de 10% (Seção 1.4: fixado antes da coleta, contagem por par e não por aplicativo, mediana de dez domínios de rastreamento por aplicativo em Binns et al.); o texto tem 58 páginas e 64 referências (volta Pybus et al., 2026). O cronograma do slide 21 ficou mais detalhado. Em 04/12, o orientador aprovou o texto e sugeriu duas melhorias, nenhuma obrigatória para a entrega: reforçar o parágrafo de soberania digital da Seção 2.1.3, feito no mesmo dia com Couture e Toupin (2019), Belli et al. (2025) e Farrell e Newman (2019), conferidos na fonte (Krasner, 1999, ficou de fora, por ser de ciência política e por não ter sido possível conferir a definição na fonte); e usar mais de um LLM na classificação das declarações, com validação humana nas divergências, que fica para o Capstone II. O texto tem 58 páginas e 67 referências. Falta entregar no Canvas |
| Defesa final: 15 min de apresentação e 15 de perguntas | 08/12, 10/12 ou 15/12 | Slides em `apresentacao/apresentacao-defesa-final.pptx`, refeitos em 27/11 na ordem das seções do texto, no mesmo template do IDP, com gráficos e figuras dos artigos citados; falas de cerca de 13 min em `apresentacao/roteiro-defesa-final.md`. Em 03/12, a pedido do autor, o deck passou de 34 para 27 slides sem perder conteúdo: saíram as cinco divisórias de seção, e as quatro páginas com as 64 referências do texto viraram um slide com as citadas nos slides, com a mesma numeração; os slides 3.4, 3.5, 3.8, 4.1.1 e 4.1.3 foram refeitos (fórmulas em palavras, detectores no 3.4, piloto sem repetir o método) e as figuras dos artigos passaram a ocupar dois slides; fala de cerca de 13 min. Em 05/12, depois da entrega do texto, as falas foram revisadas (repetições entre a hipótese e os correlatos cortadas, soberania de dados na justificativa, conferência da triagem no slide da revisão) e a cola ganhou respostas sobre a classificação das políticas e a conferência da triagem. Falta ensaiar de novo |

## Até a simulação (24/11)

| # | O quê | Até |
|---|---|---|
| 1 | ~~Confirmar no Canvas o dia e o horário da simulação~~ Feito: 24/11, por volta das 10h30 | 19/11 |
| 2 | Estudar pelo guia, partes 1 a 8 | 21/11 |
| 3 | Ensaiar a apresentação com cronômetro pelo menos três vezes, uma delas gravada (guia, parte 13) | 23/11 |
| 4 | Treinar as perguntas sem olhar as respostas (guia, partes 14, 15 e 16) | 23/11 |
| 5 | Levar os slides em PDF e em .pptx, num pendrive e na nuvem | 24/11 |
| 6 | Fazer o ensaio da apresentação que o orientador ofereceu, de preferência na segunda | 23/11 |
| 7 | Substituir no Overleaf o `main.tex` com o novo foco e avisar o orientador | 23/11 |

## Até a entrega (03/12)

| # | O quê | Até |
|---|---|---|
| 1 | Consolidar os comentários do orientador e revisar o texto; se não chegarem até 27/11, enviar lembrete | 27/11 |
| 1a | ~~Criar no Overleaf o projeto com o zip no modelo do Capstone (compilador XeLaTeX)~~ Feito em 27/11. Falta avisar o orientador da mudança de modelo e da versão 2.1 da revisão | 27/11 |
| 2 | Registrar as perguntas da simulação e incorporar os ajustes pertinentes | 25/11 |
| 3 | Decidir com o orientador se a Caixa fica no corpus (com uma frase explicando o critério) ou sai | com os comentários |
| 4 | ~~Definir a linha do terceiro examinador~~ Feito em 1º/12: a folha de aprovação mostra só o orientador e a Profa. Patrícia; se a disciplina informar o terceiro examinador, preencher `\membrobancaii` no `main.tex` | 01/12 |
| 5 | Recompilar o PDF, conferir sumário, gráficos e referências e entregar no Canvas | 03/12 |

Evitar revisões paralelas enquanto o orientador comenta o documento: consolidar as alterações após receber o retorno e registrar a versão entregue.

## Fica para o Capstone II

Nada disto é exigido para 03/12. O texto já diz que essas etapas vêm depois.

- Revisão sistemática (versão 2.3 do protocolo): segunda triagem dos 30 registros com dúvida, leitura completa dos 70 com indicação de inclusão e dos mantidos na segunda triagem, inclusive buscando os textos pela CAPES, avaliação de qualidade, bola de neve e conferência cega dos 32 registros da amostra.
- Conferência da classificação dos 376 aplicativos.
- Classificação das declarações com mais de um LLM e validação humana nas divergências (sugestão do orientador em 04/12), com critérios definidos antes da coleta para separar "informação insuficiente" de "ausência de declaração compatível".
- Definição, com o orientador, do detector principal e do plano de análise.
- Teste de coleta direta de cinco aplicativos e teste da captura de tráfego no emulador do Android Studio (não é preciso celular Android).
