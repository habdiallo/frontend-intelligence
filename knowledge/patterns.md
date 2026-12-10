# Pattern contracts (load selectively)
| Pattern | Required decisions | Verification |
|---|---|---|
| List/detail | Selection, deep link, narrow navigation, back, preserve state | resize, keyboard, back, empty list |
| Data table | Sort/filter, selection scope, pagination, density, headers, overflow | large data, empty/error, keyboard, long cells |
| Form | Labels, input purpose, validation timing, error recovery, submit state | invalid/valid, duplicate submit, focus, server errors |
| Dialog | Purpose, dismissal, initial/return focus, background inertness | Escape when appropriate, keyboard loop, narrow content |
| Async mutation | Pending state, optimistic rollback, conflict, retry/idempotency | slow network, rejection, duplicate click |
| Search | query persistence, clear, no results, loading, stale response | rapid typing, keyboard, empty query, error |
| Authentication | session expiry, accessible recovery, server authorization | expired session, denied role, keyboard, no secret logging |
| Mobile navigation | native back, deep links, state preservation, safe area | rotation, interruption, back, screen reader |
| AI interface | streaming status, cancellation, uncertainty, source clarity, consent for actions | interrupted stream, failure, keyboard, safe retry |
For any pattern: specify user objective, contraindications, components, responsive behavior, content, access, failure modes, and acceptance tests. These are starter contracts, not exhaustive pattern specifications.
