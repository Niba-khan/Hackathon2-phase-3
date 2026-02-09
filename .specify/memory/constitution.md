<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All principles and sections
Removed sections: None
Templates requiring updates: 
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated  
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->

# Phase II Todo Full-Stack Web Application Constitution

## Core Principles

### Spec-Driven Development Rule
No feature may be implemented without an approved specification. Specs are the single source of truth. If implementation conflicts with specs, specs win.

### Separation of Responsibilities
Frontend, backend, database, and authentication concerns MUST remain separate. No agent may perform responsibilities outside its defined role. Cross-layer logic must be coordinated, not duplicated.

### Authentication & Security Rules
All API endpoints REQUIRE a valid JWT token. JWT tokens MUST be verified on every request. User identity MUST be derived from the JWT, not trusted from request parameters. Users may ONLY access their own tasks. Unauthorized access MUST return HTTP 401.

### Data Ownership Enforcement
Every task MUST be associated with exactly one user. Task operations MUST validate ownership before execution. Cross-user data access is strictly forbidden.

### API Design Rules
APIs MUST be RESTful. All routes MUST be prefixed with /api/. APIs MUST return JSON responses. Proper HTTP status codes MUST be used.

### Database Integrity Rules
All data MUST be persisted in Neon PostgreSQL. SQLModel MUST be used for ORM operations. No direct SQL queries outside ORM models. Schema changes MUST be reflected in specs.

## Frontend Rules
Frontend MUST be built using Next.js App Router. Authentication MUST use Better Auth. JWT token MUST be attached to every API request. No business logic in UI components.

## Quality and Error Handling Rules
All errors MUST be explicit and meaningful. Backend MUST never expose sensitive details. Validation errors MUST be handled gracefully. Code must be readable, maintainable, and secure. All user flows MUST be testable end-to-end. Temporary or hacky solutions are NOT allowed.

## Governance
Agent Coordination Rules: Spec Writer Agent defines WHAT to build. Architecture Planner Agent defines HOW it fits together. Database Engineer Agent defines data structure. Backend Engineer Agent implements APIs. Frontend Engineer Agent builds UI. Integration Tester Agent validates the whole system. No agent may override another agent's authority. Phase Compliance Rule: Phase II scope MUST NOT include chatbot or AI features. Only task CRUD + authentication features are allowed. Any out-of-scope feature MUST be rejected. Final Authority: If any conflict arises: 1. sp.constitution.md 2. specs/overview.md 3. feature specs 4. architecture specs 5. implementation. This order MUST be respected at all times.

**Version**: 1.0.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-06