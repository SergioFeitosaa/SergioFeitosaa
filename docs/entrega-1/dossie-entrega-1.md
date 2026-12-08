# Dossiê de Documentação da Entrega 1
## Agenda Saúde Digital Tacaratu: login, página inicial e página de campanha
Squad Documentação · Versão 1.0, para aprovação · [DATA] · Líder: Sérgio Ricardo Feitosa

# 1. Controle do documento
Versão: 1.0, documento para aprovação da coordenação.
Data: [DATA].
Responsável: Sérgio Ricardo Feitosa, líder do Squad Documentação.
Squad: Sérgio Ricardo Feitosa (líder), Giselly Luiza Rocha de Lima, Gabriel de Souza Costa Melo e Luciano Alves da Silva.
Objeto: Entrega 1, telas de Login, Página inicial e Página de campanha.
Aprovação: Prof. Dr. Pedro Paulo Procópio de Oliveira (coordenação) e docência complementar.
Próxima revisão: [DATA DA PRÓXIMA REUNIÃO].
Fontes: Especificação de Requisitos v1.1 (18/11/2026), Escopo do Projeto v1.0 (18/11/2026), diagnóstico de campo (11/11/2026) e devolutiva da Secretaria (04/12/2026).

# 2. Apresentação da documentação oficial
Esta é a documentação oficial da Entrega 1 do projeto Agenda Saúde Digital Tacaratu. Ela reúne, em um só lugar, o problema que o projeto resolve, o objetivo da entrega, os requisitos que as telas precisam cumprir, os critérios com que cada item será aceito e as evidências que comprovam a execução. Tudo o que está aqui pode ser conferido por outra pessoa: na tela, no registro de teste ou no documento anexado.

## 2.1 Por que ela existe
- Registrar a decisão: o que entrou no escopo, o que ficou para depois e por quê. Decisão que não está escrita volta como discussão na reunião seguinte.
- Dar base ao aceite: o critério é escrito antes da construção, para que o aceite não dependa da opinião de quem olha a tela primeiro.
- Garantir continuidade: em seis meses a equipe muda, e quem chegar depois precisa entender o projeto sem depender de quem saiu.

## 2.2 Para quem ela é escrita
- Coordenação e docência: aprovam escopo, critério e prazo, e usam o documento como base do aceite.
- Squad Documentação: mantém o documento, revisa os textos e organiza as evidências.
- Squads Front e Back: executam a partir daqui; cada requisito tem tela, critério e prova.
- Secretaria Municipal de Saúde: valida o conteúdo que aparece como oficial.
- Quem assume o projeto depois: lê esta documentação antes de escrever a primeira linha.

## 2.3 O que ela não é
- Não substitui a Especificação de Requisitos v1.1, que continua sendo a fonte de escopo do projeto.
- Não decide tecnologia: stack, arquitetura e modelo de dados são do Squad Back.
- Não valida conteúdo de saúde: essa validação é da Secretaria.
- Não é peça de divulgação: não anuncia resultado antes de existir evidência.
- Não é relatório de atividades: registra entrega e prova, não esforço.

## 2.4 A dimensão de inovação que esta documentação registra
Este projeto não inova por usar tecnologia nova. Inova por mudar o acesso e o processo, e é isso que a documentação precisa deixar visível.
- Acesso: informação oficial de saúde em linguagem simples, disponível sem login, em celular e em computador, com as quatro ações essenciais funcionando mesmo sem rede.
- Processo: cada conteúdo publicado tem responsável e data, e publicação sem aprovador nomeado é bloqueada pela própria regra do sistema.
- Curadoria: o que o cidadão lê passa por revisão de texto e validação da Secretaria, com registro de quem validou e quando.

Inovação, aqui, é a informação chegar inteira e verificável a quem precisa dela, e continuar chegando depois que a equipe do projeto sair.

## 2.5 Como ler este documento
- Quem decide: seções 3 a 6, com contexto, objetivo, escopo e requisitos, e as decisões pedidas na seção 13.
- Quem executa: seções 6 a 9, com requisitos, critérios de aceite, revisão de textos e evidências.
- Quem verifica: Anexos Operacionais, com os critérios por tela, o roteiro de demonstração e o índice de evidências.

## 2.6 Como ela se mantém
Este é um documento vivo. Toda versão tem número, data, autor e registro de aprovação. A fonte fica versionada em repositório e o documento publicado é cópia dela: mudança fora desse fluxo não vale. A versão vigente é sempre a que tem o registro de aprovação preenchido.
Regra que vale para todo o documento: o que não está escrito, com critério e evidência, não aconteceu.

# 3. Problemática
## 3.1 O território e a ausência
Tacaratu tem 23.902 habitantes (Censo IBGE 2022) e uma rede municipal de saúde que atende a população com informação dispersa. Não existe um lugar oficial, único e simples onde o cidadão consulte o que está acontecendo na rede: qual campanha está no mês, onde ela acontece, que documentos levar e a quem recorrer.
Na prática, quem quer saber sobre a campanha de diabetes depende de perguntar a alguém, de um cartaz na unidade ou de uma publicação que não existe. A informação existe na Secretaria; o acesso a ela é que não tem canal.

## 3.2 O que o diagnóstico revelou
O diagnóstico de campo, respondido pela gestão da Secretaria em 11/11/2026, sustenta o escopo com quatro achados objetivos:
- Dos 18 temas prioritários apontados pela gestão, 12 não têm responsável nomeado.
- Dos 19 revisores na lista, nenhum tem e-mail institucional confirmado.
- Das 8 campanhas de 2026, 6 não têm revisor responsável.
- Dos 5 canais oficiais da Secretaria, todos são de atendimento: nenhum publica conteúdo.
Os quatro achados apontam para o mesmo ponto: não é só falta de site. É falta de responsável nomeado e de data no conteúdo que circula. Por isso a plataforma precisa mostrar quem responde pelo conteúdo e quando ele foi atualizado, e não apenas exibir a campanha.

## 3.3 O problema formulado
A rede de atenção de Tacaratu não tem um canal oficial de informação de saúde, em linguagem simples e acessível, que diga ao cidadão o que está acontecendo na rede; e a Secretaria não tem um fluxo que garanta que o conteúdo publicado tenha responsável e data.
A Entrega 1 responde à primeira metade desse problema: a vitrine pública. A segunda metade, o fluxo editorial com aprovação registrada, entra nas entregas seguintes e depende do Squad Back.

# 4. Objetivo
## 4.1 Objetivo geral
Entregar a primeira versão navegável da plataforma, com login, página inicial e página de campanha, capaz de permitir que o cidadão encontre a campanha de hipertensão e diabetes e a programação do mês, com páginas públicas acessíveis sem autenticação e conteúdo verificável.

## 4.2 Objetivos específicos da Entrega 1
- Registrar critérios de aceite verificáveis para as três telas antes da construção, para que o aceite não dependa de opinião.
- Garantir que página inicial e página de campanha funcionem sem login, em celular e em computador.
- Amarrar a programação ao mês e ao ano da campanha, com mensagem clara quando não houver atividade cadastrada.
- Revisar os textos em linguagem simples e marcar, item por item, o que exige validação da Secretaria.
- Organizar as evidências da entrega com rastreabilidade de requisito para tela, critério e evidência.

## 4.3 Não-objetivos
- Painel editorial completo (telas T-25 a T-29) e fluxo de aprovação registrado.
- Trilha de auditoria, gestão de contas com os seis perfis e encarregado de dados (LGPD).
- Cadastro de unidades de saúde e diretório completo de contatos.
- Publicação em produção ou integração com sistemas de saúde do município.

# 5. Escopo da Entrega 1
## 5.1 As três telas
- Login: acesso dos usuários cadastrados, com e-mail, senha e recuperação de acesso, mensagens claras para campos vazios e dados inválidos, uso por teclado e em celular.
- Página inicial: destaque para a campanha de hipertensão e diabetes, menu com início, campanhas, onde atender, informações de saúde e canais oficiais, acesso rápido, orientação sobre atendimento emergencial e rodapé com localização e contatos.
- Página de campanha: tema diabetes em destaque, mês e ano visíveis, público-alvo, locais e orientações de participação, programação do mês em ordem de data com horário e local, documentos necessários, canal oficial de contato, responsável pelo conteúdo e data de atualização.
As três telas devem permitir demonstração navegável em celular e em computador. A página inicial e a página de campanha são públicas: o cidadão consulta sem login.

## 5.2 Dentro e fora do escopo
Escopo desta entrega: as três telas navegáveis e conectadas entre si; responsividade de 320 px a 1440 px; estados de vazio, de carregando e de erro; revisão dos textos; critérios de aceite; evidências organizadas.
Fora do escopo desta entrega: publicação em produção; integração com sistemas de saúde; qualquer conteúdo clínico, prontuário ou prescrição; envio real de e-mail de recuperação, caso o Squad Back ainda não tenha o serviço; painel de gestão.

## 5.3 Definição de pronto da entrega
Um item está pronto quando está revisado, testado, documentado e rastreado até o requisito, conforme combinado na reunião de 24/11. Nenhum item entra na demonstração com pendência aberta: pendência vai para a tabela do Quadro 4, com responsável e prazo.

# 6. Requisitos
## 6.1 Requisitos funcionais
Os requisitos deste escopo estão no Quadro 1. Cada um tem identificador próprio, prioridade MoSCoW e critério de aceite correspondente no Anexo A dos Anexos Operacionais. A referência de tela será atualizada quando a numeração oficial for confirmada na Especificação v1.1 (pendência P-01).
Quadro 1. Requisitos funcionais da Entrega 1.
| ID | Requisito | Tela | Prioridade |
| RF-01 | Login com e-mail e senha para usuário cadastrado | Login | Deve |
| RF-02 | Recuperação de acesso por e-mail | Login | Deve |
| RF-03 | Mensagem específica para campo obrigatório em branco | Login | Deve |
| RF-04 | Mensagem clara para e-mail em formato inválido, antes do envio | Login | Deve |
| RF-05 | Aviso de carregamento e de falha no envio | Login | Deve |
| RF-06 | Bloqueio de envio duplicado | Login | Deve |
| RF-07 | Encaminhamento para o destino acordado após autenticar | Login | Deve |
| RF-08 | Destaque da campanha de hipertensão e diabetes | Inicial | Deve |
| RF-09 | Menu com início, campanhas, onde atender, informações de saúde e canais oficiais | Inicial | Deve |
| RF-10 | Acesso rápido aos serviços | Inicial | Deve |
| RF-11 | Orientação sobre atendimento emergencial | Inicial | Deve |
| RF-12 | Rodapé com localização, contatos, canais e acesso rápido | Inicial | Deve |
| RF-13 | Resumo da programação limitado ao mês da campanha | Inicial | Deve |
| RF-14 | Título, tema e período da campanha em destaque | Campanha | Deve |
| RF-15 | Programação do mês em ordem de data, com horário e local | Campanha | Deve |
| RF-16 | Mensagem clara quando não houver atividade cadastrada | Campanha | Deve |
| RF-17 | Público-alvo, locais e orientações de participação | Campanha | Deve |
| RF-18 | Documentos necessários e canal oficial de contato | Campanha | Deve |
| RF-19 | Responsável pelo conteúdo e data de atualização | Campanha | Deve |
| RF-20 | Marcação de conteúdo ainda não validado pela Secretaria | Campanha | Deveria |
| RF-21 | Filtro da programação por mês e ano | Campanha | Deveria |
| RF-22 | Ações e vacinação abertas ao cidadão | Campanha | Deveria |
| RF-23 | Perguntas frequentes sobre vacinas e campanhas | Campanha | Poderia |

## 6.2 Requisitos não funcionais
Os requisitos não funcionais estão no Quadro 2 e valem para as três telas. Não são acessórios: acessibilidade e responsividade são critério de aceite, não melhoria posterior.
Quadro 2. Requisitos não funcionais aplicáveis à Entrega 1.
| ID | Requisito | Critério verificável | Tela |
| RNF-01 | Acessibilidade conforme WCAG 2.1 AA | Contraste, teclado, foco visível e texto alternativo conferidos | Todas |
| RNF-02 | Responsividade de 320 px a 1440 px | Três larguras testadas sem rolagem horizontal | Todas |
| RNF-03 | Operação completa por teclado | Percurso sem uso de mouse, em ordem lógica | Todas |
| RNF-04 | Texto ampliável até 200 por cento | Zoom sem perda de conteúdo | Todas |
| RNF-05 | Páginas públicas abertas sem autenticação | Acesso por link direto em janela anônima | Inicial e Campanha |
| RNF-06 | Primeira exibição útil em até 3 segundos | Medição em rede 3G simulada | Todas |
| RNF-07 | Mensagem de erro em linguagem simples, sem código técnico | Revisão de todos os textos de erro | Todas |
| RNF-08 | Nenhum dado pessoal em página pública | Inspeção de conteúdo e de rede | Todas |
| RNF-09 | Coerência de nome da campanha e de canal entre telas | Comparação entre Inicial e Campanha | Inicial e Campanha |
| RNF-10 | Conteúdo sempre com responsável e data | Inspeção de cada bloco de conteúdo | Campanha |

## 6.3 Premissas e restrições
- O back-end e a autenticação ainda não existem. O login será validado contra contrato de dados acordado com o Squad Back e, até lá, demonstrado em ambiente de demonstração declarado como tal.
- O conteúdo da campanha é da Secretaria. Enquanto não houver conteúdo oficial validado, a demonstração usa massa de exemplo identificada como exemplo.
- A numeração oficial das telas e a versão vigente da especificação precisam ser confirmadas pela coordenação (P-01).
- Não há publicação em produção nesta entrega; o aceite é sobre a versão demonstrável.

# 7. Critérios de aceite e verificação
Cada critério tem identificador (CT-LOG, CT-HOM, CT-CAM), enunciado verificável, método de verificação e evidência esperada. Critério que não pode ser verificado por outra pessoa não serve: se não é observável na tela, no registro de teste ou no documento, não é critério.
A verificação é feita duas vezes: em computador e em celular. O resultado de cada item é registrado como conforme ou não conforme, com data, responsável e evidência anexada. A lista completa está no Anexo A dos Anexos Operacionais.
Regra de aceite: um item só é aceito com critério escrito antes da construção, execução registrada e evidência anexada. Faltando qualquer um dos três, o item volta para a fila.

# 8. Revisão de textos e validação editorial
## 8.1 Regras de linguagem
- Frase curta e ordem direta. Uma ideia por frase.
- Sem sigla sem explicação na primeira ocorrência.
- Nome oficial da campanha, sempre igual ao usado pela Secretaria.
- Data sempre completa: dia, mês e ano. Horário sempre com o local ao lado.
- Nenhum texto promete atendimento, vaga, resultado ou diagnóstico.
- Telefone, endereço e canal conferidos na fonte oficial, não em publicação antiga.

## 8.2 O que exige validação da Secretaria
Exigem validação registrada da Secretaria antes de aparecer como conteúdo oficial: nome e mês da campanha; locais, datas e horários das ações; público-alvo e orientações de participação; documentos necessários; orientações de atendimento emergencial; canais, telefones e endereços.
O registro da validação tem nome de quem validou, data e versão do texto. Sem esse registro, o texto aparece na demonstração como exemplo, marcado como tal.

## 8.3 Situação do texto
Cada texto recebe um status: rascunho, revisado ou validado pela Secretaria. O status fica visível no controle do squad. Texto sem status validado não é apresentado como conteúdo oficial em nenhuma reunião.

# 9. Evidências da entrega
## 9.1 O que conta como evidência
- Captura de tela datada, com a tela e o estado que se quer comprovar.
- Vídeo curto de navegação, quando o critério é de comportamento.
- Registro de execução de teste: passo, resultado esperado, resultado obtido.
- Link de commit ou de pull request revisado.
- Ata, e-mail ou print da validação da Secretaria.

## 9.2 Padrão de identificação
Toda evidência recebe identificador no formato EV-E1-TELA-SEQ, por exemplo EV-E1-LOG-01. O identificador é citado no critério correspondente, de modo que qualquer pessoa saia do documento para a prova em um clique.

## 9.3 Regra de evidência
Sem evidência, o item não é aceito. Evidência sem data, sem responsável ou sem vínculo com um critério também não conta. O índice e o modelo de registro estão no Anexo B dos Anexos Operacionais.

# 10. Rastreabilidade
A rastreabilidade é o que separa documentação de opinião. Cada requisito desta entrega nasce de um achado do diagnóstico ou de uma orientação registrada, chega a uma tela, é verificado por um critério e é comprovado por uma evidência. O Quadro 3 mostra a cadeia completa para os cinco achados que sustentam a Entrega 1.
Quando um item não fecha a cadeia, há duas leituras possíveis: falta requisito ou falta evidência. As duas se resolvem antes da reunião, não durante.
Quadro 3. Matriz de rastreabilidade da Entrega 1.
| Achado ou orientação | Requisitos | Tela | Critérios | Evidências |
| A produção não tem canal oficial: 5 canais, nenhum publica conteúdo | RF-08, RF-09, RF-10, RF-12 | Inicial | CT-HOM-01 a CT-HOM-05, CT-HOM-07 | EV-E1-HOM-01 a EV-E1-HOM-07 |
| Campanhas sem data oficial e sem revisor: 6 de 8 sem responsável | RF-14, RF-15, RF-19, RNF-10 | Campanha | CT-CAM-01 a CT-CAM-04, CT-CAM-09 | EV-E1-CAM-01 a EV-E1-CAM-09 |
| Programação do mês pedida pela Secretaria em 04/12 | RF-13, RF-15, RF-16, RF-21 | Inicial e Campanha | CT-HOM-09, CT-CAM-03, CT-CAM-04, CT-CAM-05, CT-CAM-12 | EV-E1-HOM-09, EV-E1-CAM-03 a EV-E1-CAM-05, EV-E1-CAM-12 |
| Páginas públicas exigidas sem autenticação | RF-08, RNF-05 | Inicial e Campanha | CT-LOG-14, CT-HOM-11, CT-CAM-11 | EV-E1-LOG-14, EV-E1-HOM-11, EV-E1-CAM-11 |
| Acessibilidade e uso em celular como critério de aceite | RNF-01, RNF-02, RNF-03, RNF-04 | Todas | CT-LOG-10, CT-LOG-11, CT-LOG-12, CT-HOM-13 a CT-HOM-15, CT-CAM-17 | EV-E1-LOG-10 a EV-E1-LOG-12, EV-E1-HOM-13 a EV-E1-HOM-15, EV-E1-CAM-17 |

## 11. Pendências, riscos e dependências
O Quadro 4 reúne pendências institucionais e riscos de entrega, com responsável e ação. Pendência sem responsável nomeado é risco; risco sem ação é atraso anunciado.
As pendências P-01, P-02 e P-05 bloqueiam o aceite desta entrega. As demais afetam a próxima entrega e devem ser tratadas na mesma reunião.
Quadro 4. Pendências, riscos e dependências.
| ID | Pendência | Impacto na Entrega 1 | Responsável | Ação e prazo |
| P-01 | Numeração oficial das telas e versão vigente da especificação não confirmadas | Rastreabilidade não fecha: requisito sem tela oficial | Coordenação | Confirmar em reunião e publicar a lista de telas |
| P-02 | Contrato de dados do login e da programação não acordado entre Front e Back | Login e programação podem divergir de dados na demonstração | Líderes de Front e Back | Fechar contrato e registrar em ata, antes da verificação |
| P-03 | Ausência de responsável nomeado em 12 dos 18 temas prioritários | Conteúdo de campanha sem dono e sem data confiável | Secretaria, via coordenação | Lista de temas com responsável nomeado |
| P-04 | Nenhum revisor com e-mail institucional confirmado | Validação de texto sem registro formal | Secretaria, via coordenação | Confirmar e-mails e registrar validações |
| P-05 | Canal oficial de contato do projeto não definido | Dúvidas do squad sem destino e pendências sem escalada | Coordenação | Definir canal e regra de horário |
| P-06 | Back-end e autenticação ainda não existem | Login demonstrado sem serviço real | Squad Back | Declarar ambiente de demonstração e prazo da autenticação mínima |
| P-07 | Conteúdo oficial da campanha de diabetes ainda não validado | Página de campanha com massa de exemplo | Squad Documentação e Secretaria | Marcar como exemplo e registrar validação pendente |
| P-08 | Protótipo atual é arquivo único, sem versionamento por tela | Evidência de evolução fica frágil | Squad Front | Versionar e publicar endereço de demonstração |


# 12. Como o squad trabalha esta documentação
## 12.1 Papéis
O líder consolida, revisa e responde pela entrega. As três vices-lideranças dividem a responsabilidade por tela e por texto, de modo que nenhuma tela fique sem dono: uma pessoa responde pelos critérios e pela revisão do login, uma pela página inicial e uma pela página de campanha. A consolidação e o aceite continuam com o líder.

## 12.2 Rotina de atualização
- Quarta: reunião de squad de 30 minutos, com pauta única: o que travou.
- Quinta: revisão cruzada com Front e Back, 45 minutos, com a lista de critérios em tela.
- Sexta: demonstração de 15 minutos do que mudou, com evidência anexada no mesmo dia.
- Toda decisão que altera escopo, critério ou prazo vira linha de ata de uma página, publicada no canal do projeto.

## 12.3 O que se pede do squad nesta versão
Antes de a versão ir para a coordenação, cada integrante confirma três pontos: os critérios das telas sob sua responsabilidade estão verificáveis; os textos revisados têm status registrado; e as evidências já produzidas estão indexadas com identificador. A aprovação do squad é registrada em ata, com data.

# 13. Aprovação e próximos passos
## 13.1 Decisões pedidas nesta reunião
- Aprovar o escopo documentado da Entrega 1, com as três telas e a definição de pronto aqui descrita.
- Confirmar os critérios do Anexo A como base do aceite técnico da entrega.
- Decidir os três bloqueios: numeração oficial das telas (P-01), contrato de dados do login e da programação (P-02) e canal oficial de contato do projeto (P-05).

## 13.2 Próximos passos
- Squad Documentação publica a versão 1.1 com os ajustes decididos em reunião, em até [PRAZO].
- Squad Front entrega as três telas navegáveis com os estados previstos; Squad Back entrega o contrato de dados e a autenticação mínima.
- Verificação conjunta em computador e celular, com registro item a item e evidência anexada.
- Reunião de aceite da Entrega 1 em [DATA], com o índice de evidências fechado.

# 14. Quadros e referências
Os quadros consolidam os dados citados ao longo do documento. Quadro 1: requisitos funcionais. Quadro 2: requisitos não funcionais. Quadro 3: matriz de rastreabilidade. Quadro 4: pendências, riscos e dependências. Quadro 5: registro de aprovação.
Quadro 5. Registro de aprovação.
| Versão | Data | Autor | Alteração | Aprovado por |
| 1.0 | [DATA] | Sérgio Ricardo Feitosa | Versão inicial para aprovação da coordenação | Pendente |
| 1.1 | [DATA] | Squad Documentação | Ajustes decididos na reunião | Pendente |

## Referências
- Especificação de Requisitos v1.1, de 18/11/2026.
- Escopo do Projeto v1.0, de 18/11/2026.
- Diagnóstico de campo respondido pela Secretaria Municipal de Saúde, de 11/11/2026.
- Devolutiva da reunião com a Secretaria e orientações de entrega, de 04/12/2026.
- Anexos Operacionais da Entrega 1: critérios de aceite, padrão de evidência e roteiro de verificação.
