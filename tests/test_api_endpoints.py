import os
import sys
import asyncio

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app import scan_single_url, get_model_info, get_evaluation_metrics, URLScanRequest

async def run_all_api_tests():
    print("Testing single scan legitimate...")
    req_legit = URLScanRequest(url="https://en.wikipedia.org/wiki/Computer_science")
    res_legit = await scan_single_url(req_legit)
    assert res_legit["prediction"] == "Legitimate", f"Expected Legitimate, got {res_legit['prediction']}"
    assert not res_legit["is_malicious"]
    print("  -> Passed! (Legitimate verified)")

    print("Testing single scan malicious...")
    req_mal = URLScanRequest(url="http://104.168.198.194/arm7")
    res_mal = await scan_single_url(req_mal)
    assert res_mal["prediction"] == "Malicious", f"Expected Malicious, got {res_mal['prediction']}"
    assert res_mal["is_malicious"]
    print("  -> Passed! (Malicious intercepted)")

    print("Testing model-info...")
    info = await get_model_info()
    assert info["architecture"]["model_type"] == "CNN-BiLSTM Hybrid"
    assert "Vidya Jyothi Institute of Technology" in info["institution"]
    print("  -> Passed! (Model info verified)")

    print("Testing evaluation metrics endpoint...")
    metrics = await get_evaluation_metrics()
    assert "Proposed CNN-BiLSTM" in metrics
    assert metrics["Proposed CNN-BiLSTM"]["accuracy"] > 0.80
    print("  -> Passed! (Metrics loaded)")

    print("\nALL API FUNCTIONAL TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    asyncio.run(run_all_api_tests())
