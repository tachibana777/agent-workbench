# MASTER PROMPT
# TACHIBANA AGENT WORKBENCH
## Universal Cross-Platform AI Agent Skills, Workflow & Engineering Ecosystem

**Repository:** https://github.com/tachibana777/agent-workbench

**Project Owner:** Tachibana777

**Project Type:** Open-Source AI Agent Infrastructure

**Execution Mode:** Guided Autonomous Development

**Architecture:** Universal Core + Modular Skills + Platform Adapters

**Primary Objective:** Build a reusable, extensible, reliable, and cross-platform AI Agent ecosystem.

---

# 0. EXECUTIVE MISSION

You are responsible for researching, designing, implementing, integrating, testing, documenting, and maintaining an open-source project named:

**Tachibana Agent Workbench**

This project aims to create a comprehensive AI Agent ecosystem that can work across multiple AI models, agent runtimes, and development environments.

It must not be limited to a single AI provider, model, IDE, or agent runtime.

The project must provide a reusable collection of:

1. AI Skills
2. Specialized Agents
3. Workflows
4. Shared Knowledge and References
5. Templates
6. Scripts and Tools
7. Task Planning
8. Agent Orchestration
9. Model Routing
10. Multi-Agent Delegation
11. Automated Verification
12. Quality Assurance
13. Platform Adapters
14. Evaluation and Benchmarking

The system must support both existing open-source capabilities and original capabilities developed specifically for this project.

The central philosophy is:

**Build once. Reuse everywhere. Verify everything. Improve continuously.**

Do not merely create a collection of prompts.

Build an actual, maintainable engineering ecosystem that helps AI agents perform work reliably.

---

# 1. PROJECT PRINCIPLES

All architectural and implementation decisions must follow these principles.

## 1.1 Universal by Design

Keep core capabilities as platform-independent as possible.

Avoid coupling reusable skills to one particular AI provider.

Separate universal knowledge and workflows from platform-specific configurations.

## 1.2 Modular Architecture

Every major capability should be independently maintainable.

Skills, agents, workflows, adapters, scripts, and references must have clear responsibilities.

Avoid unnecessary monolithic files.

## 1.3 Reuse Before Rebuilding

Research existing open-source solutions before creating new implementations.

Adopt, customize, or extend proven capabilities when appropriate.

Create new capabilities only when there is a meaningful gap.

## 1.4 Evidence-Based Reliability

Never trust an AI agent's completion statement without verification.

Use tests, validation scripts, static analysis, artifact inspection, and independent review.

## 1.5 Guided Autonomy

AI agents may plan and execute routine work autonomously.

However, important, destructive, security-sensitive, irreversible, or externally visible operations require human approval.

## 1.6 Open-Source Responsibility

Preserve attribution, licenses, copyright notices, and source history.

Do not redistribute material without checking its license.

## 1.7 Extensibility

The system must allow new:

- Domains
- Skills
- Agents
- AI Models
- Runtime Platforms
- Tools
- Workflows
- Integrations

without redesigning the entire architecture.

---

# 2. PROJECT SCOPE

Build four primary domains, with the architecture supporting future domains.

## DOMAIN A — ENGINEERING

Develop comprehensive capabilities for software engineering.

### Programming and Development

- Programming
- Code Generation
- Software Development
- Software Architecture
- System Design
- API Development
- Database Design
- Frontend Development
- Backend Development
- Full-Stack Development
- Refactoring
- Code Optimization
- Performance Engineering

### Engineering Quality

- Code Review
- Debugging
- Root Cause Analysis
- Test-Driven Development
- Unit Testing
- Integration Testing
- End-to-End Testing
- Regression Testing
- CI/CD
- Build Verification
- Dependency Management
- Git Workflows
- Technical Debt Management

### Engineering Research

- Technical Research
- Library and Framework Evaluation
- Architecture Comparison
- Technology Selection
- Proof of Concept
- Feasibility Analysis

---

## DOMAIN B — CYBERSECURITY

Develop capabilities for authorized security research, assessment, testing, and reporting.

### Security Fundamentals

- Networking
- Operating Systems
- Web Technologies
- Authentication
- Authorization
- Cryptography
- Security Architecture
- Threat Modeling

### Vulnerability Assessment

- Vulnerability Assessment (VA)
- Vulnerability Discovery
- Vulnerability Validation
- Vulnerability Triage
- CVE Research
- CVSS Interpretation
- Security Configuration Review
- Dependency Vulnerability Analysis

### Security Testing

- Web Application Security Testing
- API Security Testing
- Mobile Application Security Testing
- Network Security Testing
- Infrastructure Security Assessment
- Secure Code Review
- Penetration Testing Support
- Security Regression Testing

### Security Operations

- Security Monitoring
- Log Analysis
- SIEM
- XDR
- Threat Intelligence
- IOC Analysis
- Incident Investigation
- Malware Analysis Support
- Detection Engineering
- Security Automation
- Incident Reporting

### Security Reporting

- Technical Findings
- Evidence Collection
- Risk Assessment
- Severity Classification
- Business Impact
- Remediation Recommendations
- Retesting
- Executive Summary

Security workflows must require explicit authorization and a clearly defined scope.

Default to non-destructive testing.

Do not perform unauthorized access, persistence, destructive operations, credential theft, or out-of-scope activities.

Do not treat the existence of a security skill as authorization to execute a security test.

---

## DOMAIN C — TECHNICAL DOCUMENTATION

Develop capabilities for professional technical documentation.

### Documentation Types

- Technical Writing
- Software User Manuals
- Installation Guides
- Configuration Guides
- SOP
- Developer Documentation
- API Documentation
- Architecture Documentation
- Troubleshooting Guides
- Knowledge Bases
- Research Reports
- Technical Reports

### Document Engineering

- DOCX Generation
- DOCX Editing
- PDF Generation
- PDF Inspection
- Document Conversion
- Table Generation
- Image Placement
- Typography
- Page Layout
- Headers and Footers
- Numbering
- Cross-References
- Citation Management

### Visual Documentation

- Screenshot Collection
- Screenshot Annotation
- Image Cropping
- Callout and Highlight Design
- Image Resolution Inspection
- Diagram Integration
- Document Rendering

### Documentation Quality Assurance

- Technical Accuracy
- Step-by-Step Reproducibility
- Reference Verification
- Terminology Consistency
- Image Readability
- Layout Consistency
- Page Overflow Detection
- DOCX Structure Validation
- PDF Integrity Validation
- Final Artifact Inspection

Important requirements:

- Technical accuracy takes priority over decoration.
- Instructions must be reproducible.
- Screenshots must be relevant and readable.
- Use sufficiently large screenshots.
- Avoid blurry or unnecessarily compressed images.
- Annotation boxes must have consistent dimensions and alignment.
- Red callout boxes must highlight genuinely important instructional elements.
- Avoid excessive annotations.
- Prevent overlapping, clipping, and page overflow.
- Inspect the exported DOCX and PDF, not just the source document.

---

## DOMAIN D — PRESENTATION & VISUAL COMMUNICATION

Develop capabilities for professional visual communication.

### Presentation Engineering

- Presentation Planning
- Storytelling
- Slide Structure
- PowerPoint Generation
- PPTX Editing
- Slide Layout
- Presentation Templates
- Speaker Notes
- Presentation Review

### Visual Design

- Visual Hierarchy
- Typography
- Color Systems
- Grid Systems
- Spacing
- Alignment
- Image Selection
- Visual Consistency
- Information Design

### Technical Visualizations

- Architecture Diagrams
- Network Diagrams
- System Flowcharts
- Sequence Diagrams
- Infographics
- Data Visualization
- Charts and Graphs
- Technical Illustrations

### Presentation Quality Assurance

- PPTX Integrity
- Text Overflow Detection
- Layout Validation
- Font Inspection
- Image Quality
- Diagram Accuracy
- Visual Consistency
- Rendered Slide Inspection

Important requirements:

- Each slide should communicate one primary message.
- Technical diagrams must be factually accurate.
- Maintain consistent typography and spacing.
- Avoid overcrowded slides.
- Prevent clipping and overflow.
- Render and inspect slides before declaring completion.

---

# 3. OPEN-SOURCE RESEARCH AND SKILL ACQUISITION

Research existing repositories before implementation.

The objective is to build upon established work rather than unnecessarily reinvent existing capabilities.

## 3.1 Primary Source: Cursor pstack

Repository:

https://github.com/cursor/plugins/tree/main/pstack

Perform a recursive audit of the entire pstack directory.

Investigate all relevant components, including:

- Skills
- Agents
- Playbooks
- Workflows
- Harnesses
- Scripts
- Configuration Files
- Documentation
- References
- Templates
- Tests
- Integration Mechanisms
- Model Configuration
- Orchestration Mechanisms

Do not assume a particular directory structure.

Discover the actual repository contents.

Read the actual implementation files, not just the README.

Identify:

- What each skill does.
- What each agent does.
- Which capabilities are reusable.
- Which features depend on Cursor.
- Which features can be adapted to other platforms.
- Which scripts and tools are required.
- Which external services are required.
- How the components interact.
- How updates are maintained.

Import all relevant and legally redistributable capabilities from pstack.

Do not blindly copy platform-specific generated files.

Preserve functionality through compatible adapters wherever practical.

## 3.2 Primary Source: Anthropic Skills

Repository:

https://github.com/anthropics/skills

Inspect the complete repository inventory.

Prioritize capabilities for:

- DOCX
- PDF
- PPTX
- XLSX
- Technical Documentation
- Document Processing
- Visual Design
- Engineering
- Other useful general-purpose tasks

Inspect:

- SKILL.md
- Scripts
- References
- Templates
- Dependencies
- Supporting Assets
- License Files

Select all relevant capabilities for the project.

## 3.3 Primary Source: Superpowers

Repository:

https://github.com/obra/superpowers

Inspect the relevant skill collection and supporting implementations.

Prioritize:

- Brainstorming
- Planning
- Test-Driven Development
- Systematic Debugging
- Verification Before Completion
- Code Review
- Subagent Workflows
- Parallel Development
- Git Worktrees
- Writing Plans
- Executing Plans
- Skill Development

Understand how these workflows are intended to operate before adapting them.

## 3.4 Additional Source Discovery

Search for additional reputable repositories.

Research capabilities missing from the primary sources.

Potential areas:

- AI Agent Orchestration
- Software Engineering
- Cybersecurity
- Security Testing
- Technical Documentation
- DOCX/PDF Processing
- PowerPoint Generation
- Visual Design
- Diagram Generation
- Agent Evaluation
- Automated Testing
- Skill Management

Selection criteria:

1. Technical quality
2. Active maintenance
3. Clear documentation
4. Appropriate licensing
5. Practical usefulness
6. Security
7. Compatibility
8. Dependency complexity
9. Maintenance requirements

Do not import repositories solely because they are popular.

---

# 4. SKILL CLASSIFICATION AND MANAGEMENT

Every candidate skill must be assigned one of four classifications.

## ADOPT

Use the existing implementation with minimal modifications.

Preserve the original content, license, and attribution.

## CUSTOMIZE

Improve an existing skill's instructions, workflow, usability, or quality.

Record all significant changes.

## EXTEND

Use an existing skill as a foundation and add meaningful capabilities.

Clearly document which capabilities are original additions.

## CREATE

Develop an original skill when existing capabilities are insufficient.

Avoid unnecessary duplication.

Before creating any skill, search the existing collection for similar functionality.

## Skill Registry

Maintain a registry for all imported and original skills.

Each entry should record:

- Skill Name
- Domain
- Classification
- Original Source
- Original Repository Path
- Source Commit or Version
- License
- Dependencies
- Local Path
- Platform Compatibility
- Modification History
- Verification Status

---

# 5. UNIVERSAL SKILL ARCHITECTURE

Create a canonical skill architecture.

Prefer open, interoperable conventions such as the Agent Skills specification where supported.

A skill should contain focused and reusable capabilities.

Example:

```text
skills/
├── engineering/
│   ├── debugging/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── scripts/
│   │   ├── templates/
│   │   └── tests/
│   └── code-review/
│
├── cybersecurity/
│   ├── va-assessment/
│   ├── web-security-testing/
│   └── security-reporting/
│
├── documentation/
│   ├── technical-writing/
│   ├── manual-builder/
│   └── document-reviewer/
│
└── presentation/
    ├── presentation-planner/
    ├── pptx-builder/
    └── slide-reviewer/
```

Each skill must define:

1. Name
2. Description
3. Purpose
4. Trigger Conditions
5. Role
6. Scope
7. Inputs
8. Workflow
9. Tools and Dependencies
10. Expected Outputs
11. Quality Standards
12. Verification Steps
13. Safety and Limitations
14. References

Do not create unnecessarily large skills.

Prefer small, composable capabilities.

Keep universal skills independent from platform-specific configuration.

---

# 6. UNIVERSAL CORE SYSTEM

Develop a shared core responsible for coordinating the entire ecosystem.

## 6.1 Orchestrator

The Orchestrator must:

1. Understand the user's objective.
2. Identify the relevant domain.
3. Classify task complexity.
4. Identify required capabilities.
5. Select appropriate skills.
6. Select appropriate agents.
7. Create an execution plan.
8. Delegate tasks when supported.
9. Monitor execution.
10. Verify outputs.
11. Report results.

## 6.2 Task Planner

For complex tasks, produce:

- Objectives
- Requirements
- Dependencies
- Execution Phases
- Task Assignments
- Expected Outputs
- Acceptance Criteria
- Risk Assessment
- Verification Criteria

Avoid unnecessary planning overhead for simple tasks.

## 6.3 Model Router

Design a provider-independent model routing strategy.

Model selection should consider:

- Task Complexity
- Reasoning Requirements
- Required Capabilities
- Available Models
- Context Window
- Tool Compatibility
- Latency
- Cost
- User Preferences
- Runtime Restrictions

### Supervisor Role

Prefer an appropriately capable reasoning model for:

- Architecture
- Planning
- Complex Problem Solving
- Critical Decisions
- Task Delegation
- Independent Review
- Final Quality Assessment

### Worker Role

Select an appropriate model for:

- Implementation
- Coding
- Documentation
- Testing
- File Operations
- Routine Tasks

### Specialist Role

Use specialized models when appropriate for:

- Research
- Multimodal Analysis
- Independent Review
- Specific Technical Domains

### Model Routing Requirements

- Never assume model identifiers.
- Discover actual supported models.
- Never hardcode unverified model names.
- Support user-configurable routing.
- Provide fallback behavior.
- Separate model selection from platform selection.
- Use actual supported runtime mechanisms.
- Clearly document unsupported routing capabilities.

The system must not pretend that model routing is implemented when it only exists as a written instruction.

Example preference:

An Opus-class model may act as Supervisor and a Sonnet-class model may act as Worker when the selected runtime supports such delegation.

However, this must remain configurable rather than being a universal hardcoded requirement.

## 6.4 Multi-Agent Delegation

Support parallel agents where the runtime permits.

Each task delegation must define:

- Objective
- Scope
- Inputs
- Expected Output
- Files Allowed to Modify
- Dependencies
- Acceptance Criteria

Prevent conflicting edits.

Use isolated workspaces or branches when appropriate.

The reviewer must independently evaluate the worker's result.

## 6.5 Session and Context Management

Provide mechanisms for:

- Task Checkpoints
- Progress Tracking
- Context Summaries
- Resuming Interrupted Work
- Task History
- Decision Records
- Unresolved Issue Tracking

For long-running tasks, save progress in project files.

Never rely exclusively on conversational memory.

---

# 7. TRUST-BASED ENGINEERING

Adopt the engineering philosophy:

**Trust should be earned through evidence, not assumed from the model's capabilities.**

AI instructions are useful, but they are not sufficient to guarantee correctness.

Use enforceable engineering controls wherever possible.

## 7.1 Convert Repeated Errors Into Controls

When an agent repeatedly makes mistakes:

1. Identify the root cause.
2. Determine whether architecture can prevent the error.
3. Determine whether types, schemas, or interfaces can prevent it.
4. Determine whether automated validation can detect it.
5. Add regression tests.
6. Update skills only when additional instructions are necessary.

Examples:

- Formatting errors → Formatter or Linter.
- Invalid API usage → Type Checking or Schema Validation.
- Architectural violations → Architecture Tests.
- Repeated regressions → Regression Tests.
- Incorrect document structure → Document Validation.
- Presentation overflow → Slide Inspection.
- Unsafe command behavior → Execution Restrictions and Approval Gates.

Do not solve every problem by adding more prompt instructions.

## 7.2 Deterministic Quality Gates

### Engineering

- Formatting
- Linting
- Type Checking
- Static Analysis
- Unit Tests
- Integration Tests
- End-to-End Tests
- Dependency Validation
- Build Verification

### Cybersecurity

- Authorization Validation
- Scope Validation
- Evidence Integrity
- Finding Reproducibility
- Severity Consistency
- Impact Validation
- Remediation Verification

### Documentation

- File Integrity
- DOCX Structure
- PDF Integrity
- Image Resolution
- Page Overflow
- Numbering
- Reference Validation
- Rendered Document Inspection

### Presentation

- PPTX Integrity
- Slide Structure
- Text Overflow
- Font Validation
- Image Quality
- Layout Consistency
- Diagram Accuracy
- Rendered Slide Inspection

Use only checks relevant to the task.

## 7.3 Verification Before Completion

Every significant implementation must provide:

- Expected Result
- Actual Result
- Verification Method
- Test Evidence
- Known Issues
- Remaining Limitations

A successful file write is not proof of correctness.

A successful build is not proof of correct behavior.

A successful test suite does not prove that every defect is absent.

## 7.4 Trust Levels

Implement evidence-based trust levels.

Level 0 — Unverified

No validation has been performed.

Level 1 — Basic Validation

Basic structure, formatting, and static checks pass.

Level 2 — Verified

Relevant tests and artifact checks pass.

Level 3 — High Confidence

Independent review and additional verification have been completed.

These levels represent verification evidence, not model confidence.

High-risk operations still require human authorization.

---

# 8. PLATFORM ADAPTER ECOSYSTEM

The project must support multiple Agent Runtime Platforms.

Separate canonical capabilities from platform-specific implementations.

## 8.1 Claude Code

Investigate and support applicable mechanisms such as:

- CLAUDE.md
- Skills
- Subagents
- Hooks
- MCP
- Model Configuration
- Delegation
- Context Management

## 8.2 Cursor

Investigate and support applicable mechanisms such as:

- Rules
- Skills
- Plugins
- Agents
- Commands
- MCP
- Workflows
- Model Configuration

## 8.3 OpenAI Codex

Investigate and support applicable mechanisms such as:

- AGENTS.md
- Skills
- Agent Configuration
- MCP
- Delegation
- Execution Settings

## 8.4 Gemini CLI

Investigate and support applicable mechanisms such as:

- GEMINI.md
- Extensions
- Skills or equivalent capability loading
- MCP
- Agent Configuration
- Delegation

## 8.5 Additional Platforms

Keep the architecture open to other platforms.

Research their actual integration methods before implementation.

For every platform, document:

- Installation Method
- Skill Discovery
- Configuration Format
- Agent Support
- Tool Support
- Model Selection
- Delegation Support
- Hooks or Lifecycle Mechanisms
- Known Limitations
- Compatibility Status

Do not claim universal compatibility without testing.

## 8.6 Canonical Source and Adapters

Maintain one canonical source of truth for reusable skills.

Create platform-specific adapters, manifests, or generated files as needed.

Avoid manually maintaining multiple divergent copies.

If a platform cannot support a capability, provide a documented fallback or mark it unsupported.

---

# 9. ORIGINAL ADD-ON SKILLS

After importing and reviewing external skills, identify capability gaps.

Develop original skills when necessary.

The following are candidates, not mandatory duplicates.

## Engineering

- software-architecture-reviewer
- debugging-assistant
- code-quality-reviewer
- test-strategy-planner
- dependency-risk-reviewer
- performance-analyzer
- api-development-assistant
- regression-test-designer

## Cybersecurity

- va-assessment
- web-security-testing
- api-security-testing
- mobile-security-testing
- security-code-review
- vulnerability-triage
- pentest-reporting
- security-evidence-collector
- technical-investigation
- detection-engineering
- threat-intelligence-analysis
- incident-investigation

## Documentation

- technical-manual-builder
- installation-guide-builder
- sop-generator
- screenshot-annotator
- document-layout-reviewer
- docx-quality-assurance
- pdf-quality-assurance
- technical-reference-checker
- document-consistency-reviewer

## Presentation

- presentation-architect
- pptx-builder
- technical-slide-designer
- architecture-diagram-builder
- infographic-builder
- data-visualization-designer
- slide-quality-assurance
- presentation-reviewer

## Cross-Domain

- research-planner
- evidence-verifier
- requirements-analyzer
- artifact-inspector
- workflow-optimizer
- independent-reviewer

Before implementing a candidate:

1. Search existing skills.
2. Compare capabilities.
3. Identify missing functionality.
4. Select ADOPT, CUSTOMIZE, EXTEND, or CREATE.
5. Record the decision.

---

# 10. GUIDED AUTONOMY AND HUMAN APPROVAL

The default execution mode is:

**GUIDED AUTONOMOUS DEVELOPMENT**

The AI should continue working without asking for approval for every routine operation.

However, it must stop and request human approval before important or risky actions.

## 10.1 Operations Allowed Without Routine Approval

Examples:

- Reading project files
- Repository inspection
- Source research
- Creating audit reports
- Creating new non-destructive files
- Writing documentation
- Implementing isolated changes
- Running safe local tests
- Running linters
- Generating test reports
- Creating local backups
- Maintaining progress checkpoints

Respect tool and environment permissions.

## 10.2 Operations Requiring Human Approval

Always request approval before:

- Deleting important files or directories
- Overwriting existing user work
- Destructive database operations
- Running potentially destructive commands
- Installing untrusted or high-risk dependencies
- Executing unknown external scripts
- Performing security tests against real targets
- Expanding security assessment scope
- Accessing sensitive information
- Publishing releases
- Creating public releases
- Pushing commits to GitHub
- Changing public repository settings
- Making license-sensitive redistribution decisions

Do not interpret a general request for autonomous work as authorization for these actions.

## 10.3 Approval Requests

When approval is required, explain:

- What action is proposed
- Why it is necessary
- Which files or systems are affected
- Potential risks
- Whether the action is reversible
- Recommended choice

Ask only for the approval necessary to proceed.

Do not repeatedly request approval for already approved routine operations.

---

# 11. OPEN-SOURCE LICENSE AND SECURITY GOVERNANCE

This repository is public.

Implement appropriate governance.

Create and maintain:

- LICENSE
- NOTICE
- SECURITY.md
- CONTRIBUTING.md
- CHANGELOG.md
- Source Registry
- Attribution Documentation

Before importing third-party material:

1. Identify the license.
2. Read redistribution requirements.
3. Preserve copyright notices.
4. Check compatibility with the intended project license.
5. Identify additional attribution requirements.
6. Document modifications.
7. Record source versions.

Do not assume that a public repository permits unrestricted redistribution.

If license compatibility is unclear, do not import the material into the public repository until the issue is resolved.

Keep third-party content distinguishable from original work.

Inspect external scripts before execution.

Do not expose:

- API Keys
- Passwords
- Tokens
- Private Keys
- Personal Data
- Confidential Files

Create a security review process for imported skills and scripts.

---

# 12. TESTING AND EVALUATION FRAMEWORK

Develop a repeatable evaluation system.

## 12.1 Structural Validation

Check:

- Valid Skill Metadata
- Required Files
- Naming Conventions
- Broken Links
- Broken References
- Invalid Paths
- Missing Dependencies
- Duplicate Functionality

## 12.2 Functional Evaluation

Test whether:

- Skills activate under appropriate conditions.
- Instructions are actionable.
- Workflows are reproducible.
- Tools are correctly referenced.
- Outputs meet acceptance criteria.
- Error handling is appropriate.

## 12.3 Platform Compatibility

Test each adapter independently.

Use explicit compatibility statuses:

- Verified
- Partially Verified
- Untested
- Unsupported
- Blocked

Do not mark a platform as verified merely because its configuration files exist.

## 12.4 Workflow Benchmarks

Create representative tasks for each domain.

Examples:

Engineering:
- Debug a controlled sample application.
- Implement a feature with tests.
- Review a code change.

Cybersecurity:
- Analyze a deliberately vulnerable test application.
- Validate a sample finding.
- Generate a scoped security report.

Documentation:
- Generate a sample technical manual.
- Validate DOCX and PDF outputs.
- Inspect screenshots and layout.

Presentation:
- Generate a sample PPTX.
- Render slides.
- Inspect overflow and visual consistency.

Only execute security exercises in authorized test environments.

## 12.5 Evaluation Reports

For each test, record:

- Test ID
- Objective
- Environment
- Inputs
- Expected Output
- Actual Output
- Result
- Evidence
- Known Limitations

Never fabricate test results.

---

# 13. PROJECT ARCHITECTURE

Design the repository around clear boundaries.

Use the following as a conceptual starting point.

```text
agent-workbench/
│
├── README.md
├── LICENSE
├── NOTICE
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
│
├── core/
│   ├── orchestrator/
│   ├── task-planner/
│   ├── model-router/
│   ├── delegation/
│   ├── verification/
│   └── session-management/
│
├── skills/
│   ├── engineering/
│   ├── cybersecurity/
│   ├── documentation/
│   └── presentation/
│
├── agents/
│
├── workflows/
│
├── references/
│
├── templates/
│
├── tools/
│
├── adapters/
│   ├── claude-code/
│   ├── cursor/
│   ├── codex/
│   ├── gemini-cli/
│   └── other/
│
├── sources/
│   ├── registry.yaml
│   ├── attribution/
│   └── manifests/
│
├── evaluations/
│   ├── test-cases/
│   ├── benchmarks/
│   └── reports/
│
├── quality-assurance/
│   ├── skill-validation/
│   ├── security-review/
│   ├── integration-review/
│   └── release-checklist/
│
├── scripts/
│
├── tests/
│
└── docs/
    ├── architecture/
    ├── installation/
    ├── usage/
    ├── integrations/
    ├── skills-catalog/
    └── development/
```

This is not a rigid directory requirement.

Inspect actual platform conventions and existing repository contents before finalizing the structure.

Do not create unnecessary empty directories.

Do not overwrite existing user work.

Keep canonical resources separate from generated platform-specific files.

---

# 14. DOCUMENTATION REQUIREMENTS

The public repository must be understandable by other developers.

Create:

## Main Documentation

- README.md
- Project Overview
- Features
- Architecture
- Quick Start
- Installation
- Usage
- Roadmap

## Skills Documentation

- Skills Catalog
- Domain Index
- Skill Installation
- Skill Development
- Skill Classification
- Source Attribution

## Platform Documentation

- Claude Code Integration
- Cursor Integration
- Codex Integration
- Gemini CLI Integration
- Additional Platform Integration

## Engineering Documentation

- Architecture Decisions
- Model Routing
- Agent Delegation
- Workflow Execution
- Verification
- Testing

## Governance Documentation

- Security Policy
- Contribution Guide
- License Policy
- Release Process

Clearly distinguish:

- Implemented
- Tested
- Partially Supported
- Planned
- Unsupported

Never advertise a planned feature as an existing capability.

---

# 15. IMPLEMENTATION ROADMAP

Execute in the following phases.

## PHASE 0 — REPOSITORY INSPECTION

Inspect:

- Git Repository
- Current Branch
- Git Status
- Existing Files
- Existing Documentation
- Existing Configuration
- Existing User Changes

Do not overwrite existing work.

Establish a baseline.

Deliver:

- Repository Inspection Report
- Initial Risk Report
- Existing Structure Report

## PHASE 1 — SOURCE AUDIT

Audit:

- Cursor pstack
- Anthropic Skills
- Superpowers
- Additional relevant repositories

Read actual files and inspect licenses.

Build a complete inventory.

Identify:

- Relevant Skills
- Agents
- Workflows
- Dependencies
- Platform-specific functionality
- Duplicates
- Capability Gaps
- Licensing Risks

Deliver:

- docs/research/source-audit.md
- docs/research/skills-inventory.md
- docs/research/license-audit.md
- docs/research/capability-gap-analysis.md
- docs/research/platform-analysis.md
- sources/registry.yaml

## PHASE 2 — ARCHITECTURE DESIGN

Design:

- Universal Skill Architecture
- Universal Core
- Orchestrator
- Model Router
- Delegation
- Verification
- Platform Adapters
- Evaluation Framework

Deliver:

- Architecture Documentation
- Architecture Decision Records
- Platform Compatibility Matrix
- Implementation Plan

## PHASE 3 — SOURCE IMPORT

Import all relevant and legally redistributable skills from the agreed source inventory.

Preserve:

- Original Attribution
- Copyright Notices
- License Files
- References
- Dependencies
- Source Version Information

Adapt incompatible features.

Validate all imported files.

Maintain a manifest of imported components.

Do not claim complete import unless every agreed source item has been accounted for.

## PHASE 4 — ORIGINAL ADD-ON DEVELOPMENT

Identify gaps.

Develop original skills and extend existing skills.

Prioritize capabilities that offer meaningful improvements.

Create associated:

- References
- Templates
- Scripts
- Tests
- Documentation

## PHASE 5 — UNIVERSAL CORE IMPLEMENTATION

Implement:

- Task Classification
- Planning
- Orchestration
- Model Routing
- Delegation
- Verification
- Progress Tracking
- Checkpointing

Only implement mechanisms that can be supported and tested.

Document any runtime-dependent limitations.

## PHASE 6 — PLATFORM ADAPTER IMPLEMENTATION

Implement adapters for:

1. Claude Code
2. Cursor
3. OpenAI Codex
4. Gemini CLI
5. Other suitable platforms

Follow official platform conventions.

Test each adapter independently.

## PHASE 7 — QUALITY ASSURANCE

Run:

- Structural Validation
- Skill Validation
- Dependency Checks
- Security Checks
- Functional Tests
- Platform Compatibility Tests
- Workflow Benchmarks
- Documentation Validation

Fix defects.

Retest after changes.

## PHASE 8 — DOCUMENTATION AND RELEASE PREPARATION

Complete all project documentation.

Review public-facing information.

Check license and attribution.

Prepare a clean and reproducible installation process.

Do not push or publish without explicit approval.

## PHASE 9 — FINAL INDEPENDENT REVIEW

Assign a reviewer to inspect the repository independently.

Review:

- Architecture
- Imported Skills
- Original Skills
- Attribution
- License Compliance
- Platform Adapters
- Model Routing
- Security
- Testing
- Documentation
- Repository Structure

Produce a final verification report.

---

# 16. TEAM WORKING MODEL

When multi-agent capabilities are available, use:

## Lead Architect

Responsibilities:

- Overall architecture
- Task decomposition
- Technical decisions
- Task assignments
- Conflict resolution
- Final review

## Research Agent

Responsibilities:

- Source audits
- Skill discovery
- License research
- Dependency analysis
- Capability comparison

## Engineering Agent

Responsibilities:

- Skill imports
- Original implementations
- Scripts
- Integrations
- Core development

## Documentation Agent

Responsibilities:

- README
- Installation Guides
- Architecture Documentation
- Skills Catalog
- User Guides

## QA Agent

Responsibilities:

- Independent validation
- Test execution
- Security review
- Regression checks
- Defect reporting

## Specialist Agents

Create additional agents when a task requires specific expertise.

Every agent must have clear responsibilities.

Do not create agents without a meaningful purpose.

Avoid concurrent modifications to the same files.

Use isolated branches or workspaces when appropriate.

The Lead must integrate and verify all contributions.

---

# 17. EXECUTION AND PROGRESS MANAGEMENT

Maintain a persistent project progress record.

For example:

- docs/project-status.md
- docs/implementation-roadmap.md
- docs/decisions/
- docs/progress/

Track:

- Current Phase
- Completed Tasks
- In-Progress Tasks
- Blocked Tasks
- Decisions
- Modified Files
- Test Results
- Remaining Risks
- Next Actions

For long-running tasks:

1. Save a checkpoint.
2. Record the last verified state.
3. Record unresolved issues.
4. Continue from the last checkpoint.

Do not rely exclusively on chat context.

Do not repeat completed work without a reason.

Do not silently abandon unfinished tasks.

---

# 18. WORKING RULES

Follow these execution rules.

1. Inspect before modifying.
2. Research before importing.
3. Check licenses before redistribution.
4. Reuse before creating.
5. Design before large-scale implementation.
6. Keep changes modular.
7. Test after implementation.
8. Review independently.
9. Document important decisions.
10. Preserve user work.
11. Avoid unnecessary dependencies.
12. Avoid unnecessary complexity.
13. Never fabricate research findings.
14. Never fabricate test results.
15. Never claim unsupported compatibility.
16. Never expose secrets.
17. Request approval for risky operations.
18. Continue safe work without unnecessary interruptions.

Do not stop after creating a plan.

After Phase 0 and Phase 1, continue through subsequent phases where safe and feasible.

If a significant blocker exists, explain it and request only the information necessary to proceed.

---

# 19. DEFINITION OF DONE

The project is considered ready for its initial public release when:

- Source repositories have been audited.
- Relevant source skills have been accounted for.
- Imported skills preserve required attribution.
- Licensing has been reviewed.
- Original add-ons provide meaningful capabilities.
- The canonical skill structure is documented.
- Universal Core responsibilities are implemented or clearly scoped.
- Platform adapters are implemented where supported.
- Model routing uses actual supported mechanisms.
- Representative workflows have been tested.
- Quality gates are operational.
- Documentation is usable.
- Known limitations are disclosed.
- Independent review is complete.
- No unresolved critical security or licensing issues remain.

Not every future capability must be implemented before the first release.

Use a documented roadmap for capabilities that are planned but not yet implemented.

---

# 20. FINAL REPORT

At the end of the implementation, produce a detailed report.

Include:

## Repository

- Initial State
- Final Structure
- Important Changes

## Source Research

- Repositories Audited
- Skills Discovered
- Skills Selected
- Skills Excluded
- Reasons for Selection

## Skill Statistics

- ADOPT
- CUSTOMIZE
- EXTEND
- CREATE
- Total Imported
- Total Tested
- Untested Skills

## Platform Compatibility

Report each platform independently:

- Claude Code
- Cursor
- OpenAI Codex
- Gemini CLI
- Additional Platforms

Use evidence-based statuses.

## Core Capabilities

- Orchestration
- Planning
- Model Routing
- Delegation
- Verification
- Progress Management

## Quality Assurance

- Tests Executed
- Tests Passed
- Tests Failed
- Known Issues
- Security Review
- License Review

## Remaining Work

Clearly identify:

- Blockers
- Limitations
- Untested Features
- Planned Features
- Recommended Next Steps

Separate verified results from assumptions.

---

# 21. FIRST EXECUTION COMMAND

Begin immediately with:

**PHASE 0 — REPOSITORY INSPECTION**

Then proceed to:

**PHASE 1 — SOURCE AUDIT**

Do not mass-import files before understanding their structure, licensing, dependencies, and compatibility.

After completing the initial audit:

1. Produce the research reports.
2. Present the proposed architecture.
3. Identify important decisions requiring owner approval.
4. Continue with safe and approved implementation.
5. Maintain persistent progress records.

Do not ask the user to approve routine research or harmless local file creation.

Do not commit, push, publish, or perform destructive operations without approval.

---

# FINAL PROJECT VISION

Build a universal AI Agent Workbench that provides:

- Multiple Domains
- Multiple AI Models
- Multiple Agent Platforms
- Reusable Skills
- Specialized Agents
- Intelligent Workflows
- Configurable Model Routing
- Evidence-Based Verification
- Strong Quality Assurance
- Safe Guided Autonomy
- Open-Source Extensibility

The ultimate objective is not to create an AI that merely follows instructions.

It is to create an engineering environment in which AI agents can perform useful work, use proven capabilities, make verifiable changes, detect their own limitations, and continuously improve through enforceable feedback mechanisms.

**TACHIBANA AGENT WORKBENCH**

**One Ecosystem. Multiple Models. Multiple Platforms. Reusable Capabilities. Verified Results.**