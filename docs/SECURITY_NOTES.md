# Security Notes - InsightBridge Hardening

## Replay Protection Design
- **Mechanism**: JTI (JWT ID) tracking with a 5-minute window.
- **Persistence**: SQLite-backed disk storage (`./data/insightbridge.db`).
- **Restart Discipline**: The replay guard is initialized on startup and recovers all non-expired JTIs. This prevents "blind spots" during service restarts.
- **Fail-Closed**: If the JTI is missing from the token or the database is unreachable, the gateway defaults to `DENY`.

## Telemetry Integrity
- **Signed Logs**: Each telemetry event emitted to the Bucket sink includes an HMAC-SHA256 signature.
- **Privacy**: No secrets (like the `JWT_SECRET_KEY`) or full JWT tokens are ever persisted in logs. Only the `subject` and `outcome` are recorded.
- **Deduplication**: `request_id` is propagated from the edge to telemetry to ensure cross-system traceability.

## Threat Model & Mitigations
- **Token Theft**: Mitigated by short-lived tokens and replay protection.
- **Internal Leaks**: Mitigated by application-level abstraction; no Sovereign Core internals are exposed in the integration layer.
- **State Exhaustion**: SQLite indexing on `expires_at` allows for efficient cleanup of old JTIs.

## Configuration Lockdown
- **JWT_ALGORITHM**: Hardcoded to `HS256` for consistency, configurable in `settings`.
- **REPLAY_WINDOW**: Set to 300 seconds (5m) to balance memory/storage usage and security margin.
