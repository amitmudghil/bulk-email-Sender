import pandas as pd

# ============================
# CONFIG
# ============================
FILE_PATH = "your_file.xlsx"
DISTRICT_NAME = "Chittorgarh"

# ============================
# LOAD DATA
# ============================
df = pd.read_excel(FILE_PATH)

# Filter district
df_dist = df[df['District'] == DISTRICT_NAME]

# ============================
# CALCULATIONS
# ============================

total_target = df_dist['Target (Total)'].sum()
current_total = df_dist['Current Status (Total)'].sum()
daily_target = df_dist['Target (Daily)'].sum()

# Achievement %
ach_percent = round((current_total / total_target) * 100, 2) if total_target else 0

# 17 April data
day_data = df_dist[df_dist['Date'] == "2026-04-17"]
day_total = day_data['Current Status'].sum()

day_percent = round((day_total / total_target) * 100, 2) if total_target else 0

# Pending calculations
photo_pending = df_dist['Photo Pending'].sum()
revert_district = df_dist['Revert by District'].sum()

pending_agent_total = photo_pending + revert_district

# Example extra fields (adjust based on your columns)
pending_claim = df_dist['Pending Claim'].sum()
pending_agent_claim = df_dist['Pending With Agent'].sum()

# Old year pending
final_submission = df_dist['Final Submission'].sum()
old_photo_pending = df_dist['Old Photo Pending'].sum()
old_revert = df_dist['Old Revert'].sum()

# Attendance
present = df_dist['Present'].sum()
absent = df_dist['Absent'].sum()

# ============================
# PRINT REPORT
# ============================

report = f"""
{DISTRICT_NAME}
संबंधित DCs एवं DPM

Target Status
कुल लक्ष्य: {total_target:,}
अब तक उपलब्धि: {current_total:,} ({ach_percent}%)
दैनिक लक्ष्य: {daily_target:,}

17-April : {day_total:,} ({day_percent}%)

Pending With Agent (Survey)
Photo Pending: {photo_pending}
Revert by District: {revert_district}
कुल: {pending_agent_total}

Pending Claim 2025-26
Pending: {pending_claim}
Pending With Agent: {pending_agent_claim}

Pending Photo 2024-25
Final Submission: {final_submission}
Photo Pending: {old_photo_pending}
Revert: {old_revert}

DC Reporting (last 30 days)
Present: {present}
Absent: {absent}

वर्तमान प्रगति लक्ष्य के अनुरूप नहीं है। उपलब्ध आंकड़ों के आधार पर 30 अप्रैल (Tender की शर्तों के अनुसार) तक लक्ष्य पूर्ण होना संभव प्रतीत नहीं होता। सर्वे कार्य में तीव्रता लाना एवं लंबित मामलों का शीघ्र निस्तारण आवश्यक है। किसी भी claim pendency अथवा surveyor अनुपस्थिति के कारण यदि BSA पर कोई fine लगाया जाता है तो उसका पूर्ण उत्तरदायित्व संबंधित DCs एवं DPM का होगा।

इन्हीं आंकड़ों के आधार पर आपकी performance का मूल्यांकन किया जाएगा एवं उसी अनुसार आगे कार्रवाई की जाएगी।
"""

print(report)

# ============================
# SAVE TO FILE (OPTIONAL)
# ============================
with open(f"{DISTRICT_NAME}_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("✅ Report Generated Successfully")