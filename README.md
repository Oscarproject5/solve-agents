# solve-agents

A curated, version-controlled **library of verified sources** on two complementary topics in
multi-agent / agentic LLM systems:

- **Problems** — production failures, orchestration bottlenecks, and architectural traps.
- **Solutions** — published & verified solutions to workflow / agent orchestration problems.

Each source is a Markdown **card** (metadata + faithful summary + key takeaways + the failure
modes / solution patterns it covers + a citation). The library was seeded with 30 verified
sources and is kept current by a **Claude Code Routine** — no local setup required.

## Layout

```
library/
  problems/<slug>.md     # Domain A: failures, bottlenecks & architectural traps
  solutions/<slug>.md    # Domain B: orchestration & workflow patterns
  _template.md           # the source-card template
  INDEX.md               # auto-generated index (by domain -> tag)
tools/                   # plain-stdlib helper scripts (NOT the Routines feature)
  build_index.py         # rebuild INDEX.md + the index block in this README
  validate.py            # schema / link validation (CI gate)
  ingest.py              # arXiv id / DOI / URL -> scaffold a card (optional deps)
  common.py  sources.yaml  requirements.txt
.claude/skills/library-sync/   # the /library-sync skill the Routine runs
CLAUDE.md                # repo conventions for any agent / Routine session
ROUTINE.md               # how to set up the Claude Code Routine that maintains this library
docs/CONTRIBUTING.md     # taxonomy, card schema, licensing policy
```

## Keeping the library current — a Claude Code Routine

This repo is designed to be maintained by a
**[Claude Code Routine](https://code.claude.com/docs/en/routines)** — a cloud automation with
**no install** that doesn't depend on your laptop being on. The routine runs the **`/library-sync`**
skill on a schedule to **grow** (find & add new verified sources) and **maintain** (re-check
links, attach full text where licensed, reindex) the library, then opens a PR.

See **[`ROUTINE.md`](ROUTINE.md)** for the ready-to-paste prompt and setup steps (create it at
**claude.ai/code/routines** or with **`/schedule`** in the CLI).

> **"routines" vs `tools/`:** *Routines* is the Anthropic cloud-automation feature that drives
> this repo. The `tools/` folder is just plain Python helper scripts the routine calls — they
> need **nothing installed** (`build_index.py` / `validate.py` are pure standard library).

## Tools (run anywhere, no install)

```bash
python3 tools/build_index.py     # rebuild library/INDEX.md + this README's index block
python3 tools/validate.py        # schema/structure checks; add --check-links to verify URLs
# optional (needs `pip install -r tools/requirements.txt` for network / full-text):
python3 tools/ingest.py --arxiv 2503.13657 --domain problems --tags taxonomy,verification
```

## A note on full text (`full_text_included`)

Cards default to verified summaries + links (`full_text_included: false`). Verbatim full text is
attached only where a source's license clearly permits, **and** only when the routine's
environment allows network egress to the source host. See
[`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) for the licensing policy.

## Index

<!-- INDEX:START -->

**30 sources** (Problems: 12 · Solutions: 18) — full list in [`library/INDEX.md`](library/INDEX.md).

### Problems — failures, bottlenecks & architectural traps (12)

- **[Towards a Science of AI Agent Reliability](library/problems/towards-a-science-of-ai-agent-reliability.md)** — Stephan Rabanser et al., 2026, _arXiv:2602.16666_ `reliability` `evaluation` `robustness` `safety` `metrics`
- **[A Survey on Evaluation of LLM-based Agents](library/problems/survey-on-evaluation-of-llm-based-agents.md)** — Asaf Yehudai et al., 2025, _arXiv:2503.16416_ `evaluation` `benchmarks` `survey` `reliability` `observability`
- **[AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenges](library/problems/ai-agents-vs-agentic-ai.md)** — Ranjan Sapkota et al., 2025, _arXiv:2505.10468_ `taxonomy` `architecture` `coordination` `challenges` `survey`
- **[Don't Build Multi-Agents: How to Build Reliable LLM Applications](library/problems/dont-build-multi-agents.md)** — Walden Yan, 2025, _Cognition AI (engineering blog)_ `architecture` `context-engineering` `coordination` `reliability` `anti-pattern`
- **[LLMs Get Lost In Multi-Turn Conversation](library/problems/llms-get-lost-in-multi-turn-conversation.md)** — Philippe Laban et al., 2025, _arXiv:2505.06120 (Microsoft Research & Salesforce Research)_ `multi-turn` `context` `reliability` `underspecification` `evaluation`
- **[Measuring Agents in Production](library/problems/measuring-agents-in-production.md)** — Melissa Z. Pan et al., 2025, _arXiv:2512.04123_ `reliability` `evaluation` `production` `empirical` `observability`
- **[Risk Analysis Techniques for Governed LLM-based Multi-Agent Systems](library/problems/risk-analysis-for-governed-multi-agent-systems.md)** — Alistair Reid et al., 2025, _arXiv:2508.05687_ `governance` `reliability` `coordination` `safety` `risk-analysis`
- **[Stay Focused: Problem Drift in Multi-Agent Debate](library/problems/problem-drift-in-multi-agent-debate.md)** — Jonas Becker et al., 2025, _arXiv:2502.19559 (University of Göttingen)_ `coordination` `multi-agent-debate` `orchestration` `reasoning` `evaluation`
- **[Why Do Multi-Agent LLM Systems Fail?](library/problems/why-do-multi-agent-llm-systems-fail.md)** — Mert Cemri et al., 2025, _arXiv:2503.13657; NeurIPS 2025 (Datasets & Benchmarks)_ `taxonomy` `coordination` `inter-agent-misalignment` `verification` `evaluation` `reliability`
- **[Large Language Models Cannot Self-Correct Reasoning Yet](library/problems/llms-cannot-self-correct-reasoning-yet.md)** — Jie Huang et al., 2024, _ICLR 2024; arXiv:2310.01798 (Google DeepMind)_ `verification` `self-correction` `reasoning` `reliability` `evaluation`
- **[Lost in the Middle: How Language Models Use Long Contexts](library/problems/lost-in-the-middle.md)** — Nelson F. Liu et al., 2024, _TACL 2024; arXiv:2307.03172_ `context` `memory` `architecture` `long-context` `retrieval`
- **[Towards Understanding Sycophancy in Language Models](library/problems/towards-understanding-sycophancy.md)** — Mrinank Sharma et al., 2024, _ICLR 2024; arXiv:2310.13548 (Anthropic)_ `inter-agent-misalignment` `alignment` `reliability` `feedback` `evaluation`

### Solutions — orchestration & workflow patterns (18)

- **[12-Factor Agents: Patterns of Reliable LLM Applications](library/solutions/twelve-factor-agents.md)** — Dexter Horthy, 2025, _HumanLayer (GitHub + AI Engineer World's Fair talk)_ `orchestration-patterns` `reliability` `context-engineering` `guardrails` `engineering`
- **[A Survey of Agent Interoperability Protocols: MCP, ACP, A2A, and ANP](library/solutions/survey-agent-interoperability-protocols.md)** — Abul Ehtesham et al., 2025, _arXiv:2505.02279_ `protocols` `interoperability` `survey` `standards` `coordination`
- **[Announcing the Agent2Agent Protocol (A2A)](library/solutions/agent2agent-protocol.md)** — Google et al., 2025, _Google Developers Blog; Linux Foundation A2A Project_ `protocols` `interoperability` `multi-agent` `standards` `coordination`
- **[CrewAI: Role-Based Agent Orchestration (Crews and Flows)](library/solutions/crewai-role-based-orchestration.md)** — João Moura, 2025, _CrewAI Inc. (open-source framework)_ `frameworks` `roles` `orchestration-patterns` `delegation` `production`
- **[How We Built Our Multi-Agent Research System](library/solutions/anthropic-multi-agent-research-system.md)** — Anthropic (Applied AI / Research Engineering), 2025, _Anthropic Engineering_ `orchestration-patterns` `orchestrator-worker` `production` `parallelization` `evaluation`
- **[LangGraph: Durable, Stateful Orchestration for Agents](library/solutions/langgraph-durable-orchestration.md)** — LangChain, 2025, _LangChain (open-source framework + docs)_ `frameworks` `durable-execution` `orchestration-patterns` `state` `human-in-the-loop`
- **[OpenAI Agents SDK & Swarm: Routines and Handoffs](library/solutions/openai-agents-sdk-swarm.md)** — OpenAI, 2025, _OpenAI (Agents SDK docs; Swarm reference)_ `frameworks` `routing` `handoffs` `orchestration-patterns` `guardrails`
- **[Building Effective Agents](library/solutions/building-effective-agents.md)** — Erik Schluntz et al., 2024, _Anthropic (engineering/research)_ `orchestration-patterns` `workflows` `routing` `evaluator-optimizer` `foundational`
- **[Cognitive Architectures for Language Agents (CoALA)](library/solutions/coala-cognitive-architectures.md)** — Theodore R. Sumers et al., 2024, _TMLR 2024; arXiv:2309.02427_ `memory-architecture` `planning` `framework` `agent-loop` `conceptual`
- **[Introducing the Model Context Protocol (MCP)](library/solutions/model-context-protocol.md)** — Anthropic, 2024, _Anthropic (open standard); modelcontextprotocol.io_ `protocols` `tool-orchestration` `interoperability` `standards` `integration`
- **[MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework](library/solutions/metagpt-sop-multi-agent.md)** — Sirui Hong et al., 2024, _ICLR 2024; arXiv:2308.00352_ `frameworks` `orchestration-patterns` `sop` `roles` `software-engineering`
- **[AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](library/solutions/autogen-multi-agent-conversation.md)** — Qingyun Wu et al., 2023, _arXiv:2308.08155 (Microsoft); COLM 2024_ `frameworks` `orchestration-patterns` `conversation` `tool-orchestration` `multi-agent`
- **[Generative Agents: Interactive Simulacra of Human Behavior](library/solutions/generative-agents-simulacra.md)** — Joon Sung Park et al., 2023, _UIST 2023; arXiv:2304.03442_ `memory-architecture` `planning` `reflection` `multi-agent` `foundational`
- **[Improving Factuality and Reasoning in Language Models through Multiagent Debate](library/solutions/multiagent-debate-factuality.md)** — Yilun Du et al., 2023, _arXiv:2305.14325; ICML 2024_ `multi-agent-debate` `verification` `ensemble` `reasoning` `orchestration-patterns`
- **[ReAct: Synergizing Reasoning and Acting in Language Models](library/solutions/react-reasoning-and-acting.md)** — Shunyu Yao et al., 2023, _ICLR 2023; arXiv:2210.03629_ `planning` `reasoning` `tool-orchestration` `agent-loop` `foundational`
- **[Reflexion: Language Agents with Verbal Reinforcement Learning](library/solutions/reflexion-verbal-reinforcement.md)** — Noah Shinn et al., 2023, _NeurIPS 2023; arXiv:2303.11366_ `self-reflection` `evaluator-optimizer` `memory-architecture` `planning` `agent-loop`
- **[Toolformer: Language Models Can Teach Themselves to Use Tools](library/solutions/toolformer.md)** — Timo Schick et al., 2023, _NeurIPS 2023; arXiv:2302.04761 (Meta AI)_ `tool-orchestration` `tool-use` `self-supervised` `grounding` `foundational`
- **[Tree of Thoughts: Deliberate Problem Solving with Large Language Models](library/solutions/tree-of-thoughts.md)** — Shunyu Yao et al., 2023, _NeurIPS 2023; arXiv:2305.10601_ `planning` `reasoning` `search` `deliberation` `agent-loop`

<!-- INDEX:END -->

## Contributing

See [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md) for the tag taxonomy, the card schema, and how
to add or refresh a source. Sources are committed only after their existence and bibliographic
details are verified (`verified: true`).
