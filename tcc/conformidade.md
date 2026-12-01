# O que falta

Atualização: 27/11/2026.

## O que a disciplina exige

| Exigência | Data | Situação |
|---|---|---|
| Simulação de defesa: 15 min de apresentação e 10 de perguntas | terça, 24/11, por volta das 10h30 | Feita. Os comentários da professora Patrícia foram aplicados ao texto e aos slides em 25/11 |
| Projeto em PDF no Canvas, no modelo do IDP | até 03/12 | Texto reescrito em 25/11 (hipótese única, revisão afunilada, plataforma Android, κ explicado, emulador na análise dinâmica) e passado em 26/11 para o modelo LaTeX oficial do Capstone (cinco seções, XeLaTeX, citações IEEE); PDF recompilado. Em 27/11, o projeto compilou no Overleaf e recebeu correções de diagramação (títulos sozinhos no pé da página, tabelas isoladas, endereços e hifenização das referências, "SDKs" na capa e siglas por extenso) e passou de 70 para 63 referências, com 36 artigos sobre o tema; a classe do modelo (`configs/idp-model.cls`) foi traduzida para o português, com o abstract e as keywords em inglês antes do resumo; PDF com 52 páginas. Em 1º/12, depois da comparação com outro TCC da turma: a fundamentação teórica (2.1) passou de cerca de 1.100 para 2.700 palavras, com a nova 2.1.4 sobre as declarações de privacidade (política e seção "Segurança dos dados"); entrou a lista de abreviaturas e siglas; a folha de aprovação ficou sem a data e sem a linha do terceiro membro; 64 referências (nova: ajuda da Google sobre a "Segurança dos dados"); PDF com 56 páginas; slides regenerados com a nova numeração. A declaração de uso de IA da Seção 3.9 foi retirada a pedido do autor, que informou que o orientador está ciente do uso, dispensou a declaração e avisou a professora da disciplina. Na revisão final de 1º/12 (texto inteiro e os 34 slides), entraram só ajustes pequenos: LGPD por extenso no resumo, o AndroZoo explicado no resumo e no abstract, as sete finalidades da "Segurança dos dados" separadas por ponto e vírgula e, na fala do slide 10, as declarações de privacidade. Depois, a pedido do autor, que ainda não leu os textos da revisão, o texto e os slides passaram a relatar a revisão só até a triagem (148 selecionados: 97 I e 51 T); a 2.2.4 virou "Lacuna e contribuição", sem a tabela das propostas de inclusão; e o protocolo ganhou a versão 2.2, com a segunda triagem dos registros T antes da leitura completa no Capstone II. Em seguida, também a pedido do autor, a versão 2.3 restringiu a revisão às questões declarado × detectado e governo: dos 148 selecionados, ficam 90 (62 I e 28 T) e saem 58 (`scripts/revisao_afunilamento_v23.py`); o texto tem 57 páginas e 63 referências. O cronograma do slide 21 ficou mais detalhado. Falta entregar no Canvas |
| Defesa final: 15 min de apresentação e 15 de perguntas | 08/12, 10/12 ou 15/12 | Slides em `apresentacao/apresentacao-defesa-final.pptx`, refeitos em 27/11 na ordem das seções do texto, no mesmo template do IDP, com divisórias por seção, gráficos e figuras dos artigos citados; falas de cerca de 13 min em `apresentacao/roteiro-defesa-final.md`. Falta ensaiar de novo, porque a ordem mudou |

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

- Conferência das 26 decisões da leitura completa ainda não conferidas (9 das 35 foram conferidas em 21/11).
- Leitura dos 113 registros da revisão ainda em aberto (versão 2.1 do protocolo), inclusive buscando os textos pela CAPES, conferência cega dos 32 registros da amostra e bola de neve.
- Conferência da classificação dos 376 aplicativos.
- Definição, com o orientador, do detector principal e do plano de análise.
- Teste de coleta direta de cinco aplicativos e teste da captura de tráfego no emulador do Android Studio (não é preciso celular Android).
