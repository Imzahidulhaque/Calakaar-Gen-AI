# CALAKAAR Gen AI — Software Requirements Specification

**Product:** CALAKAAR Business Brain
**Document status:** Draft for founder and pilot-customer validation
**Baseline:** Existing Streamlit prototype, inspected 22 December 2026

## 1. Purpose and product direction

CALAKAAR Business Brain is the first product in the CALAKAAR Gen AI ecosystem. It helps a small-business owner understand business data, obtain accurate and evidence-backed insights, and decide what to do next.

The product should build intelligence before expanding the ecosystem. The first release is focused on one business workspace, reliable file-based data analysis, Business DNA, and an assistant that explains validated results. Research, creative work, agents, integrations, and execution automation are later capabilities, not MVP dependencies.

### Product outcomes

- Let an owner import and validate sales and expense data without needing analytics expertise.
- Calculate repeatable business metrics using deterministic code.
- Explain results with their period, source, assumptions, and limitations.
- Let the owner correct business context and data before relying on recommendations.
- Preserve a traceable path from source records to insight and, later, to approved action and measured outcome.

## 2. Users and MVP scope

### Primary user

An owner or manager at a small business who needs practical answers from spreadsheets and may not know how to use a BI tool.

### Initial pilot hypothesis (not yet validated)

- **Segment:** Retail / e-commerce businesses.
- **First question:** “Which products or categories drive revenue?”
- **Reason for testing this first:** The current sample dataset contains product, region, units, and revenue fields, so it can support a narrow demonstration of revenue contribution.
- **Validation status:** This is a founder-selected hypothesis, not evidence of market demand or product-market fit. Interviews must establish how often owners need this answer, what data they use, what decisions it changes, and whether they would pilot or pay for a reliable solution.

### MVP use cases

1. Create or complete a business profile and goals.
2. Upload a sales or expense CSV, review validation findings, and confirm the import.
3. Review revenue, expenses, transaction counts, product/category performance, and trends.
4. Ask a question about the imported data and receive an answer grounded in calculated results.
5. View evidence, date range, data-quality caveats, and the calculation behind an important finding.
6. Export a basic report.

### In scope for the first sellable MVP

- Business onboarding and editable Business DNA.
- CSV ingestion, preview, validation, correction/rejection, and import status.
- Deterministic sales and expense analytics.
- Natural-language question interface over authorized, validated data.
- Evidence-linked insights and basic downloadable reports.
- Authentication and business-workspace data isolation before serving customer data.
- Basic operational error reporting and audit events for sensitive access and changes.

### Explicitly deferred

- Autonomous multi-agent teams or agents with write access.
- Sending messages, issuing refunds/payments, changing financial records, or deleting data.
- WhatsApp, social, CRM, accounting, or real-time integrations.
- External competitor monitoring and broad market research.
- Complex workflow scheduling, marketplace, enterprise APIs, or custom deployments.
- Production React/Next.js migration before Streamlit's fit is tested with pilots.

## 3. Product requirements

Requirements are labeled `MUST`, `SHOULD`, or `LATER`. MVP acceptance tests should be automated where practical and otherwise recorded as pilot test cases.

### 3.1 Business workspace and Business DNA

- **FR-01 — Business profile (MUST):** A user can create and edit a business profile containing name, industry, location, size/business model, goals, and preferences.
- **FR-02 — Business association (MUST):** Each persisted business-owned record is associated with a business workspace. A user can access only workspaces for which membership is authorized.
- **FR-03 — Data provenance (MUST):** Imported or manually entered business facts retain source, associated business, relevant date, and validation status where applicable. Estimated values must be distinguishable from recorded values.
- **FR-04 — Reviewability (MUST):** Users can review and correct Business DNA; generated content must not silently overwrite it.

### 3.2 Data ingestion and quality

- **FR-05 — CSV upload (MUST):** A user can upload a CSV and see its filename, detected columns, row count, date coverage when detectable, and a preview before import.
- **FR-06 — Validation report (MUST):** Before confirming an import, the system reports accepted and rejected rows, missing fields, invalid values, likely duplicates, detected/confirmed units and currency, and warnings.
- **FR-07 — Safe import (MUST):** An import is not committed until the user confirms its preview. A failed or rejected import must not partially overwrite previously accepted data.
- **FR-08 — Repeatable import handling (MUST):** The user is told when records may be duplicated. The system must not silently deduplicate ambiguous records or silently treat estimated values as actuals.
- **FR-09 — File controls (MUST):** Enforce configured upload size/type limits and reject malformed or empty files with a clear error. Limits and supported encodings must be documented in the UI.
- **FR-10 — Additional file formats (LATER):** Excel and PDF ingestion can be added after CSV workflows are validated.

### 3.3 Analytics and evidence

- **FR-11 — Deterministic calculations (MUST):** Core KPIs and groupings are calculated in application code/SQL, not invented by a language model.
- **FR-12 — Metric definitions (MUST):** Each metric has a documented definition, unit/currency, date basis, and null/duplicate handling.
- **FR-13 — Core analysis (MUST):** For supported imported data, show revenue and expense totals, transaction/record counts, product/category performance, and available time trends. Do not display a metric when required inputs are absent.
- **FR-14 — Filtered results (MUST):** Filters for supported date, region, and category fields update the displayed calculations and evidence consistently.
- **FR-15 — Evidence links (MUST):** Each important finding identifies its source/import, time period, applied filters, calculation or supporting records, and data limitations.
- **FR-16 — Data-quality visibility (MUST):** Missing, invalid, stale, or incomplete data relevant to an answer is disclosed rather than hidden behind a confident conclusion.
- **FR-17 — Recommendation tracking (SHOULD):** A user can save a recommendation with assumptions, approval state, and later outcome. This can follow the first analytics/assistant pilot.

### 3.4 Ask CALAKAAR and generated content

- **FR-18 — Natural-language questions (MUST):** A user can ask questions about the currently authorized and validated business data.
- **FR-19 — Grounded answer (MUST):** Answers use validated calculation results and retrieved context; material claims include evidence, date range, and limitations.
- **FR-20 — Honest uncertainty (MUST):** When the data cannot answer a question, the system says what is missing and does not invent a causal explanation.
- **FR-21 — Model boundary (MUST):** The model may explain or summarize verified results but may not change canonical business records or execute consequential actions.
- **FR-22 — Basic report (MUST):** A user can generate and download a report containing selected metrics, periods, sources, and caveats.
- **FR-23 — Report history (SHOULD):** Persist report metadata and allow a user to find prior reports after the initial MVP workflow is stable.
- **FR-24 — Provider abstraction (SHOULD):** AI calls go through a replaceable service boundary with timeouts, usage tracking, and configured spending limits.

### 3.5 Permissions, approval, and audit

- **FR-25 — Least privilege (MUST):** Users and future agents receive only the access required for their task.
- **FR-26 — Approval gate (MUST):** Any future consequential external action requires explicit human approval before execution. No external action is enabled in the initial MVP.
- **FR-27 — Audit events (MUST):** Record relevant access, data changes, import confirmation, approval decisions, and permitted execution results with actor and timestamp.
- **FR-28 — User data controls (SHOULD):** Provide a documented way to export and request deletion of workspace data before public launch.

## 4. Non-functional requirements

- **NFR-01 — Tenant isolation (MUST before customer pilot):** Every server-side read and write is scoped to an authorized business membership; frontend-supplied business identifiers are never trusted on their own.
- **NFR-02 — Secrets (MUST):** Credentials and model API keys are not committed to source control or exposed to the browser; use environment/deployment secret configuration.
- **NFR-03 — Transport and storage security (MUST before production):** Use encrypted transport and a documented storage encryption, backup, retention, and deletion approach appropriate to the deployment.
- **NFR-04 — Reliability (MUST):** Invalid input, unavailable AI providers, and storage failures produce visible errors and do not return success-shaped results.
- **NFR-05 — Reproducibility (MUST):** The documented dependency install and launch process works in a clean project environment; directly imported runtime dependencies are declared.
- **NFR-06 — Calculation correctness (MUST):** Given the same accepted input and filters, deterministic calculations return the same result. Test fixtures cover known totals, dates, missing values, and category aggregation.
- **NFR-07 — Explainability (MUST):** Users can identify source, calculation, period, and known limitations for important analytical outputs.
- **NFR-08 — Usability (MUST):** The main upload, review, and first-insight flow is understandable without BI terminology and gives clear next steps when data is insufficient.
- **NFR-09 — Resource-conscious prototype (SHOULD):** Keep local development suitable for the existing lightweight laptop setup; use hosted AI APIs rather than attempting to host a large model locally.
- **NFR-10 — Measured service targets (OPEN):** Agree response-time, file-size/row-count, availability, retention, backup-recovery, and AI-cost targets with pilot users and deployment choices before production sizing. Do not claim service levels until measured.

## 5. Data and initial architecture

### Initial logical entities

| Entity | Purpose |
|---|---|
| `users` | Authenticated identities and account status |
| `businesses` | Workspace identity and settings |
| `memberships` | User-to-business roles and permissions |
| `business_profiles` | Editable Business DNA and goals |
| `products` | Optional product/service reference data |
| `customers` | Customer records or segments where needed and authorized |
| `transactions` | Accepted sales/order records |
| `expenses` | Accepted expense records |
| `uploaded_files` | File metadata, source, validation/import status |
| `insights` | Finding, period, evidence references, assumptions |
| `recommendations` | Proposed action and decision/outcome state |
| `approvals` | Approver, decision, and timestamp for gated actions |
| `audit_logs` | Sensitive access and business actions |
| `reports` | Generated report metadata and history |

Use a `business_id` association for business-owned entities and enforce membership checks in the data-access layer. Begin with SQLite for a single-user/local prototype if suitable; select the production database before multi-customer deployment. Do not create speculative tables or integrations before a validated use case needs them.

### Proposed component boundaries

1. **Streamlit UI:** onboarding, upload/review, analytics, Ask CALAKAAR, and report screens.
2. **Application services:** import validation, business-context retrieval, analytics, report assembly, and authorization.
3. **Calculation layer:** deterministic, tested metric functions.
4. **AI gateway:** optional provider adapter that receives only the minimum authorized, validated context needed to explain results.
5. **Persistence and file storage:** repository boundary, initially lightweight/local where appropriate; production storage choice remains a deployment decision.
6. **Evidence and audit:** links results to source/import/calculation and records relevant changes.

Keep the existing Streamlit app as the prototype interface. A separate React/Next.js frontend and FastAPI API are later scale/UX decisions, not prerequisites to prove the first workflow.

## 6. MVP acceptance journey

Given a business owner with an authorized workspace:

1. They enter and save a business profile and goal.
2. They upload a supported CSV.
3. The app previews the file and reports quality issues before changing accepted records.
4. They confirm a valid import; the application records its source and status.
5. The app calculates revenue, record count, and product/category performance from accepted rows.
6. They ask which products performed best.
7. CALAKAAR returns a result matching the deterministic calculation and shows the period, source, filters, and data caveats.
8. If data is insufficient to explain why revenue changed, CALAKAAR reports that limitation rather than asserting an unsupported cause.
9. They download a report containing the selected results and their evidence.

The MVP is not accepted for customer use until workspace access checks, import safety, calculation fixtures, and the journey above pass.

## 7. Current-project audit (read-only baseline)

Inspected the project entry point, all six current page modules, the shared data utility, requirements, Streamlit theme configuration, and sample dataset. This is a source review, not a penetration test or production-readiness certification.

### What exists

- A Streamlit multipage app in `app.py` with Dashboard, Business Intelligence, Generative AI, Research & Strategy, Creative Intelligence, and Business Automation pages.
- CSV upload on the Dashboard, a downloadable sample dataset, and a shared `utils/data.py` helper using pandas.
- Basic CSV checks for empty input, unnamed headers, and duplicate column names.
- Dashboard total/count/missing-value summaries and date/category charts.
- Region/category filtering and filtered totals on the BI page.
- Generative AI, research, creative, and automation screens that produce template/preview outputs from current data or form values.
- A sample sales CSV and a small Streamlit theme configuration.

### Important gaps and risks

1. **No persistent business domain:** Active data and source name live in Streamlit session state; there is no Business DNA, database model, business workspace, membership, or durable import history.
2. **No authentication or tenant boundary:** No user identity, authorization, roles, or business-level data isolation is present. The prototype must not be treated as safe for multiple customers or sensitive business data.
3. **Import is only a session-level review-and-confirm workflow:** The Dashboard previews CSV contents and replaces the active session dataset only after confirmation. There is no explicit field mapping, comprehensive quality report, correction UI, durable import history, or rollback model.
4. **Analytics are heuristic:** Measure/category/date columns are selected by name/type heuristics. The app has no explicit metric dictionary, currency/unit confirmation, or validated expense model.
5. **Ask CALAKAAR is not connected to an AI model:** It currently calculates a focused product/category comparison deterministically and shows the leading group, its recorded value, and share of the total. It does not yet support general questions, broader metric definitions, or AI explanations.
6. **Research and creative pages are not research/model services:** Their outputs are static prompts/templates and do not establish external evidence or model-generated content.
7. **Automation is export-only:** It previews and downloads JSON; it does not schedule, execute, obtain approvals, or record outcomes. This is appropriate to keep as a preview, but must not be represented as active automation.
8. **No evidence lineage or report history:** Results are not persisted with source, filters, calculation details, or decision outcomes.
9. **Dependency reproducibility:** Direct runtime dependencies are pinned in `requirements.txt`; a fresh Python 3.13 environment installed them successfully and passed `pip check`.
10. **Engineering baseline:** A Git checkpoint, setup README, and focused data utility tests are now present. Expand test coverage with each new import and analytics behavior.

### Audit boundaries

The source inspection does not establish whether the two 404s observed in the open browser are caused by app code, Streamlit assets, or the local serving environment. Diagnose them separately before treating them as a product defect. No credentials, external integrations, production deployment, or live customer data were inspected.

## 8. Implementation plan

Work in dependency order. A phase is complete only when its exit check passes; calendar targets are provisional and should follow pilot evidence.

### Phase 0 — Preserve and establish a baseline

- Create a Git repository/checkpoint without replacing existing files.
- Record current launch steps, dependency versions, and known behavior.
- Add a README with setup/run instructions and a minimal test command.
- Declare directly imported dependencies explicitly; verify a clean environment can launch the current app.
- Add focused tests for current shared data parsing and known sample-data totals.

**Progress:** The Git checkpoint, README, pinned dependencies, and focused data tests are in place. A fresh Python 3.13 environment installed the dependencies, passed the tests and `pip check`, and launched the app successfully.

**Exit:** Existing pages still run from a clean setup; baseline is recoverable and tests pass.

### Phase 1 — Business Brain foundation

- Validate or revise the selected retail/e-commerce pilot hypothesis with business-owner interviews; confirm the recurring question, representative dataset shape, and provisional data-retention/security expectations.
- Define Business DNA fields and metric definitions with a pilot owner.
- Add a small persistence/repository layer and business profile flow, beginning with a single local workspace if appropriate.
- Keep authorization behind a clear boundary so multi-user authentication can be added without trusting UI state.

**Exit:** A profile persists across app restarts and can be reviewed/edited; no speculative ecosystem modules are introduced.

### Phase 2 — Safe CSV ingestion and deterministic analytics

- Add upload preview, explicit field mapping where heuristics are uncertain, validation report, correction/rejection path, and explicit import confirmation.
- Store import metadata and accepted records without replacing prior data on failed imports.
- Implement tested sales/expense metric functions and filters with documented units, dates, and null behavior.
- Show data-quality caveats and trace each metric to an import and calculation.

**Exit:** Known test datasets produce expected results; repeated imports and invalid files do not silently corrupt accepted data.

### Phase 3 — Evidence-backed Ask CALAKAAR

- Implement question-to-supported-analysis routing for a small, explicit set of metrics/questions.
- Retrieve authorized context and validated calculation results; have the AI service explain only those results.
- Add evidence, limitations, provider timeout/error handling, usage/cost logging, and configurable spending guardrails.
- Add refusal/clarification behavior when the data does not answer the question.

**Exit:** A fixed evaluation set meets agreed calculation accuracy and unsupported-claim thresholds; provider failure is explicit and does not fabricate an answer.

### Phase 4 — Reports and decision tracking

- Generate basic downloadable reports from verified metrics with source, period, filters, and caveats.
- Add persisted report metadata and, after user validation, recommendation/approval/outcome records.
- Keep all consequential actions approval-gated and disabled until a separately reviewed workflow exists.

**Exit:** Pilot owners can use a report to review a real decision and record its outcome without losing evidence lineage.

### Phase 5 — Pilot validation and product hardening

- Observe real use with a small number of businesses and document data/setup friction.
- Measure time to first useful insight, calculation errors, unsupported claims, repeat use, and willingness to pay.
- Complete workspace authorization, backup/restore, export/deletion, rate/cost controls, and security review before broad customer rollout.
- Decide from evidence whether to improve Streamlit or begin a production frontend/API transition.

**Exit:** Pilot evidence supports a focused, repeatable use case and the selected production plan has explicit security, operations, and cost targets.

### Later ecosystem work

Only after the Business Brain workflow is reliable and used repeatedly: research/strategy services, Growth Studio, specialist read-only agents, scheduled reports, integrations, and finally approved workflow execution. Each addition requires a customer-validated use case, permission model, evidence path, and measurable exit test.

## 9. Risks, controls, and open decisions

| Risk / decision | Required treatment |
|---|---|
| Incorrect or incomplete business data | Preview, quality report, correction, explicit confirmation, visible limitations |
| Unsupported AI conclusions | Deterministic metrics, evidence-linked outputs, evaluation set, uncertainty language |
| Cross-business data exposure | Server-side membership enforcement and isolation tests before multi-customer use |
| Accidental external action | No execution in MVP; approval and audit gates before any later action |
| Model/API cost or outage | Usage budgets, timeouts, provider boundary, explicit failure behavior |
| Scope expansion | One pilot industry and recurring customer problem before adding engines |
| Data retention and deletion obligations | Decide policy and deployment controls before accepting customer data |
| Retail/e-commerce pilot fit | Validate the selected segment and question in owner interviews; the sample CSV is only a demo fixture |
| Currency and units | Confirm per business/import; do not assume the sample data's currency |
| Database and hosting | Choose when persistence, team access, and pilot deployment needs are known |
| Performance and file limits | Set measurable targets from representative pilot data before production sizing |

## 10. Immediate next actions

1. **Done:** Create a Git checkpoint of the current app (`948b113`).
2. Interview retail/e-commerce business owners to validate or revise the selected segment and product-revenue question; use [the pilot discovery guide](./pilot_discovery_guide.md).
3. Fix the current brief's incorrect total wording before relying on or demoing that output.
4. Add clean setup instructions, direct dependencies, and a small test baseline.
5. Implement the review-confirm CSV import and deterministic metrics before connecting an AI model.
6. Validate the SRS requirements and open decisions with the first pilot owner.
