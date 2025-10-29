import re
import numpy as np

def parse_number(text, default=0):
    """Trích xuất số đầu tiên trong chuỗi, bỏ dấu . , VNĐ."""
    nums = re.findall(r"[\d.,]+", text)
    if not nums:
        return default
    n = nums[0].replace(".", "").replace(",", "")
    try:
        return float(n)
    except:
        return default

def parse_loan_features_from_text(text: str) -> dict:
    text = text.lower()

    print("Parsing features from text:" + text)

    features = {}
    features["monthly_income_vnd"] = parse_number(re.search(r"thu.?nhập.*?(\d[\d.,]*)", text).group(1)) if re.search(r"thu.?nhập", text) else 20000000
    features["existing_debt_vnd"] = parse_number(re.search(r"dư.?nợ.*?(\d[\d.,]*)", text).group(1)) if re.search(r"dư.?nợ", text) else 5000000
    features["loan_amount_vnd"] = parse_number(re.search(r"(số tiền vay|khoản vay).*?(\d[\d.,]*)", text).group(2)) if re.search(r"vay", text) else 10000000
    features["credit_score"] = parse_number(re.search(r"điểm tín dụng.*?(\d+)", text).group(1)) if re.search(r"điểm tín dụng", text) else np.random.randint(550, 850)
    features["cic_score"] = parse_number(re.search(r"cic.*?(\d+)", text).group(1)) if re.search(r"cic", text) else np.random.randint(400, 900)
    features["years_employed"] = parse_number(re.search(r"(\d+)\s*(năm|years)", text).group(1)) if re.search(r"năm", text) else np.random.randint(1, 10)

    # Derived features
    features["dti"] = (features["existing_debt_vnd"] + features["loan_amount_vnd"]) / (features["monthly_income_vnd"] + 1)
    features["debt_to_income"] = (features["existing_debt_vnd"] + features["loan_amount_vnd"]) / (features["monthly_income_vnd"] * 12 + 1)
    features["expense_ratio"] = np.random.uniform(0.2, 0.4)

    return features
