# Validação Externa do IMGG 100 Pontos — skill para o Claude

Skill (e plugin) para o Claude que apoia **validadoras e validadores externos** do Modelo de Governança e Gestão Pública – **Gestaopublicagov.br** na validação das aplicações do **IMGG 100 Pontos**.

> **Aviso.** Esta é uma iniciativa independente, de uso voluntário. **Não é uma ferramenta oficial** do Ministério da Gestão e da Inovação em Serviços Públicos (MGI) nem da CGGCO/SEGES, e não substitui o Guia da Validação Externa. A decisão sobre cada requisito é sempre da validadora ou do validador, que responde pela validação perante a Rede Transferegov.br.

## O que a skill faz

O Claude faz o trabalho braçal; a decisão é de quem valida.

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

## Estrutura

```
.claude-plugin/
  plugin.json          manifesto do plugin
  marketplace.json     permite instalar pelo Claude Code
skills/validacao-externa-imgg/
  SKILL.md             instruções da skill (fluxo, roteiro, modelos de considerações)
  references/alineas.md  ficha de cada alínea (Critérios 1 a 7)
  scripts/triagem_evidencias.py  triagem automática de evidências (PDF, DOCX, XLSX)
```

## Instalação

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

O recurso de skills depende do plano e das permissões da sua conta ou organização.

## Como usar

Abra uma conversa nova e peça, por exemplo:

```
Vou fazer uma validação externa do IMGG 100 Pontos. Use a skill validacao-externa-imgg.
Aplicação em 2026 (ciclo 2025), 2ª aplicação, modo A pelo navegador.
```

Há dois modos de trabalho:

- **Modo A — pelo navegador.** O Claude trabalha direto no Gestaopublicagov.br usando a extensão **Claude in Chrome**. O login gov.br é sempre seu: o Claude nunca digita senha nem código de acesso. Precisa de uma conversa em que a extensão esteja ativa (app desktop ou claude.ai no Chrome).
- **Modo B — com arquivos.** Você cola as descrições e a sinalização do Comitê e anexa as evidências; o Claude analisa e você grava no sistema.

### Triagem automática de evidências

O script `triagem_evidencias.py` lista, por arquivo, os anos citados, marcas de autenticidade (assinatura eletrônica ou digital, SEI, Diário Oficial etc.) e alertas. É uma triagem, não um veredito: as datas e assinaturas devem ser conferidas lendo o documento.

```
python3 -I triagem_evidencias.py <pasta_com_evidencias> --ciclo 2025 --json saida.json
```

Requer `pdftotext` e `pdfinfo` (pacote poppler) e, para planilhas, `openpyxl`.

## Sigilo e LGPD

O Guia proíbe guardar ou divulgar informações e documentos do órgão validado e revelar qual órgão está ou esteve sob validação. A skill orienta o Claude a não publicar páginas com conteúdo da validação, não salvar nada sobre o órgão na memória, usar nomes neutros nos arquivos de trabalho e oferecer apagá-los ao final. Ainda assim, **siga as regras da sua organização** sobre o uso de ferramentas de IA com documentos de terceiros.

**Não abra issues nem pull requests com dados, documentos ou nomes de órgãos validados.**

## Contribuições

Sugestões de melhoria são bem-vindas por issue ou pull request, sempre sem dados de validações reais.

## Autoria e licença

Autoria: **Umbelino Neves**.

Licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br): você pode usar, compartilhar e adaptar, inclusive para fins comerciais, desde que cite a autoria e indique se fez alterações. Os guias e documentos oficiais citados pertencem aos seus autores.
