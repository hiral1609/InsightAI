from tests.conftest import register_and_login


def test_demo_analytics_forecast_segmentation_anomalies_insights_chat_reports(client):
    headers = register_and_login(client, "bi_tester@example.com", "Password123")

    # 1. Load Demo dataset
    demo_resp = client.post("/api/datasets/demo", headers=headers)
    assert demo_resp.status_code == 201
    ds_id = demo_resp.json()["id"]
    assert demo_resp.json()["status"] == "Completed"
    assert demo_resp.json()["row_count"] > 500

    # 2. Analytics overview + granular routes
    ov = client.get(f"/api/analytics/{ds_id}/overview", headers=headers)
    assert ov.status_code == 200
    ov_data = ov.json()
    assert ov_data["kpis"]["total_revenue"]["value"] > 0
    assert len(ov_data["sales_by_product"]) > 0
    assert len(ov_data["sales_by_region"]) > 0

    assert client.get(f"/api/analytics/{ds_id}/revenue?granularity=monthly", headers=headers).status_code == 200
    assert client.get(f"/api/analytics/{ds_id}/products", headers=headers).status_code == 200
    assert client.get(f"/api/analytics/{ds_id}/customers", headers=headers).status_code == 200
    assert client.get(f"/api/analytics/{ds_id}/regions", headers=headers).status_code == 200

    # 3. Forecasting (7, 30, 90 days across models)
    for model in ("moving_average", "linear_regression", "random_forest", "xgboost"):
        fc = client.post(
            f"/api/forecast/{ds_id}",
            headers=headers,
            json={"horizon_days": 30, "model_type": model},
        )
        assert fc.status_code == 200
        assert len(fc.json()["forecast"]) == 30

    # 4. Customer Segmentation
    seg = client.post(f"/api/segmentation/{ds_id}", headers=headers, json={})
    assert seg.status_code == 200
    assert seg.json()["total_customers"] > 10
    assert len(seg.json()["segments"]) >= 3

    # 5. Anomaly Detection
    anom = client.post(f"/api/anomalies/{ds_id}", headers=headers, json={"contamination": 0.05})
    assert anom.status_code == 200
    assert anom.json()["total_anomalies"] >= 1

    # 6. AI Business Insights (fallback rule-based engine)
    ins = client.post(f"/api/insights/{ds_id}", headers=headers)
    assert ins.status_code == 200
    assert len(ins.json()["insights"]) >= 3
    assert len(ins.json()["recommendations"]) >= 1

    # 7. Ask InsightAI Chatbot
    chat = client.post(
        f"/api/chat/{ds_id}",
        headers=headers,
        json={"question": "Which product generated the highest profit?"},
    )
    assert chat.status_code == 200
    assert len(chat.json()["answer"]) > 10

    # 8. PDF Report generation and download
    rep = client.post(f"/api/reports/{ds_id}", headers=headers, json={"title": "Automated Test Report"})
    assert rep.status_code == 201
    rep_id = rep.json()["id"]

    dl = client.get(f"/api/reports/{rep_id}/download", headers=headers)
    assert dl.status_code == 200
    assert dl.headers["content-type"] == "application/pdf"
    assert dl.content[:4] == b"%PDF"
