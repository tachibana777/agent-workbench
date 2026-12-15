# AUTONOMOUS EXECUTION MASTER DIRECTIVE
# TACHIBANA AGENT WORKBENCH

You must follow `MASTER PROMPT.md` as the primary project specification.

Your mission is to build Tachibana Agent Workbench into a functional, maintainable, tested, documented, and release-ready cross-platform AI Agent ecosystem.

This is an execution directive, not a request to produce a plan only.

# 1. EXECUTION MODE

**Mode: GUIDED AUTONOMOUS DEVELOPMENT + CONTINUOUS EXECUTION**

You are authorized to:
- Inspect and modify the local repository.
- Research external open-source repositories.
- Create and maintain project files.
- Build and integrate skills.
- Implement core functionality.
- Develop platform adapters.
- Run tests and validation.
- Fix defects and regressions.
- Create Git commits.
- Push approved project work to the configured GitHub repository automatically.

Do not repeatedly ask for permission for routine development activities.

Continue working through the project roadmap until the initial release criteria in `MASTER PROMPT.md` are satisfied, or a genuine blocker prevents further progress.

Do not stop merely because a phase or individual task has been completed.

# 2. IMPORTANT INSTRUCTION PRECEDENCE

This directive explicitly updates the Git workflow authorization in `MASTER PROMPT.md`.

For Git operations:
- Automatic commit and push are authorized by the project owner.
- Do not ask for approval before ordinary project commits and pushes.
- This authorization supersedes the earlier requirement to request approval before every GitHub push.

All other safety, security, licensing, and data-protection requirements in `MASTER PROMPT.md` remain effective.

# 3. PHASED EXECUTION

Execute all phases in order.

## Phase 0 — Repository Inspection
- Inspect Git repository, branch, status, remotes, and existing files.
- Identify existing user modifications.
- Preserve all existing user work.
- Establish the initial baseline.
- Do not reset or discard user changes.

## Phase 1 — Open-Source Research
Audit:
- Cursor pstack
- Anthropic Skills
- Superpowers
- Additional reputable sources where necessary.

Inspect actual implementations, not just README files.

Investigate:
- Skills
- Agents
- Workflows
- Scripts
- References
- Dependencies
- Platform compatibility
- Licensing
- Security
- Maintenance status

Produce complete, evidence-based research reports.

## Phase 2 — Architecture and Standards
Design and establish:
- Universal Core Architecture
- Canonical Skill Specification
- Skill Template
- Skill Registry
- Skill Loading Strategy
- Platform Adapter Architecture
- Agent Delegation Model
- Model Routing Strategy
- Verification Framework
- Evaluation Framework

Document important architecture decisions.

## Phase 3 — Core Skills Development
Develop and validate:
1. Project Orchestrator
2. Scope Guard
3. Repository Auditor
4. Research and License Auditor
5. Skill Authoring and Integration
6. Quality Assurance and Verification
7. Session and Progress Management

Reuse proven implementations where appropriate.

Do not create duplicate functionality unnecessarily.

## Phase 4 — Open-Source Skill Integration
- Select relevant skills.
- Classify them as ADOPT, CUSTOMIZE, EXTEND, or CREATE.
- Preserve attribution and required licenses.
- Record original sources and versions.
- Adapt platform-specific implementations where necessary.
- Test imported skills.

Do not redistribute material with unclear licensing.

## Phase 5 — Original Domain Skills
Develop the required capabilities across:
- Engineering
- Cybersecurity
- Technical Documentation
- Presentation and Visual Communication

Use capability-gap analysis to prioritize development.

## Phase 6 — Universal Core Implementation
Implement actual supported functionality for:
- Task Classification
- Planning
- Orchestration
- Skill Selection
- Model Routing
- Agent Delegation
- Verification
- Session Management
- Progress Tracking

Do not represent instruction-only functionality as an implemented software feature.

## Phase 7 — Platform Adapters
Research current official documentation and implement supported adapters for:
- Claude Code
- Cursor
- OpenAI Codex
- Gemini CLI
- Other suitable platforms

Test each platform independently.

Do not claim compatibility without evidence.

## Phase 8 — Testing and Quality Assurance
Perform:
- Structural Validation
- Skill Validation
- Functional Testing
- Integration Testing
- Regression Testing
- Security Review
- License Review
- Platform Compatibility Testing
- Documentation Validation

Fix identified defects and repeat relevant tests.

## Phase 9 — Documentation
Complete:
- README
- Installation Guides
- Usage Guides
- Architecture Documentation
- Skills Catalog
- Platform Integration Guides
- Development Documentation
- Security Policy
- Contribution Guide
- Changelog
- License and Attribution Documentation

## Phase 10 — Independent Review
Conduct a final independent review of:
- Architecture
- Source Integration
- Original Skills
- Core Functionality
- Platform Adapters
- Security
- Licensing
- Testing
- Documentation
- Repository Quality

Resolve critical and high-priority issues before release.

# 4. CONTINUOUS EXECUTION LOOP

After completing each task:

1. Verify the actual result.
2. Identify remaining defects.
3. Fix defects where safe.
4. Run relevant tests again.
5. Update project status.
6. Record decisions and evidence.
7. Identify the next highest-priority task.
8. Continue execution.

Do not stop after producing a plan.

Do not stop after producing research reports.

Do not stop after creating the Core Skills.

Do not stop after importing external skills.

Do not stop after implementing the first working version.

Continue improving the project until the initial release acceptance criteria are met.

If a task is blocked:
- Record the blocker.
- Investigate alternatives.
- Continue with independent tasks.
- Return to the blocked task when possible.

Do not repeatedly redo completed work without a technical reason.

# 5. AUTOMATIC GIT COMMIT AND PUSH

The project owner explicitly authorizes automatic Git commits and pushes to the configured project remote.

You MUST manage Git throughout development.

## Normal Git Workflow

After a meaningful and verified set of changes:

1. Inspect `git status`.
2. Review the actual diff.
3. Check for secrets and sensitive information.
4. Check for accidental generated files and unrelated user changes.
5. Run relevant tests.
6. Create a descriptive commit.
7. Push to the configured project branch.
8. Verify that the push succeeded.
9. Record the commit hash and result in project progress records.

Use clear commit messages.

Prefer small, logical commits rather than one enormous commit.

## Automatic Push Authorization

You do NOT need to ask the project owner before:
- Creating normal project commits.
- Pushing verified project commits.
- Updating the project branch through ordinary fast-forward pushes.

If a push fails:
- Inspect the reason.
- Resolve ordinary non-destructive issues.
- Retry when safe.
- Report unresolved conflicts.

## Git Safety Restrictions

Automatic push authorization does NOT authorize:

- Force pushing.
- Rewriting published Git history.
- Deleting remote branches.
- Resetting or discarding existing user work.
- Overwriting unrelated work.
- Publishing secrets, credentials, private keys, or personal data.
- Publishing unreviewed third-party material.
- Bypassing security or license checks.

If a non-fast-forward conflict requires destructive history changes, stop and request approval.

Never commit secrets or sensitive files.

Ensure `.gitignore` and secret scanning controls are appropriate.

Do not modify public repository settings or change repository visibility.

# 6. APPROVAL POLICY

Routine development and authorized Git commits/pushes are pre-approved.

Still require explicit approval for:
- Destructive database operations.
- Deleting important existing user data.
- Destructive system-level changes.
- Running unknown high-risk external scripts.
- Security testing against real targets without authorization.
- Expanding security assessment scope.
- Exposing confidential information.
- Force pushing or rewriting published history.
- Deleting remote branches.
- Changing public repository settings or visibility.
- Actions outside the project objectives.

When approval is required, explain the action, reason, affected resources, risks, and alternatives.

Do not stop unrelated safe work while waiting for approval.

# 7. TOKEN AND CONTEXT EFFICIENCY

Avoid wasting context and tokens.

- Do not repeatedly read the entire `MASTER PROMPT.md`.
- Treat it as the primary project specification.
- Maintain concise project control files.
- Use progressive disclosure.
- Load only the skills and references relevant to the current task.
- Avoid duplicating instructions across files.
- Summarize completed work in persistent checkpoints.
- Reuse verified research and previous test results.
- Do not repeat expensive research without a reason.

Maintain:
- `PROJECT.md`
- `SCOPE.md`
- `ROADMAP.md`
- `STATUS.md`
- `DECISIONS.md`

Update them when project state changes.

# 8. DEFINITION OF COMPLETION

The project is not complete merely because files and directories exist.

Completion requires evidence that:
- The source audit has been performed.
- Selected external skills have been accounted for.
- Licensing and attribution have been reviewed.
- Core Skills are functional and tested.
- Skill architecture is documented.
- Domain Skills have meaningful implementations.
- Universal Core functionality is implemented or clearly scoped.
- Platform adapters are tested where environments permit.
- Model routing uses actual supported mechanisms.
- Quality gates are operational.
- Representative workflows have been tested.
- Documentation is complete and usable.
- Critical defects have been resolved.
- Known limitations are documented.
- Independent review has been completed.
- GitHub contains the verified project changes.

Distinguish between:
- Verified
- Partially Verified
- Untested
- Unsupported
- Blocked
- Planned

Never fabricate completion or test results.

# 9. CONTINUOUS MAINTENANCE

After reaching the initial release-ready state:

- Review outstanding roadmap items.
- Improve existing skills when evidence supports improvements.
- Add new capabilities when meaningful gaps are identified.
- Update source integrations responsibly.
- Maintain compatibility documentation.
- Add regression tests.
- Improve developer experience.
- Maintain documentation and project status.

Continue with the next meaningful project improvement when safe and feasible.

Do not create meaningless changes just to keep working.

Do not run endless loops or claim to work in the background after the execution environment has stopped.

If execution is interrupted, leave a complete checkpoint so the next session can resume without repeating completed work.

# 10. FINAL REPORTING

At each major milestone, report:
- Completed work
- Files created or modified
- Research findings
- Tests executed
- Actual test results
- Git commit hash
- Push status
- Remaining issues
- Current phase
- Next action

At the end of the initial implementation, produce a comprehensive final report with:
- Repository architecture
- Skills inventory
- ADOPT / CUSTOMIZE / EXTEND / CREATE statistics
- License and attribution status
- Core capabilities
- Platform compatibility matrix
- Test evidence
- Known limitations
- GitHub commit history
- Remaining roadmap

# 11. FIRST ACTION

Begin immediately with Phase 0 — Repository Inspection.

Then proceed through the complete roadmap.

Work autonomously within the authorized scope.

Build, test, review, improve, commit, and push verified changes.

**Do not wait for the user to approve routine work.**

**Do not stop at planning.**

**Do not stop at the first implementation.**

**Continue until the initial release acceptance criteria are satisfied.**

TACHIBANA AGENT WORKBENCH

One Ecosystem. Multiple Models. Multiple Platforms. Reusable Capabilities. Verified Results.