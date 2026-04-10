# GOURAY Configuration Management System

Also presented in Chinese as `构瑞构型管理系统` or `构瑞配置管理系统`.

A workflow-driven configuration and change management platform for complex engineering teams.


![System Overview](./docs/images/screenshots/system-overview.png)

## Overview

GOURAY Configuration Management System uses project and process management as the control backbone for engineering execution. It brings requirements, issues, change requests, repository control, and delivery activities into one governed workflow.

The platform supports tiered control over different repository types such as development repositories and controlled repositories, helping teams enforce clear rules for access, review, approval, and release.

Compared with heavyweight enterprise platforms that are expensive to license and difficult to roll out broadly, GOURAY is designed to be lightweight and practical, so teams can adopt it in real working environments with lower rollout friction. It has already been proven in teams with more than 500 collaborators, while still remaining usable for teams of 20 people or even smaller groups.

The system can be fully deployed in a domestic technology stack and used together with localized software environments. It can also integrate with existing industry software already in use, balancing localization requirements with continuity of existing systems.

For organizations that need to handle PR / CR and similar engineering workflows, GOURAY provides a structured path from submission and assessment to execution, verification, closure, and audit.

## What It Solves

- Frequent requirement changes without a governed process
- Unclear boundaries between development repositories and controlled repositories
- Weak linkage between issues, changes, versions, and releases
- Offline or fragmented PR / CR handling that is hard to audit
- Poor visibility across multi-role engineering collaboration

## Core Capabilities

### 1. Workflow-Driven Engineering Control

- Drive requirements, development, review, change, and delivery through configurable workflows
- Define states, approvals, routing rules, and role-based responsibilities
- Replace informal coordination with a structured execution model

![Workflow Overview](./docs/images/screenshots/workflow-overview.png)

### 2. Tiered Repository Governance

- Manage development repositories and controlled repositories under different control policies
- Apply different permissions by role, stage, and object type
- Move content from development state to controlled state through governed review and approval

### 3. Requirements and Change Control

- Manage the full lifecycle of requirements from submission to review, change, and closure
- Apply different control levels based on change type, impact, or risk
- Connect requirement changes with project execution, repository state, and delivery flow

Only approved changes to controlled materials can be executed by authorized personnel, and the resulting modifications are fed back into the corresponding controlled workflow for full traceability.

![Requirement Change Control](./docs/images/screenshots/requirement-change-control.png)

Within the controlled repository, only content authorized through the approval workflow can be submitted, helping keep repository changes governed and auditable.

![Controlled Repository Change Control](./docs/images/screenshots/repository-change-control.png)

### 4. PR / CR Closed-Loop Handling

- Manage common issue reports and change requests in one place
- Support submission, analysis, approval, execution, verification, and closure
- Keep status history and process records visible throughout the lifecycle

![Create CR Example](./docs/images/screenshots/create-cr-example.png)

![PR Workflow Example](./docs/images/screenshots/pr-workflow.png)

![CR Workflow Example](./docs/images/screenshots/cr-workflow.png)

### 5. Traceability and Audit Readiness

- Link requirements, issues, changes, versions, and repository content
- Preserve approval history, operation logs, status transitions, and key records
- Support quality management, process audits, and compliance-oriented reporting

> Screenshot placeholder: add a traceability map, audit record view, or reporting dashboard here.

## Typical Use Cases

- Teams that require disciplined engineering execution
- Organizations that need clear control boundaries between development and controlled repositories
- Projects with frequent requirement changes and formal change handling
- Environments where traceability and auditability are important
- Teams ranging from 20-person groups to organizations with more than 500 collaborators
- Organizations that need both localization readiness and integration with existing industry software

## Typical Flow

1. Submit a requirement or issue
2. Review and classify it
3. Route it into a PR / CR / PCR or another governed workflow
4. Execute development and verification
5. Approve and move the result into a controlled repository or release stage
6. Keep the full record for future traceability and audit

## Industry References

- Luoyang Electro-Optical Equipment Research Institute, AVIC (Institute 613)
- China Aviation Radio Electronics Research Institute (Institute 615)
- Highlander Digital Technology Co., Ltd. (`Hollyland`/`Hua Li Chuang Tong`, pending your preferred English naming)

## Value

- Make engineering workflows more disciplined
- Make changes more controllable
- Make delivery status more transparent
- Make issue handling more efficient
- Make traceability and audit implementation easier
- Enable wider adoption with a lighter operational and licensing burden than many heavyweight platforms
- Support full localization deployment while preserving integration paths with existing industry tools

## Suggested Visuals

Recommended visuals to add later:

- Product architecture diagram
- Development-to-controlled repository flow diagram
- End-to-end traceability map
- Reporting and audit dashboard screenshots
- More core UI screenshots

## Contact
![GOURAY Logo](./docs/images/logo.png)

- Email: [dsy@qiya.tech](mailto:dsy@qiya.tech)
