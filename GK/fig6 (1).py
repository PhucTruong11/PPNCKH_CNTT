import matplotlib.pyplot as plt
import numpy as np
import shap

# 1. Tạo đối tượng Explanation với dữ liệu đúng như trong hình
# max_display=10 thể hiện 9 đặc trưng hàng đầu + 1 dòng tổng các đặc trưng còn lại
shap_values = shap.Explanation(
    values=np.array([0.12, 0.02, 0.02, 0.02, 0.03, 0.03, -0.04, -0.06, 0.07, 0.20]),
    base_values=0.397,
    data=[
        "118 other features",
        14158.942,
        0,
        0.121,
        0,
        74087,
        254,
        252,
        0,
        1,
    ],
    feature_names=[
        "118 other features",
        "sload",
        "ackdat",
        "dur",
        "tcprtt",
        "rate",
        "dttl",
        "sttl",
        "ct_state_ttl",
        "id",
    ],
)

# 2. Vẽ biểu đồ SHAP Waterfall
plt.figure(figsize=(10, 6))
shap.plots.waterfall(shap_values, max_display=10, show=False)

# 3. Chỉnh sửa tiêu đề tiếng Việt nếu muốn
# plt.title("SHAP waterfall – mẫu thứ 8 (vẽ lại từ Fig. 6)", fontsize=12)
# plt.xlabel("Xác suất dự đoán tấn công (đầu ra của Random Forest)", fontsize=11)

plt.tight_layout()
plt.savefig("shap_waterfall_recreated.png", dpi=300)
plt.show()