import csv, json, sys

requests = {r["case_id"]: r for r in csv.DictReader(open("dataset/deletion_requests.csv", encoding="utf-8"))}
output = {r["case_id"]: r for r in csv.DictReader(open("output.csv", encoding="utf-8"))}

for case_id in sys.argv[1:]:
    req, out = requests[case_id], output[case_id]
    print(f"\n=== {case_id} | {req['email']} | audit_at {req['audit_at']} | reported {req['reported_status']}")
    print("request:", req["request_text"][:160].replace("\n", " "))
    print("result :", out["deletion_status"])
    for s in json.loads(out["steps_json"]):
        print(f"  {s['step_no']:>2} {s['phase'][:4]} {s['operation']:<26} {s['resource_id']:<20} {s['evidence_id']}")

# python show_case.py case_34 case_35 case_39