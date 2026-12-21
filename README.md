# dots-became-manus

Skill independente de pesquisa e execução universal (V3), inspirada em fluxos de trabalho de agentes como o Manus e no padrão de planejamento persistente do projeto [Planning with Files](https://github.com/OthmanAdi/planning-with-files).

A proposta é coordenar pesquisa, ferramentas, verificação de evidências, análise de dados e retomada de tarefas usando recursos já disponíveis no agente. O GitHub Codespaces é opcional: pode servir como ambiente remoto para código e arquivos quando houver acesso, necessidade e autorização.

> Projeto independente, sem afiliação oficial com Manus, OpenAI ou GitHub. A skill não reproduz a infraestrutura desses produtos nem concede credenciais ou acesso a ferramentas.

## Funcionalidades

- Planejamento por objetivo, critérios de aceitação e etapas verificáveis.
- Seleção dinâmica de ferramentas e skills especializadas, conforme a pesquisa.
- Coleta de fontes, recuperação por caminhos legítimos e auditoria de evidências.
- Processamento de dados, execução de scripts e validação de resultados.
- Memória de trabalho com `task_plan.md`, `findings.md` e `progress.md`.
- Retomada de tarefas e controle de custos e do desligamento de ambientes remotos.
- Modo rápido para questões simples, sem infraestrutura desnecessária.

## Instalação e uso

Use esta pasta em um ambiente que aceite skills no formato `SKILL.md`. Mantenha `scripts/verify_plan.py` junto à skill se o ambiente permitir executar scripts. A integração de Codespaces é opcional e exige acesso autorizado ao GitHub. A disponibilidade das ferramentas e de skills personalizadas pode variar entre produtos, planos e sessões.

Em um agente capaz de carregar o arquivo, solicite:

> Use a skill `dots-became-manus` para investigar este assunto, verificar as evidências, registrar o progresso e produzir uma conclusão fundamentada. Use serviços gratuitos ou já autorizados; não inicie infraestrutura remota sem autorização e limite de consumo.

## Estrutura

```text
dots-became-manus/
├── SKILL.md
├── agents/openai.yaml
└── scripts/verify_plan.py
```

O verificador opcional confere a estrutura de um plano concluído. Ele **não** audita a qualidade das evidências, não garante a execução de tarefas e não bloqueia o agente. O script utiliza Python 3 sem bibliotecas externas.

```bash
python3 scripts/verify_plan.py /caminho/task_plan.md
```

## Limitações

A skill instrui o agente; não concede ferramentas, navegação, terminal, acesso a dados, memória ou execução autônoma. Recursos indisponíveis devem ser registrados como lacunas, não presumidos. Os resultados dependem dos recursos do ambiente e das fontes obtidas. Não forneça senhas, tokens ou arquivos privados em mensagens ou repositórios públicos. Não deixe máquinas remotas ligadas sem necessidade.
