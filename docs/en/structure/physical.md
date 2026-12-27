---
title: "File structure"
description: "File structure"
---

# File structure

<GuideBox>

**Purpose.** Shows where the different kinds of instructions and supporting files are located in pstack 0.15.51.

**When to use.** When you want to find the source of a specific rule, modify your own copy of pstack, or check which files are registered as skills.

**In practice.** You can distinguish skills invoked by slash commands from playbooks, documentation, and Benny files, which the agent reads directly from their paths.

</GuideBox>

## Directory map

```text
pstack/
├── plugin.json
├── .cursor-plugin/
│   └── plugin.json
├── README.md
├── LICENSE
├── .gitignore
├── agents/
│   ├── poteto-agent.md
│   └── comment-sicko.md
├── assets/
│   └── logo.png
├── automations/
│   └── benny/
│       ├── README.md
│       ├── FOR_AGENTS.md
│       ├── skills/
│       │   ├── setup-benny/SKILL.md
│       │   ├── triage-issue-reports/
│       │   │   ├── SKILL.md
│       │   │   └── references/routing.example.md
│       │   └── reproduce-and-fix-issues/
│       │       ├── SKILL.md
│       │       └── references/
│       │           ├── control-adapter.md
│       │           ├── feature-map.example.md
│       │           └── verify-existing-fix.md
│       └── templates/
│           ├── configuration.example.yaml
│           ├── triage-automation-prompt.md
│           └── reproduce-automation-prompt.md
├── docs/
│   ├── guide/
│   │   ├── README.md
│   │   ├── 01-setup.md ... 10-recipes-and-pitfalls.md
│   │   └── images/                 (6 × .jpg)
│   └── harness/
│       └── claude-code.md
└── skills/
    ├── poteto-mode/
    │   ├── SKILL.md
    │   ├── worker.md
    │   ├── playbooks/              (22 × .md)
    │   ├── references/
    │   │   └── bugbot-triage.md
    │   └── scripts/
    │       ├── bootstrap.ts
    │       ├── package.json
    │       ├── bun.lock
    │       ├── watch-pr/
    │       └── worktree-audit.sh
    ├── principle-*/                (24)
    │   └── SKILL.md
    └── <tool skill>/               (35)
        ├── SKILL.md
        ├── references/             (selected skills)
        └── scripts/                (selected skills)
```

The local installed copy also contains an empty `.cache-complete` file, which marks the completion of caching and is not part of the plugin documentation.

## Root files

| Path | Contents |
|---|---|
| `plugin.json` | Plugin manifest: name `pstack`, version `0.15.51`, author Lauren Tan, MIT license. |
| `.cursor-plugin/plugin.json` | Cursor manifest. Points to `./skills/` as the skills directory and `./agents/` as the agents directory. `poteto-agent` compares the `version` field in this file when it finds several copies of pstack. |
| `README.md` | [Plugin description](/en/entry/readme): installation, usage, and catalogs of playbooks, skills, and principles. |
| `LICENSE` | MIT license. |
| `.gitignore` | Excludes `node_modules/`, `.DS_Store` files, and logs from Git. |
| `assets/logo.png` | Plugin logo. |

## Agents

| File | Contents |
|---|---|
| `agents/poteto-agent.md` | [Subagent that performs delegated work](/en/agents/poteto-agent). It reads the entire `poteto-mode` skill before starting. |
| `agents/comment-sicko.md` | [Subagent that reviews comments](/en/agents/comment-sicko). |

## Skills

The `skills/` directory contains 60 directories, each with a `SKILL.md` file:

- **`poteto-mode`**: the [main entry point](/en/entry/poteto-mode).
- **24 `principle-*` directories**: one principle each, for example [`principle-fix-root-causes`](/en/principles/fix-root-causes).
- **35 remaining directories**: tool skills, such as `how`, `architect`, `swarm`, and `tdd`.

Inside `skills/poteto-mode/`:

| Path | Contents |
|---|---|
| `SKILL.md` | Non-negotiable rules, principles index, autonomy rules, model selection, and list of playbooks. |
| `worker.md` | [Common rules](/en/agents/worker) passed to every agent that is started. |
| `playbooks/` | 22 playbooks, from `investigation.md` to `opening-a-pr.md`. They are not separate skills; `poteto-mode` opens them by path. |
| `references/bugbot-triage.md` | [Bugbot triage](/en/entry/bugbot-triage). |
| `scripts/bootstrap.ts`, `package.json`, `bun.lock` | Bootstrap script and script dependencies. |
| `scripts/watch-pr/` | TypeScript tool for watching PRs, with GitHub support, policies, and tests. |
| `scripts/worktree-audit.sh` | Script that audits worktrees. |

Other skills have additional files only in a few cases:

| Directory | Contents |
|---|---|
| `skills/create-verification-skill/references/feature-map-example/` | Example feature map: 3 files. |
| `skills/poteto-help/references/` | `prompting.md` and `recipes.md`. |
| `skills/show-me-your-work/references/` and `scripts/` | Decision log template `decision-log-template.tsv` and `log.sh` script. |
| `skills/statechart/references/` and `scripts/` | `render.md` and a tool that generates statecharts, with TLA+ and Lean support, totaling 496 files in the scripts directory including tests. |
| `skills/typescript-best-practices/references/` | `patterns.md`. |

## Documentation

- `docs/guide/README.md`: [official guide index](/en/guide/).
- `docs/guide/01-setup.md` through `docs/guide/10-recipes-and-pitfalls.md`: ten guide chapters.
- `docs/guide/images/`: six illustrations for chapters 2, 3, 4, 6, 7, and 10.
- `docs/harness/claude-code.md`: [equivalent tools and paths in Claude Code](/en/entry/claude-code).

## Automations

`automations/benny/` contains 12 files. [Benny](/en/benny/) is dormant until it is copied into a target repository. Its three `SKILL.md` files are outside the plugin's `skills/` directory, so they do not appear as slash commands. The automations read them directly from `.cursor/automations/benny/`.

## What is not in the package

`/deslop`, `control-ui`, and `control-cli` belong to the separate `cursor-team-kit` plugin. The `scripts/generate-pstack-harness-trees.mjs` script, which generates the Claude Code copy of pstack, is in the root of the `cursor/plugins` repository, outside the pstack directory itself.
