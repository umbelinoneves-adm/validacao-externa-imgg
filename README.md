# Validação Externa do IMGG 100 Pontos — skill para agentes de IA

Skill para agentes de IA (Claude, Microsoft 365 Copilot, Copilot Studio, GitHub Copilot, OpenAI Codex, Gemini CLI e outros compatíveis com o padrão aberto Agent Skills) que apoia **validadoras e validadores externos** do Modelo de Governança e Gestão Pública – **Gestaopublicagov.br** na validação das aplicações do **IMGG 100 Pontos**.

> **Aviso.** Esta é uma iniciativa independente, de uso voluntário. **Não é uma ferramenta oficial** do Ministério da Gestão e da Inovação em Serviços Públicos (MGI) nem da CGGCO/SEGES, e não substitui o Guia da Validação Externa. A decisão sobre cada requisito é sempre da validadora ou do validador, que responde pela validação perante a Rede Transferegov.br.

## O que a skill faz

O agente de IA faz o trabalho braçal; a decisão é de quem valida.

- Lê a descrição de cada prática e a sinalização do Comitê de Aplicação.
- Abre e lê cada evidência (links e anexos) e confere datas, assinaturas e o ciclo de aplicação.
- Aplica, a cada requisito, o roteiro de 10 perguntas do Guia de Validação (item 5.3.2.3).
- Cruza as alíneas inter-relacionadas e aponta inconsistências.
- Propõe Adequação e Continuidade por requisito, com fundamentação, grau de confiança e o que ainda precisa ser conferido por uma pessoa.
- Redige as considerações com os modelos do Anexo 2 do Guia, prontas para colar.
- Ao final, gera a planilha de consolidação e um rascunho das considerações finais.

Nada é gravado no sistema sem aprovação explícita, critério por critério. Passos que não se desfazem ("Finalizar", "Encerrar Validação", "Enviar") só acontecem com ordem expressa.

## Fontes

- Guia da Validação Externa do Modelo de Governança e Gestão Pública (CGGCO/SEGES/MGI, edição 2026);
- Guia do IMGG 100 Pontos v2.0, Anexo II (requisitos e evidências de cada alínea);
- Planilha Conceitual das Alíneas.

Confira sempre as versões vigentes desses documentos: se o sistema ou o Guia mudarem, eles prevalecem sobre a skill.

## Duas versões

| Pasta | Para quem | Diferença |
|---|---|---|
| `skills/validacao-externa-imgg/` | **Claude** (Claude Code, app desktop, claude.ai) | Inclui o modo A pelo navegador com a extensão Claude in Chrome e usa recursos próprios do Claude |
| `agentes/validacao-externa-imgg/` | **Qualquer agente** compatível com o padrão aberto Agent Skills: Microsoft 365 Copilot, Copilot Studio, GitHub Copilot, OpenAI Codex, Gemini CLI e outros | Mesmo conteúdo, sem nomes de ferramentas do Claude. O agente verifica o que consegue fazer no ambiente (ler anexos, abrir links, operar o navegador, rodar Python, gerar planilha) e se adapta; sem navegador, trabalha no modo B |

As fichas das alíneas (`references/alineas.md`) e o script de triagem são idênticos nas duas versões.

## Estrutura

```
.claude-plugin/
  plugin.json          manifesto do plugin (Claude Code)
  marketplace.json     permite instalar pelo Claude Code
skills/validacao-externa-imgg/     versão Claude
agentes/validacao-externa-imgg/    versão para qualquer agente
  SKILL.md                         instruções da skill (fluxo, roteiro, modelos de considerações)
  references/alineas.md            ficha de cada alínea (Critérios 1 a 7)
  scripts/triagem_evidencias.py    triagem automática de evidências (PDF, DOCX, XLSX)
dist/validacao-externa-imgg-agentes.zip  pacote para o Copilot (SKILL.md na raiz)
empacotar.sh                       gera o pacote de dist/
```

## Instalação

Os recursos de skills mudam rápido e dependem do plano, da licença e das permissões da sua organização. Confira sempre a documentação de cada ferramenta.

### Claude Code

```
/plugin marketplace add umbelinoneves-adm/validacao-externa-imgg
```

```
/plugin install validacao-externa-imgg@imgg-validacao
```

### Claude (app desktop ou claude.ai)

1. Baixe este repositório (botão **Code › Download ZIP**) e extraia.
2. Compacte em `.zip` só a pasta `skills/validacao-externa-imgg`.
3. No Claude, abra as configurações, vá à área de **Skills** e envie o `.zip`.

### Microsoft 365 Copilot (Cowork) e Copilot Studio

1. Baixe o pacote pronto [validacao-externa-imgg-agentes.zip](https://github.com/umbelinoneves-adm/validacao-externa-imgg/raw/main/dist/validacao-externa-imgg-agentes.zip). Ele já vem com o `SKILL.md` na raiz, como o Copilot exige.
2. **Microsoft 365 Copilot (Cowork):** envie o `.zip` como skill personalizada. O Cowork exige licença do Microsoft 365 Copilot e precisa ser habilitado pelo administrador da organização.
3. **Copilot Studio:** abra o agente e adicione o `.zip` na área de skills. No Copilot Studio, a skill fica ligada a esse agente.

Se o ambiente do Copilot não executar Python, a skill faz a triagem das evidências lendo os arquivos, sem o script.

### GitHub Copilot (VS Code)

Copie a pasta `agentes/validacao-externa-imgg` para `.github/skills/` do seu projeto ou para `~/.copilot/skills/` (pessoal).

### OpenAI Codex

Copie a pasta `agentes/validacao-externa-imgg` para `~/.agents/skills/` (pessoal) ou para `.agents/skills/` de um repositório.

### Gemini CLI

Copie a pasta `agentes/validacao-externa-imgg` para `~/.gemini/skills/` (pessoal) ou para `.gemini/skills/` do projeto. Confira com `/skills list`.

### Outros agentes

Qualquer agente compatível com o padrão Agent Skills ([agentskills.io](https://agentskills.io)) pode usar a pasta `agentes/validacao-externa-imgg`: veja na documentação dele onde ficam as skills.

## Como usar

Abra uma conversa nova e peça, por exemplo:

```
Vou fazer uma validação externa do IMGG 100 Pontos. Use a skill validacao-externa-imgg.
Aplicação em 2026 (ciclo 2025), 2ª aplicação, modo A pelo navegador.
```

Há dois modos de trabalho:

- **Modo A — pelo navegador.** O agente trabalha direto no Gestaopublicagov.br, no navegador em que você já está logado. No Claude, isso usa a extensão **Claude in Chrome**; em outros agentes, só funciona se ele tiver uma ferramenta equivalente de controle do navegador. O login gov.br é sempre seu: o agente nunca digita senha nem código de acesso.
- **Modo B — com arquivos.** Você cola as descrições e a sinalização do Comitê e anexa as evidências; o agente analisa e você grava no sistema. Funciona em qualquer agente.

### Triagem automática de evidências

O script `triagem_evidencias.py` lista, por arquivo, os anos citados, marcas de autenticidade (assinatura eletrônica ou digital, SEI, Diário Oficial etc.) e alertas. É uma triagem, não um veredito: as datas e assinaturas devem ser conferidas lendo o documento.

```
python3 -I triagem_evidencias.py <pasta_com_evidencias> --ciclo 2025 --json saida.json
```

Requer `pdftotext` e `pdfinfo` (pacote poppler) e, para planilhas, `openpyxl`.

## Sigilo e LGPD

O Guia proíbe guardar ou divulgar informações e documentos do órgão validado e revelar qual órgão está ou esteve sob validação. A skill orienta o agente a não publicar páginas com conteúdo da validação, não salvar nada sobre o órgão na memória, usar nomes neutros nos arquivos de trabalho e oferecer apagá-los ao final. Ainda assim, **siga as regras da sua organização** sobre o uso de ferramentas de IA com documentos de terceiros.

**Não abra issues nem pull requests com dados, documentos ou nomes de órgãos validados.**

## Contribuições

Sugestões de melhoria são bem-vindas por issue ou pull request, sempre sem dados de validações reais. Ao alterar `references/alineas.md` ou o script de triagem, altere as duas pastas (`skills/` e `agentes/`). Depois de mudar a pasta `agentes/`, rode `./empacotar.sh` para atualizar o `.zip` em `dist/`.

## Autoria e licença

Autoria: **Umbelino Neves**.

Licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br): você pode usar, compartilhar e adaptar, inclusive para fins comerciais, desde que cite a autoria e indique se fez alterações. Os guias e documentos oficiais citados pertencem aos seus autores.
