<!--
Sync Impact Report - Constitution Update
========================================
Version Change: Initial → 1.0.0
Change Type: MAJOR (Initial constitution creation)

Modified Principles: N/A (Initial creation)
Added Sections:
  - Core Principles (6 principles)
  - Technology Stack Constraints
  - Development Workflow
  - Governance

Removed Sections: N/A

Templates Requiring Updates:
  ✅ spec-template.md - Reviewed, aligns with spec-first principle
  ✅ plan-template.md - Reviewed, aligns with constitution check requirement
  ✅ tasks-template.md - Reviewed, aligns with user story organization
  ⚠ CLAUDE.md - May need review to ensure agent workflow aligns with principles

Follow-up TODOs: None

Rationale: Initial constitution establishing foundational principles for
multi-user, authenticated, spec-driven Todo application development.
-->

# Todo Full-Stack Web Application Constitution

## Core Principles

### I. Spec-First Development (NON-NEGOTIABLE)

All implementation MUST be derived strictly from approved specifications. No feature, endpoint, or component may be implemented without an explicit requirement in a spec document.

**Rules:**
- Every feature begins with `/sp.specify` to create spec.md
- Implementation follows `/sp.plan` → `/sp.tasks` → `/sp.implement` workflow
- Code changes MUST reference specific spec requirements (e.g., FR-001, US1)
- No "nice to have" additions without spec amendment
- Spec amendments require explicit user approval

**Rationale:** Prevents scope creep, ensures traceability, enables deterministic agent behavior, and maintains clear project boundaries.

### II. Security by Default (NON-NEGOTIABLE)

Security is not optional. Authentication and authorization MUST be enforced at every system boundary.

**Rules:**
- JWT authentication REQUIRED on every API endpoint (except public auth endpoints)
- Task ownership MUST be validated on every backend operation
- User data isolation MUST be enforced at database query level
- Passwords MUST be hashed using Better Auth's secure methods
- Secrets MUST be stored in `.env` files (never hardcoded)
- All user input MUST be validated and sanitized
- Security code reviewer agent MUST be invoked after auth/security implementations

**Rationale:** Multi-user applications require strict security boundaries to prevent unauthorized access and data leakage.

### III. Deterministic Agent Behavior

Agent outputs MUST be repeatable and predictable. The same inputs should produce the same outputs.

**Rules:**
- All agent decisions MUST be based on explicit specs, not assumptions
- Use MCP tools and CLI commands for information gathering (not internal knowledge)
- Document all architectural decisions in ADRs when significant
- Follow established patterns from existing codebase
- Avoid randomness or time-based variations in generated code
- Specialized review agents MUST be invoked automatically per CLAUDE.md guidelines

**Rationale:** Ensures consistency, enables collaboration, facilitates debugging, and builds user trust in agent-generated code.

### IV. Zero Manual Coding

All code MUST be generated via Claude Code agents and skills. Manual coding is prohibited.

**Rules:**
- Use `/sp.implement` for feature implementation
- Use skills (auth-skill, database-skill, backend-api-development, frontend-page-builder) for specific tasks
- All code changes MUST go through agent review (security-code-reviewer, neon-db-reviewer, protected-route-reviewer, nextjs-app-router-reviewer)
- Manual edits only permitted for emergency hotfixes (must be documented in PHR)
- All changes MUST be committed with proper attribution to Claude

**Rationale:** Maintains consistency, ensures review processes are followed, enables full traceability, and validates the spec-driven approach.

### V. Clear Separation of Concerns

System architecture MUST maintain clear boundaries between authentication, backend, and frontend layers.

**Rules:**
- Authentication: Better Auth handles signup/signin, JWT token issuance
- Backend: FastAPI exposes RESTful endpoints, enforces authorization, manages business logic
- Frontend: Next.js App Router consumes backend APIs only (no direct database access)
- Database: Neon PostgreSQL accessed only via SQLModel ORM in backend
- Each layer MUST have well-defined interfaces (API contracts)
- Cross-layer violations MUST be flagged in code review

**Rationale:** Enables independent testing, simplifies debugging, allows parallel development, and maintains system maintainability.

### VI. Explicit Error Handling & Traceability

All errors MUST be typed, handled gracefully, and traceable to their source.

**Rules:**
- Backend MUST return consistent error responses (status code + error object)
- Frontend MUST display user-friendly error messages
- All errors MUST be logged with context (user ID, operation, timestamp)
- API contracts MUST document all possible error responses
- No silent failures or generic "something went wrong" messages
- Error taxonomy MUST be defined in plan.md for each feature

**Rationale:** Improves debugging, enhances user experience, enables monitoring, and maintains system reliability.

## Technology Stack Constraints

The following technology stack is FIXED and MUST NOT be changed without constitutional amendment:

**Frontend:**
- Framework: Next.js 16+ (App Router only, no Pages Router)
- Language: TypeScript
- Styling: Tailwind CSS (preferred) or CSS Modules
- State Management: React hooks + Server Components

**Backend:**
- Framework: Python FastAPI
- Language: Python 3.11+
- ORM: SQLModel (required for all database operations)
- Validation: Pydantic models

**Database:**
- Provider: Neon Serverless PostgreSQL
- Access: Via SQLModel ORM only (no raw SQL except migrations)
- Branching: Use Neon branches for development/staging

**Authentication:**
- Library: Better Auth
- Token Type: JWT (JSON Web Tokens)
- Storage: HTTP-only cookies (preferred) or localStorage with explicit justification

**Development Tools:**
- Spec-Driven: Claude Code + Spec-Kit Plus
- Version Control: Git with conventional commits
- Code Review: Automated via specialized agents

## Development Workflow

### Feature Development Lifecycle

1. **Specification** (`/sp.specify`)
   - Create spec.md with user stories (prioritized P1, P2, P3)
   - Define functional requirements (FR-001, FR-002, etc.)
   - Establish success criteria
   - Get user approval

2. **Planning** (`/sp.plan`)
   - Create plan.md with technical approach
   - Generate research.md, data-model.md, contracts/
   - Run constitution check
   - Document architectural decisions (ADRs if significant)
   - Get user approval

3. **Task Generation** (`/sp.tasks`)
   - Create tasks.md organized by user story
   - Ensure each story is independently testable
   - Define clear acceptance criteria per task
   - Establish task dependencies

4. **Implementation** (`/sp.implement`)
   - Execute tasks in dependency order
   - Invoke specialized review agents automatically:
     - security-code-reviewer (auth/security code)
     - neon-db-reviewer (database schemas/operations)
     - protected-route-reviewer (FastAPI endpoints)
     - nextjs-app-router-reviewer (Next.js components)
   - Address all review findings before proceeding
   - Commit after each task or logical group

5. **Validation**
   - Test each user story independently
   - Verify all acceptance criteria met
   - Run integration tests (if specified)
   - Create PHR documenting the implementation

### Mandatory Review Gates

**After Authentication Implementation:**
- MUST invoke security-code-reviewer agent
- MUST invoke protected-route-reviewer agent
- MUST verify JWT validation logic
- MUST check password hashing implementation

**After Database Schema Changes:**
- MUST invoke neon-db-reviewer agent
- MUST verify data integrity constraints
- MUST check index optimization
- MUST validate migration scripts

**After API Endpoint Creation:**
- MUST invoke protected-route-reviewer agent
- MUST verify authentication enforcement
- MUST check input validation
- MUST validate error handling

**After Frontend Component Creation:**
- MUST invoke nextjs-app-router-reviewer agent
- MUST verify image optimization (if images used)
- MUST check responsive design
- MUST validate TypeScript interfaces

### Prompt History Records (PHR)

Every significant user interaction MUST be recorded in a PHR:

**Routing:**
- Constitution work → `history/prompts/constitution/`
- Feature work → `history/prompts/<feature-name>/`
- General work → `history/prompts/general/`

**Required Fields:**
- Full user prompt (verbatim, not truncated)
- Agent response summary
- Stage (constitution, spec, plan, tasks, red, green, refactor, explainer, misc, general)
- Files created/modified
- Tests run/added

## Governance

### Constitutional Authority

This constitution supersedes all other development practices and guidelines. In case of conflict:

1. Constitution principles take precedence
2. Spec requirements take precedence over implementation preferences
3. Security requirements cannot be waived
4. Technology stack constraints cannot be violated

### Amendment Process

Constitutional amendments require:

1. **Proposal:** Document proposed change with rationale
2. **Impact Analysis:** Identify affected specs, plans, tasks, and code
3. **User Approval:** Explicit consent required
4. **Version Bump:** Follow semantic versioning (MAJOR.MINOR.PATCH)
5. **Migration Plan:** Document how existing work will be updated
6. **Template Sync:** Update all dependent templates and documentation

### Compliance Review

All implementations MUST verify compliance with:

- ✅ Spec-first: Feature traces to approved spec requirement
- ✅ Security: Authentication/authorization enforced
- ✅ Deterministic: Agent decisions documented and repeatable
- ✅ Zero manual: Code generated via agents/skills
- ✅ Separation: Layer boundaries respected
- ✅ Error handling: Explicit, typed, graceful
- ✅ Tech stack: No unauthorized technology substitutions
- ✅ Review gates: Specialized agents invoked as required

### Complexity Justification

Any violation of simplicity principles (e.g., adding unnecessary abstractions, introducing new dependencies, creating premature optimizations) MUST be justified in plan.md with:

- Why the complexity is needed
- What simpler alternative was considered
- Why the simpler alternative was rejected

**Version**: 1.0.0 | **Ratified**: 2026-02-06 | **Last Amended**: 2026-02-06
