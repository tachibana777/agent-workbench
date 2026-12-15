# Task Orchestrator

## Purpose
Prepare a task by classifying its domain, producing a bounded plan, and selecting a runtime-configured route.

## Trigger
Use for multi-step work requiring planning and verification.

## Inputs and outputs
Input is a plain-language objective. Output is a `Task`, `Plan`, and `Route` JSON contract.

## Workflow
Inspect objective → classify → plan → route → hand off to a verified adapter → verify results.

## Verification
Run the structural validator and the package test suite in an environment with Python enabled.

## Safety and limitations
This skill does not authorize security testing, arbitrary command execution, or claims of provider compatibility.

## References and license
Original work in this repository; MIT. Concepts were informed by the source audit in `docs/research/source-audit.md`.
