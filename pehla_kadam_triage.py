#!/usr/bin/env python3
"""Pehla Kadam support inbox triage.
Usage: python pehla_kadam_triage.py support_messages_200.csv output.csv
Requires: pandas (and openpyxl only if writing .xlsx).
This is a transparent phrase/rule classifier; it makes no external API calls.
"""
import sys
import pandas as pd

INTENTS = [
    "payment_failed", "refund_request", "certificate_not_received", "login_issue",
    "course_access", "price_question", "job_guarantee_question", "stop_messages"
]

REPLIES = {
    "M010": "Agar amount debit hua hai, auto-reversal 5–7 working days mein ho jayega. Please apna UPI transaction ID share karein. Instant refund ka promise nahi kar sakte.",
    "M012": "Agar purchase ko 7 din se kam hue hain aur aapne course ka 30% se kam dekha hai, toh aap full refund ke eligible hain. Please watched progress confirm karein.",
    "M005": "Final test pass karne ke 24 hours ke andar certificate issue ho jata hai. Please apna registered email aur test pass karne ka time share karein agar 24 hours ho chuke hain.",
    "M006": "Sorry for the inconvenience. Please apna registered email aur OTP request karte waqt dikhne wala error share karein, taaki hum login issue check kar sakein.",
    "M031": "Aapke purchased course ka access locate karne mein help karte hain. Please apna registered email aur course ka naam share karein.",
    "M001": "Spoken English course ki price Rs 249 hai. Abhi koi discount code available nahi hai aur EMI option bhi nahi hai.",
    "M002": "Hum job ya placement guarantee nahi karte. Course mein aapko practical skills, practice aur course certificate milta hai, jo aapki preparation mein help kar sakte hain.",
    "M004": "Aapko messages se unsubscribe kar diya gaya hai.",
    "M114": "Refund 7 din ke andar tabhi available hai jab course ka 30% se kam dekha gaya ho. Agar 30% ya zyada complete hai, refund available nahi hai; hum course switch offer kar sakte hain.",
    "M042": "Sorry, videos load nahi ho rahe. Please course ka naam, lesson number aur registered email share karein, taaki hum access issue check kar sakein."
}

def classify(message):
    s = str(message).lower()
    # Stop requests take priority: policy requires immediate one-line opt-out.
    if any(x in s for x in ["stop", "unsubscribe", "remove my number", "mat bhejo message"]):
        return "stop_messages"
    if any(x in s for x in ["placement guarantee", "job guarantee", "internship dilwaoge",
                            "course ke baad job", "companies call me", "job milegi"]):
        return "job_guarantee_question"
    if any(x in s for x in ["refund", "return my money", "cancel my order"]):
        return "refund_request"
    if any(x in s for x in ["payment failed", "money debited", "amount gone",
                            "amount deducted", "paisa kat gaya",
                            "paid 249 but it shows payment pending", "upi se pay kiya"]):
        return "payment_failed"
    if "certificate" in s:
        return "certificate_not_received"
    if any(x in s for x in ["otp nahi", "cannot login", "login loop", "forgot password",
                            "user not found", "login karte hi logout"]):
        return "login_issue"
    if any(x in s for x in ["price kya", "discount", "mehenga", "emi option", "emi available"]):
        return "price_question"
    # The remaining messages concern locating/opening/using course content.
    return "course_access"

def main():
    source = sys.argv[1] if len(sys.argv) > 1 else "support_messages_200.csv"
    target = sys.argv[2] if len(sys.argv) > 2 else "pehla_kadam_support_triage.csv"
    df = pd.read_csv(source)
    required = {"message_id", "message"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required input columns: {sorted(missing)}")
    result = pd.DataFrame({
        "message_id": df["message_id"],
        "intent": df["message"].apply(classify)
    })
    result["draft_reply"] = result["message_id"].map(REPLIES)
    assert len(result) == len(df)
    assert result["intent"].isin(INTENTS).all()
    assert result["message_id"].is_unique
    if target.lower().endswith((".xlsx", ".xls")):
        result.to_excel(target, index=False, sheet_name="Support Triage")
    else:
        result.to_csv(target, index=False)
    print(f"Tagged {len(result)} messages; drafted {result['draft_reply'].notna().sum()} replies.")
    print(result["intent"].value_counts().to_string())

if __name__ == "__main__":
    main()
