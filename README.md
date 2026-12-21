# dots-became-manus

An independent universal research and execution skill (V3), inspired by agent workflows such as Manus and the persistent planning pattern of [Planning with Files](https://github.com/OthmanAdi/planning-with-files).

It coordinates research, tools, evidence verification, data analysis and task resumption using the resources already available to an agent. GitHub Codespaces is optional: it can provide a remote environment for code and files when access, need and authorization are established.

> Independent project, not affiliated with Manus, OpenAI or GitHub. This skill does not reproduce their infrastructure or provide credentials or tool access.

## Features

- Goal-driven planning with observable acceptance criteria and verifiable steps.
- Dynamic selection of specialized tools and skills according to the research question.
- Source collection, legitimate fallback routes and evidence auditing.
- Data processing, script execution and result validation.
- Working memory through `task_plan.md`, `findings.md` and `progress.md`.
- Task resumption, cost controls and confirmed shutdown of remote environments.
- Quick mode for simple questions, without unnecessary infrastructure.

## Installation and use

Place this directory in an environment supporting skills in the `SKILL.md` format. Keep `scripts/verify_plan.py` alongside the skill if the environment allows script execution. Codespaces integration is optional and requires authorized GitHub access. Available tools and support for custom skills vary by product, plan and session.

Ask an agent capable of loading the file:

> Use the `dots-became-manus` skill to investigate this topic, verify evidence, record progress and produce a supported conclusion. Use free or already authorized services; do not start remote infrastructure without authorization and a consumption limit.

## Structure

```text
dots-became-manus/
├── SKILL.md
├── agents/openai.yaml
└── scripts/verify_plan.py
```

The optional verifier checks the structure of a completed plan. It **does not** audit evidence quality, guarantee execution or block the agent. The script requires Python 3 and no external dependencies.

```bash
python3 scripts/verify_plan.py /path/to/task_plan.md
```

The verifier accepts English and legacy Portuguese plan headings and evidence labels.

## Limitations

This skill instructs an agent; it does not grant tools, browsing, terminal access, data access, memory or autonomous execution. Record unavailable capabilities as gaps rather than assuming they exist. Results depend on the environment's resources and the sources obtained. Do not provide passwords, tokens or private files in messages or public repositories. Do not leave remote machines running unnecessarily.

## License

MIT. See [LICENSE](LICENSE).
