# Pehla Kadam | AI Support Inbox Automation

### BEEP Hiring Task — Gen AI Tools & Automation

A lightweight, policy-first support inbox automation prototype that classifies English and Hinglish student support messages into predefined intents and prepares policy-compliant draft replies.

## Project Overview

Pehla Kadam receives hundreds of WhatsApp support messages from students. Manually reviewing and categorising every message can be time-consuming.

This project demonstrates an automated first-pass support triage workflow using Python.

The system processes 200 sample support messages, assigns exactly one approved intent to each message, and generates draft replies for 10 selected messages.

## Key Features

- Bilingual English and Hinglish message handling.
- Classification into eight predefined support intents.
- Priority-based phrase matching.
- Policy-based draft replies for 10 selected messages.
- Automated CSV and Excel output.
- Validation of message IDs and permitted intent labels.
- No external AI API dependency in the submitted implementation.

## Supported Intents

The workflow uses exactly these eight categories:

| Intent | Description |
|---|---|
| payment_failed | Payment failure or amount debited |
| refund_request | Refund-related questions |
| certificate_not_received | Certificate-related issues |
| login_issue | OTP, password and login problems |
| course_access | Course, module or lesson access |
| price_question | Pricing, discounts and EMI |
| job_guarantee_question | Job and placement guarantees |
| stop_messages | Unsubscribe requests |

## Workflow Architecture

1. **Input:** Read the support_messages_200.csv file.
2. **Normalisation:** Convert message text to lowercase.
3. **Classification:** Apply ordered phrase-matching rules.
4. **Intent validation:** Ensure every label belongs to the approved eight categories.
5. **Reply drafting:** Attach policy-compliant replies to 10 selected messages.
6. **Export:** Generate the final spreadsheet with three columns.

### Output Columns

- message_id
- intent
- draft_reply

The draft_reply column is populated only for the 10 selected messages.

## Technology Stack

- Python
- Pandas
- Regular Expressions
- Microsoft Excel / CSV
- Google Sheets

## How to Run

### 1. Install dependencies

```bash
pip install pandas openpyxl
```

### 2. Run the automation

```bash
python pehla_kadam_triage.py support_messages_200.csv output.xlsx
```

To generate a CSV file:

```bash
python pehla_kadam_triage.py support_messages_200.csv output.csv
```

### 3. Review the output

Open the generated Excel or CSV file and review the message IDs, assigned intents and selected draft replies.

## Cost Analysis

**Paid API execution cost: ₹0 per 1,000 messages.**

The submitted implementation uses local Python processing, Pandas and phrase matching. It does not make external AI API calls or require a paid automation platform.

This estimate excludes electricity, hardware, development, maintenance and future hosting costs.

## Validation

The workflow includes checks for:

- Unique message IDs.
- Valid intent labels.
- Missing classifications.
- Draft reply length below 60 words.
- Correct output column structure.

## Limitations and Future Improvements

The current implementation is a deterministic, rule-based baseline rather than a trained generative AI classifier.

The provided dataset does not contain ground-truth labels, so classification accuracy cannot be independently measured.

Potential improvements:

1. Build a manually labelled validation dataset.
2. Measure precision and recall for each intent.
3. Expand Hinglish phrase coverage.
4. Introduce an LLM fallback for ambiguous messages.
5. Add human review for uncertain or sensitive cases.
6. Integrate an approved WhatsApp Business API and an automation platform such as n8n.

## Project Deliverables

- `support_messages_200.csv` — Input dataset.
- `reply_policy.txt` — Supplied support policy.
- `pehla_kadam_triage.py` — Reusable Python automation script.
- `pehla_kadam_support_triage.xlsx` — Classified spreadsheet.
- Pehla Kadam _ AI Support Inbox Automation.xlsx-Output
- `pehla_kadam_support_triage.csv` — CSV output.
- `prompts_and_method.txt` — Classification methodology and prompt disclosure.
- `README.md` — Project documentation.

## Conclusion

This project demonstrates how a structured automation workflow can reduce repetitive first-pass support triage while maintaining consistent intent categories and policy-aware draft responses.

**Built as part of the BEEP Gen AI Tools & Automation hiring task.**
