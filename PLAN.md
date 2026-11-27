# News on a Platter — Project Development Plan

## Status

This plan is the source of truth for future development sessions. Development must proceed one phase at a time. A phase is complete only when its deliverables, acceptance criteria, tests, and documentation updates are complete and reviewed.

## Product objective

Build a production-deployable personalized news intelligence platform that:

1. Ingests news from RSS feeds.
2. Filters articles according to a user's selected sources and topics.
3. Extracts structured facts from articles with an LLM.
4. Builds event and causal graphs from extracted facts.
5. Derives downstream implications and reasoning paths.
6. Determines which implications matter to a specific user.
7. Presents concise, explainable analysis through a web dashboard.
8. Delivers personalized briefings by email on a user-configured schedule.
9. Demonstrates strong data-engineering practices for job applications.

The product should reduce information overload and help users identify timely decisions, risks, and opportunities.

## Approved technology choices

- Frontend: Next.js, React, TypeScript, and Tailwind CSS.
- Backend: Python and FastAPI.
- Database: PostgreSQL only for the MVP.
- LLM: OpenAI GPT-6 Luna (`gpt-6-luna`) with reasoning effort initially set to `none`.
- Background processing: Celery with Redis.
- Email: Direct Gmail SMTP using `smtp.gmail.com:587` with STARTTLS.
- Hosting: Vercel for the frontend and Railway for the backend, worker, PostgreSQL, and Redis services.
- Local development: Docker Compose.

## Approved product scope

- The MVP uses one seeded demo user.
- Data structures and APIs must be multi-user safe using `user_id` ownership boundaries.
- Authentication is deferred until after the core vertical slice works, but service and repository methods must enforce ownership boundaries.
- User feedback functionality is excluded from the MVP.
- Users primarily see personalized news analysis, not raw technical graphs.
- A simplified, optional causal reasoning-path visualization may be shown as an advanced explanation feature.
- A causal graph is generated for every processed article.
- Deterministic event clustering is used initially.
- Email frequency and delivery time are configurable by the user.
- The first version uses a limited set of curated RSS feeds and controlled topics.

## Architecture principles

Keep the existing separation:

```text
API routes -> services -> repositories
```

Long-running work must run asynchronously:

```text
scheduled jobs / workers -> services -> repositories
```

The LLM is used for structured extraction and explanation. Deterministic application code is responsible for deduplication, event clustering, graph validation, relevance scoring, ownership, retries, and state transitions.

The analytical pipeline is:

```text
RSS ingestion
  -> normalization and deduplication
  -> factual extraction
  -> article-local causal graph
  -> deterministic event clustering
  -> cross-event graph linking
  -> global implications
  -> user relevance scoring
  -> briefing and email delivery
```

Every output must remain traceable to one or more source articles. Facts, inferred relationships, global implications, personalized implications, and suggested actions must be represented as separate layers.

## Causal graph design decision

An article-local graph is generated for every article to explain how a reported event may propagate into downstream consequences. The graph must distinguish explicit evidence from inferred relationships and retain confidence scores.

A per-article graph alone cannot infer across news events. Cross-event inference requires stable canonical entities, event clustering, entity resolution, shared graph storage, and cross-article relationships. The MVP therefore uses:

1. Article-local causal graphs for every article.
2. Deterministic clustering of related articles into canonical events.
3. Stable shared entities and concepts for limited cross-event links.
4. No broad causal forecasting or claims of proven causation.

Use language such as `potential downstream implication`, `inferred relationship`, and `confidence`. Do not present generated relationships as established facts.

## Definition of deterministic event clustering

Deterministic clustering means the same input articles produce the same cluster assignment without relying on an unpredictable LLM decision.

The initial clustering rules use:

- Canonical URL deduplication.
- Normalized title similarity.
- Shared key actors and entities.
- Shared event type and topic.
- A publication-time window.

For example, two articles about the same company announcing the same semiconductor plant, within the same time window and with overlapping entities, receive the same `event_id`. Embeddings and vector search are deferred until rule-based clustering proves insufficient.

## Phases

### Phase 1 — Product and data-contract foundation

#### Objectives

Define the MVP behavior, domain vocabulary, API contracts, and persistence model before implementing features.

#### Tasks and subtasks

- Define the MVP user journey.
- Define user profile and preference fields: sources, topics, location, profession, industry, interests, and goals.
- Define article, event, extracted fact, causal graph, reasoning path, global implication, personalized insight, suggested action, briefing, and delivery entities.
- Define analysis states: `queued`, `processing`, `completed`, and `failed`.
- Define API request and response schemas.
- Add score constraints from `0.0` to `1.0`.
- Define source, evidence, model-version, and prompt-version traceability.
- Define retry, failure, and idempotency semantics.

#### Expected deliverables

- Approved MVP scope.
- PostgreSQL entity and relationship design.
- API contract design.
- Domain model definitions.
- Analysis state transition design.
- Traceability design.

#### Dependencies

- Approved MVP scope.
- PostgreSQL selection.
- Decision to defer authentication until after the core vertical slice.

#### Acceptance criteria

- Every MVP user journey has defined API and persistence requirements.
- Every LLM output has a validated schema.
- Every personalized insight can be traced to source articles.
- Core entities no longer depend on local JSON files.
- Invalid states and retry behavior are documented.

#### Testing requirements

- Pydantic validation tests for request and response schemas.
- Invalid score-range tests.
- Invalid article, path, implication, and user-reference tests.
- Migration tests once migrations exist.

### Phase 2 — Backend foundation and PostgreSQL persistence

#### Objectives

Replace local JSON and import-time database behavior with reliable PostgreSQL persistence.

#### Tasks and subtasks

- Add validated environment-based settings.
- Configure database, OpenAI, frontend-origin, queue, and Gmail SMTP settings.
- Add PostgreSQL connection management.
- Add an ORM or equivalent persistence layer.
- Add Alembic migrations.
- Implement repositories for users, preferences, feeds, articles, events, analysis runs, insights, digest settings, and delivery logs.
- Remove hard-coded MongoDB connection behavior.
- Replace file-based profile and article persistence.
- Add health and readiness endpoints.
- Add structured logging, request correlation IDs, and safe error responses.

#### Expected deliverables

- PostgreSQL schema and migrations.
- Repository implementations.
- Configuration module.
- Database health checks.
- Initial backend test fixtures.

#### Dependencies

- Phase 1 data model.
- PostgreSQL development instance.
- ORM and migration-tool selection.

#### Acceptance criteria

- The backend starts without depending on the process working directory.
- Database configuration is environment-based.
- Profiles and articles can be created, read, updated, and queried from PostgreSQL.
- Database failures produce safe API errors.
- No secrets or credentials are committed.
- Health endpoints distinguish application health from database readiness.

#### Testing requirements

- Repository CRUD tests.
- Transaction rollback tests.
- Migration-up and migration-down tests.
- Database connection-failure tests.
- API 404 and validation tests.
- Tests use isolated databases or fixtures.

### Phase 3 — RSS ingestion and article normalization

#### Objectives

Create a repeatable, bounded, and idempotent ingestion pipeline.

#### Tasks and subtasks

- Create a database-backed feed registry.
- Implement RSS polling with timeouts and retries.
- Validate source and topic selections.
- Parse title, URL, summary, publication time, source, and topic.
- Normalize article URLs.
- Deduplicate by canonical URL, normalized title, and content hash.
- Extract article text with a bounded download size.
- Reject unsupported or unsafe content.
- Store ingestion status and error details.
- Preserve source attribution and original URLs.
- Add RSS and HTML fixtures.

#### Expected deliverables

- Ingestion service.
- Feed and article repositories.
- Normalized article schema.
- Deduplication logic.
- Retry and failure tracking.
- Offline feed fixtures.

#### Dependencies

- Phase 2 persistence.
- Selected curated RSS sources.
- Article-extraction library.
- Network timeout and content-size policy.

#### Acceptance criteria

- The same article is not inserted twice.
- A failed feed does not crash the entire ingestion run.
- Invalid source and topic selections return validation errors.
- Article content is size-bounded.
- Articles retain source, URL, and publication-time traceability.
- Ingestion can be rerun safely.

#### Testing requirements

- RSS parsing with local fixtures.
- Duplicate article tests.
- Malformed-feed tests.
- Timeout and retry tests.
- Unsupported-URL tests.
- Article-extraction failure tests.
- No test depends on a live RSS feed.

### Phase 4 — LLM extraction and analysis pipeline

#### Objectives

Implement structured LLM analysis with validation, persistence, retries, and cost controls.

#### Tasks and subtasks

- Refactor the LLM service into an injectable client abstraction.
- Load prompts using paths independent of the process working directory.
- Serialize bounded JSON inputs rather than Python `str()` output.
- Use GPT-6 Luna with reasoning effort initially set to `none`.
- Implement factual extraction.
- Generate a causal graph for every processed article.
- Validate graph node and edge references.
- Validate confidence values and reasoning paths.
- Implement global implication generation.
- Implement user personalization.
- Persist every pipeline stage separately.
- Add retries for transient LLM errors.
- Add idempotency so completed stages are not recomputed.
- Store prompt version, model, latency, token, and cost metadata.
- Add a per-run budget guard and fixture mode.

#### Expected deliverables

- Analysis service.
- Injectable LLM client.
- Stable prompt loader.
- Fact extraction workflow.
- Causal graph workflow.
- Implication and personalization workflow.
- Graph and output validation.
- Retry and budget-control logic.

#### Dependencies

- Phase 1 schemas.
- Phase 2 persistence.
- OpenAI API access.
- Final prompt contracts.
- $4 total development credit limit.

#### Acceptance criteria

- LLM outputs are validated before persistence.
- Invalid graphs are rejected or marked failed.
- Every output references its source article.
- Failed stages can be retried independently.
- Article and prompt sizes are bounded.
- No API keys, prompts, passwords, or full profiles are logged.
- Development can run using saved fixtures without live LLM calls.

#### Testing requirements

- Mock all OpenAI calls.
- Test valid and invalid structured outputs.
- Test malformed graph relationships.
- Test missing article references.
- Test retryable and non-retryable failures.
- Test prompt loading from different working directories.
- Test idempotent reprocessing.
- Test cost and article-count limits.

### Phase 5 — Relevance scoring and personalization

#### Objectives

Rank articles and implications according to user preferences using transparent, testable logic.

#### Tasks and subtasks

- Implement deterministic relevance scoring.
- Score topic, source, location, profession, industry, interests, goals, importance, confidence, freshness, and actionability.
- Add diversity rules to prevent repeated coverage of one event.
- Add minimum relevance thresholds.
- Store explanations for ranking decisions.
- Support an empty result when no meaningful implication exists.
- Exclude unsupported financial, medical, or legal advice.

#### Expected deliverables

- Relevance-scoring service.
- Personalization service.
- Ranking explanations.
- User-specific insight records.

#### Dependencies

- Phase 4 structured outputs.
- Phase 1 user-profile model.
- Defined scoring weights.

#### Acceptance criteria

- The same inputs produce the same ranking.
- Only insights above the relevance threshold are returned.
- Weak associations do not automatically generate actions.
- Personalized insights retain supporting article references.
- Users with incomplete profiles are handled safely.

#### Testing requirements

- Unit tests for every scoring component.
- Threshold boundary tests.
- Empty and partial-profile tests.
- Source and topic matching tests.
- Ranking-order tests.
- Tests excluding unsupported recommendations.

### Phase 6 — Background jobs and scheduled processing

#### Objectives

Move ingestion and analysis out of request handlers and support reliable scheduled execution.

#### Tasks and subtasks

- Configure Celery and Redis.
- Add Docker Compose services for backend, worker, PostgreSQL, and Redis.
- Implement tasks for feed ingestion, article extraction, LLM analysis, briefing generation, and email delivery.
- Add job status tracking.
- Add retries and dead-letter behavior.
- Add idempotency keys.
- Schedule feed polling.
- Schedule user digest generation.
- Add LLM concurrency, rate, and cost limits.
- Add worker monitoring logs.

#### Expected deliverables

- Celery worker.
- Redis queue and result configuration.
- Scheduled ingestion task.
- Scheduled digest task.
- Retry behavior.
- Job status API or administrative visibility.
- Docker Compose local development environment.

#### Dependencies

- Phases 2 through 5.
- Celery and Redis configuration.
- Local Docker installation.

#### Acceptance criteria

- API requests do not wait for multi-article analysis.
- Failed tasks retry without duplicating records.
- Worker restarts do not silently lose queued work.
- LLM concurrency and cost are bounded.
- Manual briefing generation returns a trackable job status.

#### Testing requirements

- Job success and failure tests.
- Retry tests.
- Duplicate-job tests.
- Queue integration tests using an isolated Redis instance.
- Worker restart tests where practical.

### Phase 7 — Frontend dashboard and user experience

#### Objectives

Replace the starter page with a usable personalized news product.

#### Tasks and subtasks

- Build the application shell.
- Build profile and preference setup.
- Add source and topic selection.
- Add personalized dashboard.
- Add article detail page.
- Add “why this matters” insight cards.
- Add source and confidence indicators.
- Add manual briefing generation.
- Add job progress, empty, loading, and failure states.
- Add optional simplified causal-path visualization.
- Hide raw graph complexity from the default user experience.
- Add responsive and accessible layouts.
- Connect to typed backend APIs.

#### Expected deliverables

- Profile setup screen.
- Preferences screen.
- Personalized dashboard.
- Article detail page.
- Optional causal reasoning-path view.
- Digest settings screen.
- Responsive application layout.

#### Dependencies

- Phase 5 personalization APIs.
- Phase 6 job-status APIs.
- Frontend component and graph-library selection.

#### Acceptance criteria

- The demo user can configure preferences without editing files.
- The user can generate and view a personalized briefing.
- Every insight links to supporting articles.
- The optional graph view distinguishes explicit and inferred relationships.
- Loading and failure states are clear.
- The UI works on desktop and mobile.
- The frontend never exposes OpenAI credentials.

#### Testing requirements

- Run frontend linting.
- Run TypeScript checks.
- Run the production build.
- Add browser smoke tests for profile setup, preference saving, dashboard loading, article detail, and briefing generation.
- Test API errors and empty results.

### Phase 8 — Gmail SMTP delivery and user scheduling

#### Objectives

Deliver personalized briefings by email at user-configured times and frequencies.

#### Tasks and subtasks

- Configure Gmail SMTP using environment variables.
- Use OAuth 2.0 or a Gmail app password; never store a normal Gmail password.
- Add user timezone.
- Add daily and selected-weekday frequency options.
- Add configurable send time.
- Build concise email templates.
- Add delivery status and failure logging.
- Add disable/unsubscribe behavior.
- Add delivery retry behavior.

#### Expected deliverables

- Gmail SMTP email service.
- Digest template.
- Digest settings API and UI.
- Timezone-aware scheduler.
- Delivery logs.
- Disable/unsubscribe control.

#### Dependencies

- Phase 6 scheduler.
- Demo Gmail account.
- Gmail SMTP credentials or OAuth configuration.
- Verified sender configuration.

#### Acceptance criteria

- The demo user can configure frequency and send time.
- Delivery respects the configured timezone.
- Failed deliveries are recorded and retryable.
- The email contains links to source articles.
- No user receives another user's analysis.
- Disabling delivery prevents future emails.

#### Testing requirements

- Mock SMTP calls.
- Test email content and links.
- Test timezone conversions.
- Test frequency and weekday selection.
- Test unsubscribe/disable behavior.
- Test delivery retries.

### Phase 9 — Authentication and multi-user readiness

#### Objectives

Add secure identity and authorization after the single-user vertical slice is stable.

#### Tasks and subtasks

- Select an authentication provider.
- Implement OAuth or passwordless authentication.
- Remove reliance on plaintext password fields.
- Map authenticated identities to PostgreSQL users.
- Enforce ownership checks on all user-specific routes and services.
- Add account and session handling.

#### Expected deliverables

- Authentication flow.
- Authorization middleware.
- Secure user identity mapping.
- Cross-user access protection.

#### Dependencies

- Phase 2 user persistence.
- Stable frontend and backend flows.
- Authentication provider decision.

#### Acceptance criteria

- Users cannot access another user's profile, preferences, or insights.
- No plaintext passwords are stored.
- Unauthenticated requests are rejected where required.
- The demo user remains usable after authentication is introduced.

#### Testing requirements

- Authentication success and failure tests.
- Authorization tests.
- Cross-user access tests.
- Session-expiration tests.
- Frontend protected-route tests.

### Phase 10 — Production hardening and deployment

#### Objectives

Deploy a secure, observable, reproducible MVP using Vercel, Railway, and Docker-based local development.

#### Tasks and subtasks

- Add CI for backend tests, frontend lint, type checks, and production build.
- Configure production environment variables.
- Configure Vercel frontend deployment.
- Configure Railway backend, worker, PostgreSQL, and Redis services.
- Run database migrations during deployment.
- Configure HTTPS and restricted CORS.
- Add rate limiting.
- Add structured logs and error monitoring.
- Track feed success, deduplication, LLM latency, cost, failures, and email delivery.
- Add backups and retention policy.
- Add architecture and deployment documentation.
- Add deterministic demo data or fixture mode.

#### Expected deliverables

- Deployed frontend.
- Deployed backend.
- Deployed Celery worker.
- Managed PostgreSQL and Redis services.
- CI workflow.
- Monitoring and error tracking.
- Production runbook.
- Architecture diagram.
- Interview demonstration guide.

#### Dependencies

- All previous phases.
- Vercel and Railway accounts.
- Gmail sender configuration.
- Production secrets.
- Monitoring provider.

#### Acceptance criteria

- The system deploys from a clean checkout.
- Database migrations run successfully.
- Secrets are not committed.
- Production logs do not contain sensitive data.
- Health and readiness checks work.
- Failed jobs and API errors are observable.
- The complete demo flow works from preference setup to dashboard and email digest.
- The system can be demonstrated without relying on uncontrolled live data.

#### Testing requirements

- Full backend test suite.
- Frontend lint, type checks, and production build.
- Browser smoke tests.
- Migration tests.
- Production-like integration tests.
- Deployment smoke test.
- Security review of authentication, authorization, CORS, secrets, and logging.

## Phase 1 completion record

Phase 1 is complete. The seeded demo-user MVP journey is defined from
preference setup through personalized dashboard and scheduled delivery.

Completed deliverables:

- Validated Pydantic contracts for users, preferences, feeds, articles,
  events, facts, causal graphs, reasoning paths, implications, insights,
  analysis runs, briefings, and delivery logs.
- Score constraints, ownership references, source traceability, model-version
  and prompt-version metadata, graph-reference validation, and analysis
  state/error validation.
- Relational design, API contract summary, state transitions, retry behavior,
  and idempotency semantics documented in `docs/phase-1-contracts.md`.
- Nine focused validation tests passing, including invalid score, article,
  graph path, implication, and user-reference cases.

Outstanding issues are intentionally deferred to Phase 2: PostgreSQL schema
implementation, migrations, repositories, environment configuration, and
database health behavior.

Next phase: Phase 2 - Backend foundation and PostgreSQL persistence.

## Data model requirements

The database should include, at minimum:

- `users`
- `user_preferences`
- `feed_sources`
- `feed_topics`
- `articles`
- `events`
- `event_articles`
- `facts`
- `causal_nodes`
- `causal_edges`
- `reasoning_paths`
- `implications`
- `user_insights`
- `digest_preferences`
- `delivery_logs`
- `analysis_runs`

Use normal relational columns for fields needed in filters and joins. Use JSONB for complete structured LLM responses and raw analysis snapshots where appropriate.

Important fields include publication time, ingestion time, canonical URL, source, prompt version, model version, confidence, status, error details, and traceability identifiers.

## Security and safety requirements

- Keep API keys, database URLs, Gmail credentials, and tokens in environment variables or local ignored files.
- Never commit secrets, generated build output, local databases, or real user/news data.
- Do not log prompts, API keys, passwords, or complete profiles.
- Treat article text and LLM output as untrusted input.
- Bound article size, prompt size, and output size.
- Validate all structured LLM output before persistence.
- Add authorization before exposing user-specific data.
- Do not provide unsupported financial, legal, or medical advice.
- Preserve original article URLs and source traceability.
- Use HTTPS, least-privilege credentials, and safe secret rotation for deployment.

## Budget controls

The total OpenAI development budget is $4.

Required controls:

- Use GPT-6 Luna.
- Start with reasoning effort `none`.
- Limit live articles during development.
- Limit article text and output tokens.
- Cache completed analysis.
- Use saved fixtures for tests and frontend development.
- Add a per-run and total budget guard.
- Avoid uncontrolled retry loops.
- Record token usage and estimated cost.

## Completion definition

The MVP is complete when:

1. A seeded demo user can configure sources, topics, interests, and delivery preferences.
2. RSS articles can be ingested and deduplicated.
3. Articles can be processed asynchronously through validated LLM stages.
4. Every article receives an article-local causal graph.
5. Related articles can be grouped into deterministic events.
6. Personalized analysis can be viewed in the dashboard.
7. The user can optionally inspect a simplified reasoning path.
8. A briefing can be delivered by Gmail SMTP on a configured schedule.
9. The application runs locally through Docker Compose.
10. The application is deployable through Vercel and Railway.
11. Relevant tests, linting, builds, documentation, and deployment checks pass.

## Future extensions, not MVP requirements

- Multiple authentication providers.
- Embedding-based event clustering.
- pgvector semantic retrieval.
- More RSS sources and paid news APIs.
- Full graph exploration and graph search.
- User feedback-driven ranking.
- Multi-language analysis.
- Mobile application.
- Team or enterprise workspaces.
- Automated evaluation datasets and human analyst review.
