import io
from tests.conftest import register_and_login


def test_upload_preview_rename_delete_and_demo(client):
    headers1 = register_and_login(client, "dataowner@example.com", "Password123")
    headers2 = register_and_login(client, "otheruser@example.com", "Password123")

    csv_content = (
        "order_date,customer_id,product_name,category,region,quantity,revenue,profit\n"
        "2026-01-01,C1,Widget A,Hardware,North America,2,$200.00,80.00\n"
        "2026-01-02,C2,Widget B,Software,Europe,1,$150.00,90.00\n"
        "2026-01-02,C2,Widget B,Software,Europe,1,$150.00,90.00\n"
        "2026-01-03,C3,Widget A,Hardware,North America,3,$300.00,120.00\n"
    ).encode("utf-8")

    upload_resp = client.post(
        "/api/datasets/upload",
        headers=headers1,
        files={"file": ("sales.csv", io.BytesIO(csv_content), "text/csv")},
        data={"name": "Q1 Sales"},
    )
    assert upload_resp.status_code == 201
    ds = upload_resp.json()
    ds_id = ds["id"]
    assert ds["row_count"] == 3  # 1 exact duplicate removed
    assert ds["quality_report"]["duplicate_rows_removed"] == 1

    # Other user cannot access dataset
    assert client.get(f"/api/datasets/{ds_id}", headers=headers2).status_code == 403

    # Preview works
    prev = client.get(f"/api/datasets/{ds_id}/preview", headers=headers1)
    assert prev.status_code == 200
    assert len(prev.json()["preview_rows"]) == 3

    # Rename works
    upd = client.patch(f"/api/datasets/{ds_id}", headers=headers1, json={"name": "Q1 Cleaned Sales"})
    assert upd.status_code == 200
    assert upd.json()["name"] == "Q1 Cleaned Sales"

    # Reject invalid file extension
    bad = client.post(
        "/api/datasets/upload",
        headers=headers1,
        files={"file": ("malware.exe", io.BytesIO(b"nope"), "application/octet-stream")},
    )
    assert bad.status_code == 400

    # Delete dataset
    del_resp = client.delete(f"/api/datasets/{ds_id}", headers=headers1)
    assert del_resp.status_code == 204
