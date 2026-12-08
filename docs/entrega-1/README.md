# Entrega 1 — Pacote de documentação

Pacote de documentação da primeira entrega do projeto **Agenda Saúde Digital Tacaratu** (Compet Superior · Edital FACEPE nº 14/2026), produzido pelo **Squad Documentação**.

## O que é a Entrega 1

Três telas navegáveis, em celular e em computador:

1. **Login** — acesso de usuários cadastrados, com mensagens claras de erro e recuperação de senha.
2. **Página inicial** — pública, com destaque para a campanha de hipertensão e diabetes e canais oficiais.
3. **Página de campanha** — pública, com o mês e o ano da campanha e a programação do mês.

O aceite depende de três coisas ao mesmo tempo: a tela funciona, o texto está revisado e a evidência está registrada.

## As duas peças

| Peça | Para quem | O que resolve |
| --- | --- | --- |
| **Dossiê de Documentação da Entrega 1** | Coordenação e docência | Contrato de aceite: apresentação da documentação, problemática, objetivo, escopo, requisitos, critérios, evidências e pendências |
| **Anexos Operacionais da Entrega 1** | Squad e coordenação | Instrumento de verificação: 49 critérios por tela, padrão de evidência, roteiro de demonstração e mensagem de alinhamento |

## Documentos publicados

- Dossiê: https://docs.google.com/document/d/1cXUaaYKyKb1oVaNk81rN5t10J8S-ku31HZBtJgsFhc4/edit
- Anexos: https://docs.google.com/document/d/10rnBtGUEAInmQbEv5kZnUVoSuQw1F0p2D9ugYEnYf4E/edit

## Fonte versionada

Os arquivos `.md` desta pasta são a fonte dos documentos acima:

- `dossie-entrega-1.md`
- `anexos-operacionais-entrega-1.md`
- `apresentacao-documento.md` — texto de abertura do documento (versão completa, versão curta para o template, correção do parágrafo do template e notas de condução)

As tabelas aparecem como linhas iniciadas por `|` no markdown; na publicação elas viram tabelas reais do Google Docs.

Regra de trabalho: **o documento publicado é cópia da fonte versionada**. Ajuste primeiro o markdown, depois publique. Assim toda mudança tem histórico e revisão, como combinado na reunião de 24/11/2026.

## Como republicar

O conector do Google Docs insere texto puro, sem interpretar markdown. O script `montar_documento.py` calcula os índices exatos de cada parágrafo para que títulos e listas recebam estilo de verdade.

```bash
# 1. corpo do documento, com os marcadores de tabela (@@TBX)
python3 montar_documento.py dossie-entrega-1.md corpo

# 2. títulos, em lotes de até 11 requests
python3 montar_documento.py dossie-entrega-1.md titulos 0 11
python3 montar_documento.py dossie-entrega-1.md titulos 11 22

# 3. listas com marcadores
python3 montar_documento.py dossie-entrega-1.md bullets
```

Depois do corpo inserido e dos títulos aplicados:

1. localizar cada `@@TBX` com a busca do conector (ela devolve o índice exato);
2. criar as tabelas **da última para a primeira**, usando o índice de cada marcador;
3. apagar os marcadores com substituição de texto.

Ordem importa: inserir tabela desloca o texto seguinte, então a criação de baixo para cima mantém os índices válidos.

## O que ainda depende de decisão

- Data da reunião e prazo da versão 1.1 — os campos `[DATA]` estão marcados no texto.
- Divisão das três telas entre os integrantes do squad (seção 12.1 do dossiê).
- Confirmação da numeração oficial das telas (pendência P-01), que atualiza a coluna Tela dos quadros 1 e 3.
