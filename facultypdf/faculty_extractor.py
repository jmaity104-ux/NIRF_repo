import pdfplumber
from datetime import datetime
import re

# -----------------------------
# DATE PARSER
# -----------------------------
def parse_date(d):
    if d is None:
        return None
    try:
        return datetime.strptime(d.strip(), "%d-%m-%Y")
    except:
        return None


# -----------------------------
# QUALIFICATION CHECKERS
# -----------------------------
def is_phd(q):
    if not q:
        return False
    q = q.lower()
    return ("ph.d" in q) or ("phd" in q)


def is_mtech(q):
    if not q:
        return False
    q = q.lower()
    return ("m.tech" in q) or ("mtech" in q) or ("m.e" in q)


def is_msc(q):
    if not q:
        return False
    q = q.lower()
    return ("m.sc" in q) or ("msc" in q)


def is_other_masters(q):
    if not q:
        return False
    q = q.lower()
    return (
        "m.a" in q or "ma" in q or
        "m.com" in q or "mcom" in q or
        "mba" in q or
        "mca" in q
    )


# ---------------------------------------------------------
# ELIGIBILITY RULE (FINAL)
# ---------------------------------------------------------
def is_eligible(join_date, leave_date, qualification):

    # 1. Must join ON OR BEFORE 30 August 2023
    if join_date is None or join_date > datetime(2023, 8, 30):
        return False

    # 2. Must still be working ON OR AFTER 30 April 2024
    if not (leave_date is None or leave_date >= datetime(2024, 4, 30)):
        return False

    # 3. Qualification must match ANY:
    #    PhD OR M.Tech OR M.Sc OR Other Masters
    if not (
        is_phd(qualification) or
        is_mtech(qualification) or
        is_msc(qualification) or
        is_other_masters(qualification)
    ):
        return False

    return True


# ---------------------------------------------------------
# PDF PROCESSING
# ---------------------------------------------------------
pdf_path = "warangal.pdf"

TOTAL_ELIGIBLE = 0
F1 = F2 = F3 = 0
PHD = MTECH = MSC = OM = 0


with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        table = page.extract_table()

        if not table:
            continue

        for row in table[1:]:
            if not row or len(row) < 10:
                continue

            name = row[1]
            qualification = row[5]
            exp_text = row[6]
            joining = row[8]
            leaving = row[9]

            # ---- CLEAN EXPERIENCE ----
            exp_clean = re.sub(r"[^0-9]", "", exp_text or "")
            if exp_clean == "":
                continue

            months = int(exp_clean)
            years = months / 12

            # ---- PARSE DATES ----
            join_date = parse_date(joining)
            leave_date = None if leaving in (None, "--", "-", "") else parse_date(leaving)

            # ---- APPLY ELIGIBILITY ----
            if not is_eligible(join_date, leave_date, qualification):
                continue

            TOTAL_ELIGIBLE += 1

            # ---- EXPERIENCE GROUPS ----
            if 0 <= years <= 8:
                F1 += 1
            elif 8 < years <= 15:
                F2 += 1
            elif years > 15:
                F3 += 1

            # ---- QUALIFICATIONS ----
            if is_phd(qualification):
                PHD += 1
            elif is_mtech(qualification):
                MTECH += 1
            elif is_msc(qualification):
                MSC += 1
            elif is_other_masters(qualification):
                OM += 1


# ---------------------------------------
# OUTPUT
# ---------------------------------------
print("\n========== FINAL OUTPUT ==========")
print(f"Total Eligible Faculties: {TOTAL_ELIGIBLE}")

print("\nExperience Groups:")
print(f"F1 (0–8 years): {F1}")
print(f"F2 (8–15 years): {F2}")
print(f"F3 (>15 years): {F3}")

print("\nQualifications Among Eligible:")
print(f"PhD: {PHD}")
print(f"M.Tech: {MTECH}")
print(f"M.Sc: {MSC}")
print(f"Other Masters (MA/MCom/MBA/MCA): {OM}")
