import json
import time
from app.core.config import settings

def run_insightflow_consumer():
    print(f"[*] Starting InsightFlow Consumer Mock...")
    print(f"[*] Watching telemetry sink: {settings.BUCKET_MOCK_PATH}")
    
    # Simple tail -f like behavior
    try:
        with open(settings.BUCKET_MOCK_PATH, "r") as f:
            # Go to the end of file
            f.seek(0, 2)
            while True:
                line = f.readline()
                if not line:
                    time.sleep(1)
                    continue
                
                try:
                    data = json.loads(line)
                    payload = data.get("payload", {})
                    outcome = payload.get("outcome")
                    request_id = payload.get("request_id")
                    reason = payload.get("reason")
                    
                    print(f"\n[INSIGHTFLOW ALERT] New Enforcement Event Detected:")
                    print(f" >> Request ID: {request_id}")
                    print(f" >> Outcome:    {outcome}")
                    if reason:
                        print(f" >> Reason:     {reason}")
                    
                    if outcome == "DENY" or outcome == "REPLAY_DETECTED":
                        print(f" !! ACTION: Blocking source IP {payload.get('client_ip')} and alerting SOC.")
                    else:
                        print(f" ++ INFO: Legitimate traffic identified for {payload.get('subject')}.")
                        
                except json.JSONDecodeError:
                    continue
                except Exception as e:
                    print(f"Error processing log: {e}")
    except FileNotFoundError:
        print(f"Waiting for {settings.BUCKET_MOCK_PATH} to be created...")
        time.sleep(5)
        run_insightflow_consumer()

if __name__ == "__main__":
    run_insightflow_consumer()
