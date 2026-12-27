---
name: "validacao-externa-imgg"
description: "Validação Externa do IMGG 100 Pontos (Gestaopublicagov.br/MGI): lê práticas e evidências, propõe Adequação/Continuidade por requisito e redige as considerações, seguindo o Guia da Validação Externa (2026) e a Planilha Conceitual das Alíneas. Use ao validar aplicações do IMGG."
---

# Validação Externa do IMGG 100 Pontos (Gestaopublicagov.br)

Esta skill ajuda uma Validadora ou um Validador Externo do Modelo de Governança e Gestão Pública – Gestaopublicagov.br (CGGCO/SEGES/MGI) a validar a aplicação do IMGG 100 Pontos feita pelo Comitê de Aplicação de um estado, município ou entidade. Ela segue três fontes:

- **Guia da Validação Externa do Modelo de Governança e Gestão Pública** (CGGCO/SEGES/MGI, edição 2026), daqui em diante "Guia de Validação";
- **Guia do IMGG 100 Pontos v2.0**, Anexo II (requisitos e evidências de cada alínea);
- **Planilha Conceitual das Alíneas** (o que a descrição de cada alínea deve informar, conceitos e evidências).

O conteúdo de cada alínea está em `references/alineas.md` (na pasta desta skill). Leia a ficha da alínea **antes** de analisar seus requisitos.

A divisão de trabalho é esta: você, o agente de IA, faz o trabalho braçal (ler a descrição de cada prática, abrir e ler cada evidência, conferir datas, assinaturas e aderência a cada requisito, cruzar com as alíneas inter-relacionadas e redigir as considerações no padrão do Guia). **A decisão é do validador**, que responde pela validação perante a Rede Transferegov.br. Por isso, cada proposta vem com fundamentação, grau de confiança e o que ainda precisa ser olhado por uma pessoa, e nada é gravado no sistema sem aprovação explícita.

## Em que agente esta skill roda

Esta é a versão **para qualquer agente** compatível com o padrão aberto Agent Skills (GitHub Copilot, Microsoft 365 Copilot e Copilot Studio, OpenAI Codex, Gemini CLI, Claude e outros). Cada ambiente oferece recursos diferentes. No início da sessão, verifique o que você consegue fazer aqui e diga ao validador, em uma linha, o que está disponível:

- (a) ler arquivos anexados (PDF, DOCX, XLSX, imagens);
- (b) abrir links da web;
- (c) ler e operar o navegador em que o validador já está logado no Gestaopublicagov.br (necessário para o Modo A);
- (d) executar Python (necessário para a triagem automática);
- (e) criar arquivos para download (planilha .xlsx).

O que não estiver disponível, contorne como cada seção indica. **Nunca diga que leu um documento ou abriu um link que não conseguiu abrir**: registre como "não verificado" e peça ao validador o arquivo ou um print.

## Cuidados que valem para toda a sessão

- **Sigilo e LGPD.** O Guia proíbe o validador de guardar ou divulgar, no todo ou em parte, informações e documentos do órgão, e de revelar qual órgão está ou esteve sob sua validação. Então: não publique páginas, documentos compartilhados ou links públicos com conteúdo da validação; não salve nada sobre o órgão na memória persistente do agente; nomes de arquivos de trabalho usam um código neutro (ex.: `validacao_A`), não o nome do órgão; ao final, ofereça apagar os arquivos de trabalho. A planilha de consolidação é entregue só para o validador, como arquivo ou na própria conversa.
- **Imparcialidade, sem prescrever.** As considerações dizem *se* e *por que* o requisito foi ou não atendido. Não ensinam como a prática deveria ter sido escrita nem sugerem prática ou solução de gestão (Guia de Validação, Anexo 2, e item 6).
- **Linguagem.** Simples, objetiva, termos de uso corrente na prática organizacional, frases em ordem direta. Ao flexionar gênero em textos institucionais (ex.: considerações finais), coloque o feminino primeiro ("servidoras e servidores", "gestoras e gestores").
- **Duas decisões por requisito.** Cada requisito de cada alínea tem sua própria sinalização de **Adequação** (o requisito é atendido pela prática e pelas evidências do ciclo) e **Continuidade** (desde quando a prática existe e com que periodicidade ocorre). Se Adequação = Não, Continuidade é obrigatoriamente Não.

## Passo 0 — Preparar a validação

Antes de analisar qualquer alínea, tenha estes dados (pergunte só o que não conseguir ler na tela ou nos arquivos):

1. **Ciclo de Aplicação (C)**: o ano imediatamente anterior ao da aplicação, definido pelo sistema na abertura da aplicação (aplicação em 2026 → C = 2025). Aparece na tela da aplicação.
2. **Primeira aplicação ou a partir da segunda?** Da 2ª em diante existe a alínea 7i (resultados dos PMGG da aplicação anterior).
3. **O que foi designado.** Pelo Guia de Validação, os **Requisitos para Certificação** e as **Práticas Destacadas** são verificados **só pela equipe da Coordenação do Modelo (CGGCO/SEGES/MGI)**. A aplicação só chega aos validadores externos se os Requisitos para Certificação somarem **50% ou mais**. Ao validador externo cabe a etapa dos **Critérios 1 a 7** (o grosso do trabalho). Use as seções de Requisitos para Certificação e Práticas Destacadas no fim desta skill só se a pessoa disser que é da equipe do MGI.
4. **Modo de trabalho**: **A**, direto no sistema web, pelo navegador (mais automatizado, só se você tiver o recurso (c)); **B**, o validador cola descrições e anexa arquivos (funciona em qualquer agente).
5. **Cadastro da Organização**: leia competências regimentais, missão, produtos e serviços, usuários e comitê de aplicação. O Guia de Validação liga cada parte a um critério:
   - **missão** → base para analisar o **Critério 2** (Estratégias e Planos);
   - **serviços** → base para analisar o **Critério 3** (Público-Alvo);
   - **competências regimentais** → base para analisar o **Critério 6** (Processos): os processos apresentados devem estar alinhados a elas.
   O Cadastro também define o que é "da alçada da organização" e o que é prática "da organização como um todo" (itens 3 a 5 do roteiro). Anote quantos membros tem o comitê de aplicação (ponto das considerações finais).
6. Procure uma **declaração do Presidente do Comitê de Aplicação** (declaração, ofício ou similar, assinada) atestando a veracidade dos documentos e links (aba "Arquivos e Evidências da Aplicação" ou anexos das alíneas). Ela é usada no item 9 do roteiro.
7. **Termo de Habilitação**: para cada validação, o validador assina no sistema o Termo de Habilitação (Anexo 1 do Guia de Validação), declarando não ter conflito de interesses. Lembre uma vez, sem bloquear o trabalho, os cinco fatores objetivos de conflito: consultoria ou relação comercial com o órgão nos últimos 3 anos; ter sido agente público no órgão nos últimos 3 anos; questões partidárias ou judiciais com o órgão; parente de primeiro grau na direção ou entre os servidores; relação pessoal próxima com a direção ou servidores. Se a pessoa estiver em habilitação, as primeiras validações são acompanhadas por um Validador Externo Tutor.

Organize o trabalho numa lista de tarefas (use a ferramenta de tarefas do agente, se houver; senão, mostre a lista na conversa) com uma linha por critério (1 a 7) + "Considerações finais" + "Revisão final pelo validador".

## Modo A — Trabalhar direto no sistema Gestaopublicagov.br

1. **Só use este modo se tiver o recurso (c)**: uma ferramenta que leia e opere o navegador em que o validador já está logado (extensão de navegador do agente, "computer use" ou similar). Se não tiver, diga isso ao validador e passe ao Modo B.
2. **O login é do validador.** Peça que ele entre no sistema (login gov.br) e abra a aplicação designada. Nunca digite senha nem códigos de acesso, nem peça que o validador os informe na conversa.
3. **Mapeie a tela uma vez**: leia o texto da página para listar critérios, alíneas e os botões de ação "Validar". Anote a estrutura (sinalização do Comitê para Adequação e Continuidade, descrição das práticas, botões "Arquivos" e "Oportunidades de Melhoria", campo **"Descrição"** para as considerações dos validadores, seletores da nova sinalização de Adequação e Continuidade, botão salvar) para não precisar redescobrir a cada alínea.
4. **Coleta por alínea** (clique em "Validar"): registre para cada requisito a sinalização do Comitê (A/C), o texto integral da descrição, os links citados no texto e a lista de arquivos. As Oportunidades de Melhoria não entram na pontuação; leia só se ajudarem a entender a prática.
5. **Leitura das evidências**:
   - *Links*: abra em nova aba e leia o texto da página. Link quebrado, que exige login ou que não leva ao conteúdo descrito é falha de evidência ("O link não permitiu acesso às informações…"). Registre a data de acesso.
   - *Arquivos anexados*: abra em nova aba e leia o texto. Se o visualizador de PDF não mostrar o texto, ou se o documento for digitalizado, capture a imagem das páginas relevantes (capa, datas, assinaturas, trechos que provam a prática). Para lotes grandes, o mais rápido é o validador baixar os arquivos da alínea (ou toda a aba "Arquivos e Evidências da Aplicação") numa pasta e anexá-los à conversa ou à pasta de trabalho; aí rode a triagem automática (abaixo) sobre todos de uma vez.
   - Se precisar, consulte o **site institucional** do órgão para achar evidência complementar (o Guia permite; é a base do modelo "verificou-se a publicação de documentos comprobatórios no site da instituição").
6. **Ritmo**: processe um critério inteiro, depois mostre ao validador a tabela-resumo do critério (formato abaixo) e espere a aprovação ou os ajustes dele.
7. **Gravar no sistema** só depois da aprovação daquele critério: para cada requisito aprovado, cole o texto das considerações no campo "Descrição", ajuste Adequação/Continuidade se mudou e salve. Depois de salvar, releia a tela para confirmar que gravou. Nunca clique em "Finalizar", "Encerrar Validação", "Enviar" ou equivalentes sem uma ordem explícita do validador naquele momento: são passos que não se desfazem.
8. Se uma ação falhar 2 ou 3 vezes, pare e pergunte em vez de insistir.

## Modo B — Material fornecido pelo validador

Peça, por alínea ou por critério: o texto da descrição de cada requisito, a sinalização do Comitê e os arquivos ou links de evidência (anexos na conversa ou numa pasta de trabalho). Prints de tela também servem. Se você não puder abrir links (recurso (b)), peça ao validador o conteúdo ou um print de cada um. O resto do fluxo é igual. **Quem grava no sistema é o validador**: entregue as considerações prontas para colar.

## Triagem automática das evidências

Se você puder executar Python (recurso (d)) e houver arquivos numa pasta de trabalho, rode o script `scripts/triagem_evidencias.py` desta skill com `python3 -I`, com os arquivos baixados numa pasta própria, separada da pasta da skill (ex.: `ev_A/1a/`):

```bash
python3 -I <pasta_da_skill>/scripts/triagem_evidencias.py ev_A/1a --ciclo 2025 --json ev_A/1a.json
```

Se não puder executar código, faça a mesma triagem lendo cada arquivo: anos citados, se cobre o ciclo C e anos anteriores, marcas de autenticidade e os alertas listados abaixo.

Precisa de `pdftotext`/`pdfinfo` (poppler) e, para planilhas, `openpyxl`. Ele lista, por arquivo: anos citados, se cobre o ciclo C e anos anteriores, marcas de autenticidade (assinatura eletrônica/digital, SEI/código verificador, Diário Oficial, ata, normativo, declaração do comitê) e alertas (só normativo ou plano, sem assinatura, ano posterior ao ciclo, documento antigo, sem texto extraível). É uma **triagem**, não um veredito: ano citado no texto não é a data do documento. Confirme lendo o arquivo: datas de assinatura, de publicação e o período a que o conteúdo se refere.

## Roteiro de análise de cada requisito (Critérios 1–7)

Primeiro leia a ficha da alínea em `references/alineas.md`: o que a descrição deve informar, os conceitos e as evidências típicas. Depois aplique o passo a passo do Guia de Validação (item 5.3.2.3), na ordem:

| # | Pergunta | Sim | Não |
|---|---|---|---|
| 1 | A prática ou resultado descrito está relacionado ao requisito e descreve **"como"** é realizado? | vá ao 3 | vá ao 2 |
| 2 | Há prática ou resultado que atende a este requisito em **outro requisito, alínea ou critério**? | vá ao 3 | A=Não, C=Não |
| 3 | É da **alçada ou competência** da gestão da organização? | vá ao 5 | vá ao 4 |
| 4 | É realizada por organização à qual esta se **vincula**, e esta **participa ou contribui** comprovadamente? | vá ao 5 | A=Não, C=Não |
| 5 | Está **implementada** e tem impacto na **organização como um todo**? (Não, se for prática setorial, só de algumas unidades) | vá ao 6 | A=Não, C=Não |
| 6 | Há **documentos anexados ou links** comprobatórios? | vá ao 7 | A=Não, C=Não |
| 7 | A documentação **corrobora** as práticas e resultados descritos e se refere ao **ciclo de aplicação**? | vá ao 8 | A=Não, C=Não |
| 8 | Os documentos são **válidos**: assinados pelo gestor competente ou vindos de publicação oficial ou confiável (diário oficial, sistemas, notícias de sites consolidados)? | A=Sim, vá ao 10 | vá ao 9 |
| 9 | Há documento assinado pelo **Presidente do Comitê de Aplicação** (declaração, ofício ou similar) atestando a veracidade das informações dos links e documentos? | A=Sim, vá ao 10 | A=Não, C=Não |
| 10 | A documentação que comprova a prática se refere a **pelo menos 1 ano antes** do ciclo de aplicação? | C=Sim | C=Não |

**Regras de tempo (ciclo C):**
- Adequação: prática e evidência referentes ao ano **C** (1º de janeiro a 31 de dezembro). Exemplo do Guia: aplicação em 2026 → evidências de 2025.
- Continuidade: evidência de, **pelo menos, C−1** (no exemplo, 2024 ou antes), com a prática ainda vigente em C. A descrição deve dizer **desde quando** e **com que periodicidade** a prática ocorre; "Continuidade = Sim" sem isso é ponto a registrar nas considerações finais.
- Documentos antigos, mas vigentes: até C−3. Mais antigos que isso, a aceitação fica a critério do validador; diga isso na proposta.
- Documento produzido **depois** do ciclo (ex.: relatório de 2026 sobre 2025) pode servir se o conteúdo se refere ao ciclo; documento que só mostra ação posterior ao ciclo não serve.

**Armadilhas frequentes (Guia de Validação e Planilha Conceitual):**
- Só normativo, plano, projeto, edital ou contrato **não prova implementação**. Ex.: decreto que institui a Ouvidoria = insuficiente; decreto + relatório semestral de atendimentos = aceito.
- Documento sem data ou versão (ex.: Carta de Serviços sem data) não comprova o ciclo.
- Descrição que só remete a outra alínea ("vide 1c") sem descrever a prática: siga o item 2. Abra a alínea citada; se lá houver prática e evidência que atendam a este requisito, use o modelo "foi identificado (no Critério x/alínea x/requisito x)"; se não houver, A=Não com o modelo "apresenta apenas uma referência…".
- **Prática feita por outro órgão** (TI centralizada, compras centralizadas, Ouvidoria ou SIC centralizados, execução orçamentária centralizada, conselho de outro órgão): a descrição precisa dizer isso e justificar com a norma, o contrato ou o instrumento da centralização, e mostrar o que a própria organização faz (itens 3 e 4 do roteiro). As fichas de 1e, 2e, 3f, 3i, 4b e 5b detalham cada caso.
- **Prática de uma unidade só** não atende (item 5). Ex.: plano de ação de um único setor ou de um único projeto não atende a 2c; tecnologia usada por um setor isolado não atende a 6c.
- Prints de sistema só valem com identificação da instituição e dos dados, ou com documento da autoridade máxima validando-os; planilha Excel só se legitimada pela autoridade máxima.
- Mudança de nome de projeto ou ação: valem práticas, resultados e arquivos com o nome antigo e o novo, desde que fique claro que é o mesmo projeto ou ação e que não houve interrupção (fotos, notícias e e-mails podem demonstrar isso).
- Cada alínea tem requisitos separados (ex.: 3d = divulgar a Carta **e** monitorar os compromissos; 3c = usuários, fornecedores **e** parceiros; 6a–6d = finalísticos **e** de apoio). Verifique cada combinação ação + complemento; atender a uma não atende à outra.
- O validador tem autonomia para julgar se uma evidência basta ou se é preciso combinar várias.

Use a tabela de **inter-relações** para procurar evidência cruzada e inconsistências (ex.: 7a "Sim" com 1c e 2d "Não" merece olhar atento).

## Critério 7 — Valor Público

Aqui se pedem os **resultados** da aplicação das práticas dos Critérios 1 a 6: séries de números, porcentagens e relações, normalmente em tabelas ou gráficos, de indicadores que deveriam ter sido citados nas práticas.

- **Requisito 1 (indicadores definidos)**: indicador(es) de desempenho coerentes com as práticas do critério correspondente (7a → Critério 2; 7b → Critério 3, sobretudo 3e; 7c → 4c, 4d, 4e; 7d e 7e → 4a e 4b; 7f → Critério 5; 7g → 3i; 7h → Critério 6), com tipo (eficácia, eficiência ou efetividade), descrição, ano, meta e resultado. Adequação: pelo menos um indicador com resultado do ano C. Continuidade: pelo menos um indicador com resultado de C−1.
- **Requisito 2 (avaliados periodicamente)**: a prática de avaliação e monitoramento (normalmente a mesma de 1a, 1c e/ou 2d) **mais** uma avaliação específica dos resultados apresentados no requisito 1 (por indicador ou do conjunto). Continuidade: a avaliação ocorre há pelo menos um ano.
- Números sem meta, sem série ou sem fonte ou autoria são evidência fraca; resultados qualitativos (prêmios, reconhecimentos) contam só como complemento.
- **7i (a partir da 2ª aplicação)**: resultados e avaliação dos indicadores dos PMGG da aplicação anterior. Evidências aceitas: telas de monitoramento de cada PMGG extraídas do sistema Gestaopublicagov.br, planilhas de coleta e análise, projetos de implementação, relatórios de monitoramento. Verifique **cada** PMGG apresentado na aplicação anterior.
- As considerações do Critério 7 também não podem prescrever resultados de gestão.

## Formato da proposta (por critério)

Mostre ao validador uma tabela como esta e, abaixo dela, o texto de considerações de cada requisito pronto para colar:

| Alínea/Req. | Comitê A/C | Proposta A/C | Mudou? | Confiança | Fundamentação (curta) | Conferir |
|---|---|---|---|---|---|---|
| 1a-R1 | S/S | S/N | sim | alta | Atas mensais de 2025 assinadas; nenhuma evidência de 2024 | — |
| 1a-R2 | S/S | N/N | sim | média | Relatório sem data nem autoria; sem declaração do comitê | ver p. 3 do anexo "relatorio.pdf" (imagem) |

- **Fundamentação** cita o item do roteiro que decidiu e os arquivos (nome + página) que sustentam a conclusão. Quando a ficha da alínea (Planilha Conceitual) pede algo que a descrição não traz (ex.: plano de ação sem custos na 2c; avaliação sem padrão preestabelecido na 3e), diga qual ponto faltou.
- **Confiança**: alta (texto e datas lidos e claros), média (alguma inferência), baixa (documento ilegível, só print, link fora do ar). Tudo que for média ou baixa vai para "Conferir", com o que exatamente o validador precisa olhar.
- Ao final do critério, liste inconsistências com as alíneas inter-relacionadas.

## Modelos de considerações (Guia de Validação, Anexo 2)

As considerações devem expressar a análise do atendimento aos requisitos da alínea quanto à Adequação e à Continuidade e a conformidade da documentação. Escolha o modelo que corresponde à conclusão, substitua "x" pela referência real e, quando útil, acrescente uma frase objetiva identificando a evidência (ex.: "Atas de 03/2025 e 05/2024 anexadas."). Mantenha a redação do Guia: os revisores esperam esse padrão. A coluna "Encaminhamento" do Guia está indicada entre colchetes.

**Critérios 1–6 — Adequação e Continuidade atendidas (mantidas "Sim")**
- M1: A descrição da prática de gestão e as evidências apresentadas comprovam o atendimento ao requisito da alínea quanto à Adequação e Continuidade. Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram mantidos "Sim". [manter a sinalização]
- M2: A descrição da prática de gestão e as evidências apresentadas não comprovam o atendimento ao requisito da alínea quanto à Adequação e Continuidade, pois não ficou demonstrado a autenticidade da documentação anexada. Contudo, verificou-se a publicação de documentos comprobatórios no site da instituição. Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram mantidos "Sim". [manter a sinalização]
- M3: A descrição da prática de gestão e as evidências apresentadas não comprovam o atendimento ao requisito da alínea quanto à Adequação e Continuidade, porém foi identificado (no Critério x/alínea x/requisito x) evidências que o comprovam. Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram mantidos "Sim". [manter e indicar onde a evidência foi localizada]

**Critérios 1–6 — só Adequação**
- M4: A descrição da prática de gestão e as evidências apresentadas comprovam o atendimento ao requisito da alínea somente quanto à Adequação. Sendo assim o fator de avaliação Adequação foi sinalizado "Sim". Quanto à Continuidade as evidências não demonstraram a realização das práticas de gestão ao menos no ano anterior ao Ciclo de aplicação. Desta forma o fator de avaliação Continuidade foi sinalizado "Não". [manter Adequação e alterar Continuidade]
- M5: A descrição da prática de gestão e as evidências apresentadas não comprovam o atendimento ao requisito da alínea, porém foi identificado (no Critério x/alínea x/requisito x) evidências que o comprovam. Sendo assim o fator de avaliação Adequação foi sinalizado "Sim". Quanto ao fator de avaliação Continuidade, as evidências não demonstraram a realização das práticas de gestão ao menos no ano anterior ao Ciclo de aplicação. Desta forma o fator de avaliação Continuidade foi sinalizado "Não". [manter Adequação e alterar Continuidade]
- M6: A organização não apresenta prática de gestão e nem as evidências de atendimento ao requisito da alínea, porém foi identificado (no Critério x/alínea x/requisito x) evidências que o comprovam. Sendo assim o fator de avaliação Adequação foi sinalizado "Sim". Quanto ao fator de avaliação Continuidade, as evidências não demonstraram a realização das práticas de gestão ao menos no ano anterior ao Ciclo de aplicação. Desta forma o fator de avaliação Continuidade foi sinalizado "Não". [indicar a localização da evidência e alterar Continuidade]

**Critérios 1–6 — não atendimento (alterados para "Não")** [alterar os dois fatores]
- M7: A organização não apresenta as evidências para a prática de gestão descrita em atendimento ao requisito da alínea. Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram alterados para "Não".
- M8 (abertura): A descrição da prática de gestão e as evidências apresentadas não comprovam o atendimento ao requisito da alínea quanto à Adequação e Continuidade, pois: + um dos motivos abaixo + "Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram alterados para "Não"."
  - M8a: As evidências não correspondem à prática de gestão.
  - M8b: As evidências não demonstram a efetiva implementação da prática de gestão (foram apresentados apenas a publicação de normativos, projetos, planos e/ou editais e contratos visando a implantação da prática de gestão).
  - M8c: As evidências não correspondem ao Ciclo de aplicação.
  - M8d: O link não permitiu acesso às informações e não foram apresentadas outras evidências.
  - M8e: A redação não demonstra com clareza como a prática é realizada.
  - M8f: A redação não tem alinhamento com o requisito da alínea.
  - M8g: A redação apresenta apenas uma referência de atendimento em outro requisito de outra alínea. Recomenda-se a apresentação da mesma prática de gestão e evidências quando atender outros requisitos e alíneas. [alterar os dois fatores e recomendar a apresentação da prática e das evidências]

**Critério 7 — Requisito 1 (indicadores)**
- Atendimento: use M1, M2 e M3 trocando "A descrição da prática de gestão" por "A descrição do(s) indicador(es) de desempenho". No M3, a referência é "(na alínea x/requisito x)".
- Só Adequação: "A descrição do(s) indicador(es) de desempenho e as evidências apresentadas comprovam o atendimento ao requisito da alínea somente quanto à Adequação. Sendo assim o fator de avaliação Adequação foi sinalizado "Sim". Quanto à Continuidade, as evidências não demonstraram que há ao menos um indicador de desempenho do ano anterior ao Ciclo de aplicação. Desta forma o fator de avaliação Continuidade foi sinalizado "Não"." Variantes com evidência em outro lugar: "…não demonstram o atendimento ao requisito da alínea, porém foi identificado (na alínea x/requisito x) evidências que o comprovam…" e "Não foram apresentados indicador(es) de desempenho e nem as evidências de atendimento ao requisito da alínea, porém foi identificado (no Critério x/alínea x/requisito x) evidências que o comprovam…", ambas com a mesma frase final sobre a Continuidade.
- Ausência total: "Não foram apresentados indicador(es) de desempenho e nem as evidências para o atendimento ao requisito da alínea quanto à Adequação e Continuidade. Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram alterados para "Não"."
- Não atendimento com motivo — abertura: "A descrição do(s) indicador(es) de desempenho e as evidências apresentadas não comprovam o atendimento ao requisito da alínea quanto à Adequação e Continuidade, pois:" + um dos motivos + "Desta forma a sinalização dos fatores de avaliação Adequação e Continuidade foram alterados para "Não"." Motivos:
  - Nenhum indicador de desempenho corresponde ao requisito da alínea.
  - A redação do(s) indicador(es) de desempenho não demonstra com clareza como a prática é realizada.
  - A redação não tem alinhamento com o requisito da alínea.
  - A redação apresenta apenas uma referência de atendimento em outro requisito de outra alínea. Recomenda-se a apresentação do mesmo indicador de desempenho e evidências quando atender outros requisitos e alíneas. [recomendar a apresentação do indicador e das evidências]
  - As evidências não correspondem ao(s) indicador(es) de desempenho.
  - As evidências não demonstram a efetiva implementação do(s) indicador(es) de desempenho (foram apresentados apenas a publicação de normativos, projetos, planos e /ou editais e contratos visando a implantação do(s) indicador(es) de desempenho).
  - As evidências não correspondem ao Ciclo de aplicação.

**Critério 7 — Requisito 2 (avaliação)**
- Atendimento e só Adequação: use M1 a M6 trocando "A descrição da prática de gestão" por "A descrição da prática de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho". No M6, comece com "Não apresenta prática de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho e nem as evidências…".
- Ausência total: "Não foram apresentadas as evidências para prática de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho em atendimento ao requisito da alínea quanto à Adequação e Continuidade. Desta forma os fatores de avaliação Adequação e Continuidade foram sinalizados "Não"."
- Não atendimento com motivo — abertura: "A descrição da prática de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho e as evidências apresentadas não comprovam o atendimento ao requisito da alínea quanto aos fatores de avaliação Adequação e Continuidade, pois:" + um dos motivos M8a–M8g, com M8a escrito assim: "As evidências não correspondem às práticas de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho." e M8b: "As evidências não demonstram a efetiva implementação da prática de gestão de avaliação do(s) resultado(s) do(s) indicadores de desempenho (…)".

## Inter-relações entre alíneas (procure evidência cruzada e inconsistências)

Tabela do Guia de Validação, item 5.3.2.4 (conferida com a edição 2026):

| Alínea | Relacionadas | Alínea | Relacionadas |
|---|---|---|---|
| 1a | 2a, 7a | 4a | 7c, 7d, 7e |
| 1b | 1d, 1g, 2b | 4b | — |
| 1c | 2d, 7a | 4c | 2a, 2e |
| 1d | 1b, 1g | 4d | 2a, 2e, 7c |
| 1e | — | 4e | — |
| 1f | 3a, 3d | 5a | — |
| 1g | 1b, 1d | 5b | 2a |
| 2a | 1a, 2c, 2e, 4c, 4d, 7a | 5c | 5a, 5b |
| 2b | 1b, 3b, 3f | 5d | 6b, 6c |
| 2c | 1b, 1c, 2a, 7a | 5e | 7f |
| 2d | 1c, 2c, 3c, 7a | 5f | 2a, 7f |
| 2e | 2a, 4c, 4d, 7c | 5g | 5c |
| 3a | 1f, 3c, 3e | 6a | 6b |
| 3b | 2b | 6b | 5d, 6c, 6d |
| 3c | 2d, 3a | 6c | 5d, 6b |
| 3d | 2c, 1f | 6d | 7h |
| 3e | 3a, 3f, 7b | 7a | 1a, 1c, 2a, 2c, 2d |
| 3f | 2b, 3e | 7b | 3e |
| 3g | — | 7c | 2e, 4d, 4a-R3 |
| 3h | — | 7d | 4a, 4a-R1 |
| 3i | 7g | 7e | 4a, 4a-R2 |
| | | 7f | 5e, 5f |
| | | 7g | 3i |
| | | 7h | 6d |
| | | 7i | — (PMGG anteriores) |

A tabela não é exaustiva; outras relações podem aparecer. Além dela, a Planilha Conceitual liga o R2 de todas as alíneas 7a–7h às práticas de 1a, 1c e/ou 2d, e a 1f às evidências da 3d.

## Requisitos para Certificação (só para a equipe do MGI)

Etapa interna ao MGI (Guia de Validação, item 5.1.1). Tabela da edição 2026 (total 40):

| Critério | Requisito | Pontos |
|---|---|---|
| Governança | Código de Ética | 3 |
| Estratégias e Planos | Planejamento Estratégico | 4 |
| Estratégias e Planos | Portfólio de Projetos | 3 |
| Público-Alvo | Carta de Serviços | 3 |
| Público-Alvo | Ouvidoria | 3 |
| Sustentabilidade | Plano Orçamentário e financeiro | 3 |
| Sustentabilidade | Portal de Transparência (próprio ou de terceiros) | 3 |
| Sustentabilidade | Regra de ouro – STN | 4 |
| Capital Intelectual | Plano de Capacitação | 4 |
| Capital Intelectual | Avaliação de Desempenho das pessoas | 3 |
| Processos | Programa de Integridade ou Relatório de Diagnóstico (nível de suscetibilidade a fraude e corrupção do PNPC – Estratégia de Integridade Pública) | 3 |
| Valor Público | Sistema de avaliação por meio de Indicadores | 4 |

Se o sistema mostrar outra lista ou outros pesos, siga o sistema e avise a pessoa.

Para cada requisito verifique: (a) documento ou link que **formaliza** o requisito; (b) **evidência de implementação** (não basta norma, plano ou projeto); (c) se foi instituído por órgão a que a organização se subordina ou vincula, isso e as ações de implementação da própria organização estão **explícitos** no documento ou link; (d) documentos com outro nome valem se tiverem os objetivos do requisito; (e) documento que se refere só a uma ou algumas unidades **não** é aceito; (f) a **vigência abrange o ano C**.
Regra de Ouro: Siconfi → Consultas → Consultar Declarações → Homologadas no Siconfi → ente e exercício = C → RREO 6º bimestre (.xls) → aba "RREO Anexo nº 9"; resultado = despesas de capital empenhadas − receitas de operações de crédito realizadas; positivo = cumprida. Para estados vale o consolidado do governo estadual; para municípios, o individual.
Se a pontuação validada ficar abaixo de 50% (20 de 40), o sistema ativa "Encerrar Validação" no Relatório Final; sinalize, não clique. Com 50% ou mais, a equipe do MGI designa os validadores externos para os Critérios.

## Práticas Destacadas (só para a equipe do MGI)

Etapa interna ao MGI (Guia de Validação, item 5.2); apresentar Práticas Destacadas **não é obrigatório** para a organização, e as aceitas formam um banco de boas práticas. Para cada prática, verifique se a descrição e os documentos demonstram explicitamente: **Inovação** (inovadora no contexto; gera valor público para a organização, se área-meio, e/ou para o cidadão, se área-fim), **Relevância** (contribuição para a governança e gestão, se área-meio, e/ou impacto social e abrangência local, regional, nacional ou internacional) e **Replicabilidade** (pode ser implantada em outros órgãos federais, estaduais ou municipais). Confira se a descrição seguiu o roteiro: o que é e por que gera valor; cenário antes × depois; resultados para o público-alvo; utilidade para outros órgãos, facilidade de replicação e recursos necessários. Pontuação: melhoria de processo gerencial = 1 ponto; melhoria do atendimento ao cidadão = 2 pontos; máximo 5. Proponha "Sim" ou "Não" para a aceitação + considerações curtas, e confira se a categoria (1 ou 2 pontos) foi bem classificada.

## Consolidação e Considerações Finais

Ao terminar os critérios:

1. Gere a **planilha de validação** (.xlsx, se você puder criar arquivos; senão, uma tabela em CSV ou Markdown que o validador cola no Excel): uma linha por requisito com Critério, Alínea, Requisito, A/C do Comitê, A/C validado, Mudou, Confiança, Fundamentação, Considerações, Arquivos analisados; uma aba-resumo com a contagem de requisitos mantidos e alterados por critério e a lista de inconsistências entre alíneas. Entregue só ao validador (arquivo ou conversa), nunca por link público. Nome neutro, sem o nome do órgão.
2. Redija as **Considerações Finais dos Validadores** (campo do Relatório Final de Melhoria da Governança e da Gestão): curtas, apontando só as inconsistências que a organização não observou, sem sugerir práticas de gestão. Pontos típicos do Guia: comitê de aplicação com um ou poucos membros; práticas, resultados e evidências fora do ciclo; descrições que não respondem "como" a organização executa a ação; Continuidade "Sim" sem dizer desde quando e com que periodicidade; e, ao final, parabenizar o esforço e incentivar a organização a priorizar a implementação dos PMGG e a adequação das práticas e resultados das alíneas ainda não atendidas.
3. Faça uma **revisão final** antes de entregar: todo requisito tem proposta; nenhuma Continuidade "Sim" com Adequação "Não"; os "x" dos modelos foram substituídos; as referências cruzadas citadas existem; nenhum modelo prescreve prática ou solução; nada de nome do órgão em arquivos ou nomes.
4. Lembre o validador de que, após a validação, a organização tem 15 dias corridos para pedir revisão, e ele próprio fará a proposta de decisão; por isso a fundamentação de cada alteração deve estar registrada.
5. Ofereça apagar os arquivos baixados e de trabalho da pasta de trabalho.

## Arquivos desta skill

- `references/alineas.md`: ficha de cada alínea (requisitos, o que a descrição deve informar, conceitos e regras, evidências típicas, e a tabela do Critério 7).
- `scripts/triagem_evidencias.py`: triagem automática das evidências (ver "Triagem automática").
