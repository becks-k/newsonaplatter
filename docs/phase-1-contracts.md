# Phase 1 contracts and domain design

## MVP journey

The seeded demo user configures sources, topics, location, profession, industry,
interests, goals, and optional briefing delivery settings. The user requests or
waits for processing. A trackable analysis run moves from `queued` to
`processing`, then `completed` or `failed`. Completed results appear as ranked
personalized insights, each linked to supporting articles. The user can inspect
article facts and an optional simplified reasoning path. Scheduled delivery
creates a briefing and records a delivery log.

Authentication is deferred, but all user-owned records carry `user_id` and all
service/repository operations must enforce that ownership boundary.

## Relational design

The Phase 2 PostgreSQL schema will use these tables:

| Table | Key relationships |
| --- | --- |
| `users` | owns preferences, insights, briefings, and delivery logs |
| `user_preferences` | belongs to `users`; references selected feeds/topics |
| `feed_sources` | provides source metadata for articles |
| `feed_topics` | categorizes articles and user selections |
| `articles` | belongs to a source; may reference topics |
| `events` | canonical deterministic cluster of articles |
| `event_articles` | joins events and articles |
| `facts` | article-local extracted facts |
| `causal_nodes` | article-local graph nodes |
| `causal_edges` | article-local graph edges between nodes |
| `reasoning_paths` | article-local paths through graph nodes and edges |
| `implications` | global potential downstream implications |
| `user_insights` | user-specific view of an implication |
| `digest_preferences` | user-owned delivery schedule |
| `briefings` | generated collection of user insights |
| `delivery_logs` | records each email attempt |
| `analysis_runs` | tracks article analysis state and retries |

Relational columns are used for filters, joins, ownership, timestamps, status,
traceability identifiers, and scores. JSONB is reserved for complete validated
LLM responses and raw analysis snapshots.

## Traceability

Every extracted or inferred output includes `source_article_ids`,
`model_version`, and `prompt_version`. User insights additionally reference an
implication, and implications reference their supporting articles. Inferred
edges and implications are labelled as such and retain confidence in the range
`0.0` through `1.0`.

## Analysis state transitions

| Current | Allowed next states | Meaning |
| --- | --- | --- |
| `queued` | `processing`, `failed` | accepted but not started |
| `processing` | `completed`, `failed` | active pipeline execution |
| `completed` | none | terminal successful state |
| `failed` | `queued`, `processing` | retryable terminal failure |

Retries reuse the same article and idempotency key. A completed stage is not
recomputed. Duplicate ingestion, analysis, briefing, and delivery requests must
resolve to the existing record rather than create a duplicate.

## API contract summary

- Preference endpoints accept and return user-owned preference records.
- Article endpoints return normalized articles and source traceability.
- Briefing creation accepts `user_id` and an idempotency key and returns an
  analysis/job reference.
- Analysis status returns the state, stage, retry count, and safe error details.
- Briefing responses contain user insights and their supporting article IDs.

Authentication is intentionally outside this phase; ownership checks remain
part of the contract so authentication can be added without changing the data
model.
