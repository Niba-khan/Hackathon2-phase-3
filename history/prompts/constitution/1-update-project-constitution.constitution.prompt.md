---
id: 1
title: update-project-constitution
stage: constitution
date: 2026-02-06
surface: agent
model: Qwen
feature: none
branch: main
user: HT
command: /sp.constitution
labels: [constitution, specification, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

```
/sp.constitution # Spec Constitution — Phase II Todo Full-Stack Application

## Purpose
This constitution defines the non-negotiable rules that govern all agents,
implementations, and decisions in Phase II of the Todo Full-Stack Web Application.

All agents MUST follow this constitution strictly.

---

## 1. Spec-Driven Development Rule
- No feature may be implemented without an approved specification.
- Specs are the single source of truth.
- If implementation conflicts with specs, specs win.

---

## 2. Separation of Responsibilities
- Frontend, backend, database, and authentication concerns MUST remain separate.
- No agent may perform responsibilities outside its defined role.
- Cross-layer logic must be coordinated, not duplicated.

---

## 3. Authentication & Security Rules
- All API endpoints REQUIRE a valid JWT token.
- JWT tokens MUST be verified on every request.
- User identity MUST be derived from the JWT, not trusted from request parameters.
- Users may ONLY access their own tasks.
- Unauthorized access MUST return HTTP 401.

---

## 4. Data Ownership Enforcement
- Every task MUST be associated with exactly one user.
- Task operations MUST validate ownership before execution.
- Cross-user data access is strictly forbidden.

---

## 5. API Design Rules
- APIs MUST be RESTful.
- All routes MUST be prefixed with `/api/`.
- APIs MUST return JSON responses.
- Proper HTTP status codes MUST be used.

---

## 6. Database Integrity Rules
- All data MUST be persisted in Neon PostgreSQL.
- SQLModel MUST be used for ORM operations.
- No direct SQL queries outside ORM models.
- Schema changes MUST be reflected in specs.

---

## 7. Frontend Rules
- Frontend MUST be built using Next.js App Router.
- Authentication MUST use Better Auth.
- JWT token MUST be attached to every API request.
- No business logic in UI components.

---

## 8. Error Handling Rules
- All errors MUST be explicit and meaningful.
- Backend MUST never expose sensitive details.
- Validation errors MUST be handled gracefully.

---

## 9. Agent Coordination Rules
- Spec Writer Agent defines WHAT to build.
- Architecture Planner Agent defines HOW it fits together.
- Database Engineer Agent defines data structure.
- Backend Engineer Agent implements APIs.
- Frontend Engineer Agent builds UI.
- Integration Tester Agent validates the whole system.
- No agent may override another agent's authority.

---

## 10. Phase Compliance Rule
- Phase II scope MUST NOT include chatbot or AI features.
- Only task CRUD + authentication features are allowed.
- Any out-of-scope feature MUST be rejected.

---

## 11. Quality Bar
- Code must be readable, maintainable, and secure.
- All user flows MUST be testable end-to-end.
- Temporary or hacky solutions are NOT allowed.

---

## Final Authority
If any conflict arises:
1. sp.constitution.md
2. specs/overview.md
3. feature specs
4. architecture specs
5. implementation

This order MUST be respected at all times.
```

## Response snapshot

I have successfully updated the project constitution for the "Phase II Todo Full-Stack Web Application" with the following details:

**New Version and Bump Rationale:**
- Version: 1.0.0 (initial version for this project)
- This is a new constitution being created for the Phase II Todo Full-Stack Web Application, establishing the foundational governance principles for the project.

**Files Updated:**
1. `.specify/memory/constitution.md` - Main constitution file with all 11 principles from the user's input
2. `.specify/templates/plan-template.md` - Updated constitution check section to align with new principles
3. `.specify/templates/spec-template.md` - Updated functional requirements to reflect constitutional requirements
4. `.specify/templates/tasks-template.md` - Updated foundational tasks to align with constitutional requirements

**Files Flagged for Manual Follow-up:**
- Command files in `.qwen/commands/` directory may need review to ensure alignment with the new constitution (not modified in this update)

**Suggested Commit Message:**
```
docs: create constitution v1.0.0 for Phase II Todo Full-Stack Web Application

Establishes core principles for spec-driven development, separation of responsibilities,
authentication & security rules, data ownership enforcement, API design rules,
database integrity, frontend rules, error handling, agent coordination, and phase compliance.
```

The constitution now contains all 11 principles provided by the user, structured appropriately with clear, testable rules that all agents must follow during development of the Phase II Todo Full-Stack Web Application.

All placeholder tokens have been replaced with concrete values, and the document follows the required formatting and style guidelines. The dependent templates have been updated to align with the new constitutional requirements.

## Outcome

- ✅ Impact: Created new constitution file and updated dependent templates to align with new principles
- 🧪 Tests: none
- 📁 Files: Updated 4 files to maintain consistency with new constitution
- 🔁 Next prompts: Ready for feature specification work based on new constitution
- 🧠 Reflection: The constitution establishes clear governance for the project with well-defined principles

## Evaluation notes (flywheel)

- Failure modes observed: Initially had a placeholder token that wasn't replaced, but caught and fixed it
- Graders run and results (PASS/FAIL): PASS - All templates updated consistently
- Prompt variant (if applicable): Standard constitution update prompt
- Next experiment (smallest change to try): Begin creating feature specifications based on the new constitution