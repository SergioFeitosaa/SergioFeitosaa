# Anexos Operacionais da Entrega 1
## Critérios de aceite, padrão de evidência e roteiro de verificação
Squad Documentação · Versão 1.0 · [DATA] · Líder: Sérgio Ricardo Feitosa

# A. Critérios de aceite por tela
## A.1 Como usar
Cada critério tem identificador, enunciado verificável, forma de verificação e evidência exigida. O resultado é registrado como Conforme (C), Não conforme (NC) ou Não se aplica (NA), com data, responsável e identificador da evidência.
Regra: critério sem método de verificação não entra na lista. Se duas pessoas não chegam ao mesmo resultado ao conferir, o critério está mal escrito e volta para revisão.

## A.2 Tela de login (CT-LOG)
Estes critérios cobrem a entrada de usuários cadastrados, as mensagens de erro e o comportamento em teclado e em celular.

| ID | Critério verificável | Como verificar |
| CT-LOG-01 | Os campos E-mail e Senha têm rótulo visível e associado ao campo. | Inspeção + leitor de tela |
| CT-LOG-02 | O botão Entrar tem nome acessível e responde a Enter. | Teclado |
| CT-LOG-03 | Campo vazio gera mensagem específica do campo, não mensagem genérica. | Teste funcional |
| CT-LOG-04 | E-mail em formato inválido é barrado com mensagem clara antes do envio. | Teste funcional |
| CT-LOG-05 | A mensagem de erro não revela se o e-mail está cadastrado. | Inspeção de texto |
| CT-LOG-06 | Durante o envio há estado de carregando e o botão fica bloqueado contra duplo clique. | Teste funcional |
| CT-LOG-07 | Falha de rede exibe mensagem com ação de tentar novamente. | Teste com rede desligada |
| CT-LOG-08 | O caminho de recuperação de senha está visível e leva a um destino real ou declara indisponibilidade. | Teste funcional |
| CT-LOG-09 | A senha é oculta por padrão e há opção de exibir. | Inspeção |
| CT-LOG-10 | Todos os elementos são alcançáveis por teclado, em ordem lógica, com foco visível. | Teclado |
| CT-LOG-11 | O contraste atende WCAG 2.1 AA para texto normal. | Medição de contraste |
| CT-LOG-12 | A tela funciona em 320 px e em 1440 px sem rolagem horizontal. | Teste responsivo |
| CT-LOG-13 | Após autenticar, o usuário é encaminhado ao destino acordado com o Squad Back. | Teste funcional |
| CT-LOG-14 | Página inicial e página de campanha abrem sem login e não redirecionam para a tela de entrada. | Teste funcional |
| CT-LOG-15 | Nenhuma credencial trafega na URL ou aparece em log de tela. | Inspeção técnica |

## A.3 Página inicial (CT-HOM)
Estes critérios cobrem o destaque da campanha, o menu, o acesso rápido, a orientação de emergência e o rodapé.

| ID | Critério verificável | Como verificar |
| CT-HOM-01 | O destaque principal é a campanha de hipertensão e diabetes e aparece antes da primeira rolagem em celular e em computador. | Inspeção 320 px e 1440 px |
| CT-HOM-02 | O destaque leva à página de campanha correta. | Teste de navegação |
| CT-HOM-03 | O menu apresenta os cinco itens: início, campanhas, onde atender, informações de saúde e canais oficiais. | Inspeção |
| CT-HOM-04 | Item de menu sem página pronta leva a estado declarado, nunca a link quebrado. | Teste de todos os itens |
| CT-HOM-05 | Há bloco de acesso rápido aos serviços, com destino funcional. | Teste de navegação |
| CT-HOM-06 | A orientação sobre atendimento emergencial está visível e com o canal correto. | Inspeção + conferência na fonte |
| CT-HOM-07 | O rodapé traz localização, contatos, canais de atendimento e acesso rápido. | Inspeção |
| CT-HOM-08 | Telefones e endereços são acionáveis no celular. | Teste em celular |
| CT-HOM-09 | O resumo de programação, quando exibido, mostra apenas o mês e o ano da campanha vigente. | Inspeção de conteúdo |
| CT-HOM-10 | Os textos estão revisados, sem erro de digitação, e com status registrado. | Revisão + checklist |
| CT-HOM-11 | A página carrega sem autenticação, por link direto. | Teste em janela anônima |
| CT-HOM-12 | Sem campanha publicada, a página exibe mensagem clara em vez de área vazia ou quebrada. | Teste com massa vazia |
| CT-HOM-13 | A navegação por teclado segue ordem lógica, com foco visível e atalho para o conteúdo principal. | Teclado |
| CT-HOM-14 | O texto pode ser ampliado até 200 por cento sem perda de conteúdo. | Teste de zoom |
| CT-HOM-15 | Não há rolagem horizontal em 320 px e as imagens têm texto alternativo. | Teste responsivo |
| CT-HOM-16 | O título da página é descritivo e distinto do título da página de campanha. | Inspeção |

## A.4 Página de campanha (CT-CAM)
Estes critérios cobrem o recorte da campanha de diabetes, a programação do mês, os canais e a marcação de conteúdo não validado.

| ID | Critério verificável | Como verificar |
| CT-CAM-01 | O título e o tema principal são a campanha de diabetes, com o nome oficial usado pela Secretaria. | Conferência com a fonte |
| CT-CAM-02 | Mês e ano da campanha aparecem em posição visível, junto ao título. | Inspeção |
| CT-CAM-03 | A programação lista apenas atividades do mês e ano da campanha em exibição. | Teste com dados de meses distintos |
| CT-CAM-04 | As atividades estão em ordem crescente de data e cada uma traz data, horário e local. | Inspeção de conteúdo |
| CT-CAM-05 | Sem atividade cadastrada, há mensagem clara de vazio, sem tabela ou área quebrada. | Teste com massa vazia |
| CT-CAM-06 | Público-alvo, locais e orientações de participação estão exibidos. | Inspeção |
| CT-CAM-07 | Os documentos necessários estão exibidos. | Inspeção |
| CT-CAM-08 | O canal oficial de contato está presente e é o mesmo da página inicial. | Comparação entre telas |
| CT-CAM-09 | O responsável pelo conteúdo e a data de atualização estão visíveis e preenchidos. | Inspeção |
| CT-CAM-10 | Conteúdo ainda não validado pela Secretaria aparece marcado como exemplo. | Inspeção |
| CT-CAM-11 | A página abre sem login, por link direto. | Teste em janela anônima |
| CT-CAM-12 | O filtro por mês e ano funciona e o título permanece coerente com o período exibido. | Teste funcional |
| CT-CAM-13 | Há caminho de retorno para a página inicial. | Teste de navegação |
| CT-CAM-14 | Ações e vacinação abertas ao cidadão aparecem quando houver dado disponível. | Inspeção com massa preenchida |
| CT-CAM-15 | Perguntas frequentes aparecem quando houver conteúdo cadastrado. | Inspeção com massa preenchida |
| CT-CAM-16 | Não há promessa de atendimento, diagnóstico ou orientação clínica no texto. | Revisão de texto |
| CT-CAM-17 | Contraste, teclado e uso em 320 px e 1440 px conforme WCAG 2.1 AA, sem rolagem horizontal. | Teste de acessibilidade e responsivo |
| CT-CAM-18 | Nenhum dado pessoal ou de usuário aparece na página pública. | Inspeção |

# B. Padrão de evidência
## B.1 Regras
- Toda evidência tem identificador, data, responsável e vínculo com um critério.
- O identificador segue o formato EV-E1-TELA-SEQ, em que TELA é LOG, HOM ou CAM.
- A evidência é anexada no mesmo dia da verificação, não depois.
- Evidência de comportamento exige vídeo de até 60 segundos; evidência de conteúdo exige captura datada.
- Evidência sem critério associado não é considerada no aceite.

## B.2 Índice de evidências
A tabela abaixo é preenchida durante a verificação e fecha o dossiê da entrega.

| ID | Critério | Tipo e data | Responsável e link | Resultado |
| EV-E1-LOG-01 | CT-LOG-01 | Captura, [DATA] | [NOME], [LINK] | C ou NC |
| EV-E1-HOM-01 | CT-HOM-01 | Captura, [DATA] | [NOME], [LINK] | C ou NC |
| EV-E1-CAM-01 | CT-CAM-01 | Captura, [DATA] | [NOME], [LINK] | C ou NC |

## B.3 Registro de execução
Cada rodada de verificação gera um registro com ambiente, versão testada e resultado consolidado.

| Campo | Conteúdo |
| Rodada | 1, 2 ou 3 |
| Data e hora | [DATA E HORA] |
| Ambiente | Demonstração, endereço [LINK], commit [HASH] |
| Dispositivo | Computador 1440 px e celular 320 px |
| Itens verificados | [NÚMERO] |
| Conformes | [NÚMERO] |
| Não conformes | [NÚMERO] com lista de identificadores |
| Assinatura | [NOME DO RESPONSÁVEL] |

# C. Roteiro de verificação com a coordenação
## C.1 Preparação
- Ambiente publicado e acessível por link, sem instalação.
- Massa de dados com dois meses de campanha, para provar o filtro por mês, e uma massa vazia para provar o estado de vazio.
- Anexos A e B impressos ou abertos em segunda tela, com os 48 critérios visíveis.
- Quadro de pendências atualizado, com responsável e prazo.

## C.2 Sequência da demonstração
1. Abrir a página inicial em janela anônima, sem login, em celular, e mostrar o destaque da campanha.
2. Seguir o destaque até a página de campanha e mostrar título, mês e ano.
3. Percorrer a programação do mês, conferindo ordem, data, horário e local.
4. Trocar o mês e provar que a programação acompanha o período.
5. Abrir a massa vazia e mostrar a mensagem de estado vazio.
6. Abrir a tela de login, demonstrar validações, erro de rede e recuperação de senha.
7. Repetir os itens de acessibilidade: teclado, foco visível, contraste e zoom em 200 por cento.
8. Repetir a sequência em computador, na mesma ordem, com o mesmo resultado.

## C.3 Encerramento
- Ler os itens não conformes em voz alta, com responsável e prazo de correção.
- Registrar em ata: itens aceitos, itens devolvidos e pendências institucionais mantidas.
- Confirmar a data da próxima verificação e o responsável por consolidar o índice de evidências.

# D. Mensagem de alinhamento para o squad
Texto pronto para enviar no canal do squad após a aprovação da coordenação.

Assunto: Entrega 1, critérios fechados e divisão de responsabilidade.
Time, a documentação da Entrega 1 está fechada em versão 1.0 e vai para a coordenação. Ela define o que será aceito nas três telas e como comprovamos cada item. Antes da reunião, preciso de três confirmações de cada um.
Primeiro, leia a lista de critérios da tela sob sua responsabilidade e diga se algum critério não é verificável na prática. Segundo, confirme o status dos textos que você revisou: rascunho, revisado ou validado pela Secretaria. Terceiro, anexe as evidências que já existem com o identificador do critério no nome do arquivo.
Prazo: [DATA], até o fim do dia. O que não chegar até lá entra como pendência na ata, com responsável e data.
Lembrete combinado: sem evidência, o item não é aceito, mesmo que a tela esteja pronta.

## Checklist rápido do squad
- Critérios da minha tela lidos e validados.
- Textos com status registrado.
- Evidências nomeadas com o identificador do critério.
- Pendências informadas com responsável e prazo.
- Presença confirmada na revisão cruzada de quinta.
