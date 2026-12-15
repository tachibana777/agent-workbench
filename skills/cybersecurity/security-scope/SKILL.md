# Security Scope Guard

## Purpose
Validate authorization and boundaries before security assessment work.

## Required inputs
Owner authorization, exact targets, allowed techniques, time window, data-handling rules, and stop conditions.

## Workflow
Validate scope → reject missing authorization → choose non-destructive checks → preserve evidence → report limitations.

## Safety
This skill never grants authorization and must not be used to access real targets without explicit permission.

## References and license
Original work; MIT.
