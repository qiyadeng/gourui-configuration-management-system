[中文](./README.md) | [English](./README.en.md)

# GOURAY Configuration Management System

Also presented in Chinese as `构瑞构型管理系统` or `构瑞配置管理系统`.

A workflow-driven configuration and change management platform for aviation and complex engineering programs.

## Overall Architecture

![Overall Architecture](./docs/images/architecture_diagram_en.png)

## Overview

In aviation and complex engineering programs, the real challenge is rarely the absence of tools. The harder problem is keeping requirements, issues, changes, baselines, controlled materials, and delivery status consistent over time, across teams, and through long-running development cycles. GOURAY Configuration Management System is designed around that problem.

It uses project management and process control as the backbone, bringing requirements, issues, change requests, development activities, controlled materials, and repository governance into one governed flow. The goal is not just to digitize forms, but to make technical status understandable, change actions bounded, responsibilities visible, and results traceable.

Compared with heavyweight enterprise platforms that are expensive to license and difficult to roll out broadly, GOURAY is designed to be lightweight and practical. It can be introduced into real working environments without forcing teams to rebuild all existing practices around the system. It has already been proven in teams with more than 500 collaborators, while still remaining usable for groups of 20 people or even smaller project teams.

The system can be fully deployed in a domestic technology stack and used together with localized software environments. It can also integrate with existing industry software already in use, balancing localization requirements with continuity of established toolchains.

## What It Helps Control

Many organizations do have processes for requirements, issues, and changes, but those processes are often scattered across spreadsheets, emails, offline approvals, and disconnected repositories. Over time, that leads to familiar problems: a requirement changes but related materials are not updated in sync, repository boundaries become unclear, a change record exists but is not truly tied to versions or deliveries, and when audit or review time comes, the evidence is fragmented.

GOURAY is built to bring those activities back into a governed structure. It helps teams answer the practical questions that matter in configuration management: what can change, who is allowed to change it, why it changed, what it affects, and whether the result has actually entered a controlled state.

## Core Capabilities

### Workflow-Driven Control

GOURAY does not simply turn requirements and changes into online forms. It places them inside a unified process model, so requirement review, issue handling, change approval, and controlled release all run under clear workflow rules. That gives managers visibility, gives engineers clarity, and gives configuration and quality personnel defined checkpoints.

![Workflow Overview](./docs/images/screenshots/workflow-overview.png)

### Tiered Repository Governance

One common source of disorder is not the lack of repositories, but the lack of separation between development-state content and controlled-state content. GOURAY supports tiered governance for development repositories and controlled repositories, helping organizations separate iterative engineering work from formally controlled deliverables.

### Requirements and Change Control

In aviation and complex equipment development, change itself is not the problem; unmanaged change is. GOURAY supports the full lifecycle from submission and review to change execution and closure, with different control paths for different levels and types of changes.

For controlled materials, changes must first pass through formal approval. Only after approval can authorized personnel carry out the corresponding modification, and the resulting action remains linked to the originating workflow so the full chain of responsibility and process history is preserved.

![Requirement Change Control](./docs/images/screenshots/requirement-change-control.png)

The same logic applies to controlled repositories. Content is not changed simply because someone has access; it is changed only when the workflow explicitly permits it. This keeps the controlled repository governed, reviewable, and auditable.

![Controlled Repository Change Control](./docs/images/screenshots/repository-change-control.png)

### PR / CR Closed-Loop Handling

Most engineering teams are familiar with PR / CR style workflows. The real question is whether those workflows actually close the loop. GOURAY supports the full path from submission, analysis, and approval to execution, verification, and closure, while preserving state changes, ownership, and process records along the way. That means a PR or CR is no longer just “handled” or “unhandled”; it remains tied to actual outcomes, versions, controlled materials, and delivery results.

![Create CR Example](./docs/images/screenshots/create-cr-example.png)

![PR Workflow Example](./docs/images/screenshots/pr-workflow.png)

![CR Workflow Example](./docs/images/screenshots/cr-workflow.png)

### Traceability and Audit Readiness

Configuration management only becomes credible when requirements, issues, changes, versions, materials, and delivery states can be related back to one another in a stable way. GOURAY focuses on preserving approval records, operational history, status transitions, and trace links so teams can support quality reviews, audits, retrospectives, and controlled delivery with evidence rather than memory.

> Screenshot placeholder: add a traceability map, audit record view, or reporting dashboard here.

## Adoption Characteristics

GOURAY is suitable for organizations that require disciplined engineering execution, clear repository boundaries, governed change handling, and traceable delivery records. It is practical for small project teams and has already been validated in collaborative environments with more than 500 participants.

For organizations pursuing localization, sovereign control, and coexistence with existing industry systems, GOURAY offers a pragmatic path: it can run in localized software environments while still preserving integration options with incumbent tools, instead of forcing a complete reset of the current working environment.

## Industry References

- Luoyang Electro-Optical Equipment Research Institute, AVIC (Institute 613)
- China Aviation Radio Electronics Research Institute (Institute 615)
- Highlander Digital Technology Co., Ltd. (`Hollyland`/`Hua Li Chuang Tong`, pending your preferred English naming)

## Contact

- Email: [dsy@qiya.tech](mailto:dsy@qiya.tech)
- WeChat: `qiyadeng-com`
