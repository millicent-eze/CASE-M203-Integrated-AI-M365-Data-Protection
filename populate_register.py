import csv

baseline_file = "data/documents_baseline.csv"
hardened_file = "data/documents_hardened.csv"
register_file = "worksheets/Data_Classification_Register.csv"

owners = {
    "D01": "Communications",
    "D02": "Admissions",
    "D03": "Finance",
    "D04": "AI Research",
    "D05": "Fundraising",
    "D06": "Academic Administration",
    "D07": "GRC",
    "D08": "AI Research",
    "D09": "Identity Administration",
    "D10": "HR",
    "D11": "Admissions",
    "D12": "Legal/Privacy",
}

actions = {
    "D02": (
        "Apply Confidential label; restrict access to Admissions; "
        "remove Anyone link."
    ),
    "D05": (
        "Apply Restricted label; remove external sharing; "
        "limit access to approved GRC/fundraising roles."
    ),
    "D09": (
        "Retain Restricted label; restrict access to authorised "
        "administrators; review and rotate exposed recovery codes."
    ),
}

with open(
    baseline_file, newline="", encoding="utf-8-sig"
) as f:
    baseline = {
        row["document_id"]: row
        for row in csv.DictReader(f)
    }

with open(
    hardened_file, newline="", encoding="utf-8-sig"
) as f:
    hardened = {
        row["document_id"]: row
        for row in csv.DictReader(f)
    }

fields = [
    "document_id",
    "owner",
    "business_purpose",
    "current_label",
    "proposed_label",
    "sharing_risk",
    "recommended_action",
    "evidence_ref",
]

with open(
    register_file, "w", newline="", encoding="utf-8"
) as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()

    for doc_id, row in baseline.items():
        secure = hardened[doc_id]

        risk = "High" if doc_id in actions else "Low"

        action = actions.get(
            doc_id,
            "Retain current classification and sharing scope; "
            "review access periodically."
        )

        writer.writerow({
            "document_id": doc_id,
            "owner": owners[doc_id] + " (proposed)",
            "business_purpose": row["business_purpose"],
            "current_label": row["sensitivity_label"],
            "proposed_label": secure["sensitivity_label"],
            "sharing_risk": risk,
            "recommended_action": action,
            "evidence_ref": f"documents_baseline.csv; {doc_id}",
        })

print("Classification register populated successfully.")

