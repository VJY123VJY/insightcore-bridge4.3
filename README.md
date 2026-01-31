# InsightBridge — Sovereign Gateway (Phase 4.3)

InsightBridge is a hardened security perimeter within the BHIV Sovereign ecosystem. It acts as a fail-closed gateway that enforces trust and emits deterministic telemetry for downstream consumption by InsightFlow and Bucket.

## Key Features
- **Fail-Closed Enforcement**: All requests are denied by default unless a valid, non-replayed JWT is provided.
- **Replay Protection**: Persistent JTI tracking ensures tokens cannot be used more than once within the configured window.
- **Sovereign Telemetry**: Emits signed, structured telemetry to a Bucket-compatible sink without exposing core internals.
- **Integration Ready**: Native compatibility with InsightFlow via structured decision logs.

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run InsightBridge**:
   ```bash
   python main.py
   ```

3. **Run InsightFlow Mock (Consumer)**:
   In a separate terminal:
   ```bash
   python insightflow_mock.py
   ```

4. **Generate Test Tokens**:
   ```bash
   python generate_demo_tokens.py
   ```

## API Endpoints
- `GET /health`: System status and version.
- `POST /enforce`: Main enforcement point. Requires `Authorization: Bearer <JWT>`.

## Telemetry Schema (v1.0.0)
| Field | Type | Description |
|-------|------|-------------|
| `version` | string | Schema version |
| `timestamp` | ISO8601 | Event time |
| `outcome` | enum | ALLOW, DENY, REPLAY_DETECTED, INVALID_TOKEN |
| `subject` | string | Identity from JWT (`sub`) |
| `resource` | string | Requested endpoint |
| `request_id` | string | Unique trace ID |

## Integration Notes
- **Bucket**: Logs are written to `./data/bucket_telemetry.log` with a cryptographic signature for each entry.
- **InsightFlow**: Consumes decision telemetry to trigger behavioral alerts or blocklists.
