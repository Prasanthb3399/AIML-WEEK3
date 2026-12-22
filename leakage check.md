# Week 3 Leakage Check

## Prediction point
Prediction is made at invoice creation/issue date (`invoice_date`, mapped from `baseline_create_date`). Features must be available at this point.

## Model input features
log_amount, payment_term_length, days_until_due, month_end_flag, number_of_earlier_invoices, previous_average_delay, previous_late_payment_rate, historical_average_invoice_value, amount_relative_to_customer_average, invoice_month, invoice_quarter, invoice_weekday, amount_bucket, currency, business_code, cust_payment_terms, document type.

## Outcome and future fields excluded from model inputs
`payment_date` / `clear_date`, `days_to_pay`, `delay`, `delay_days`, `paid_late_flag`, `paid_late`, `invoice_status`, `isOpen`, status/payment reconciliation flags, and any field derived from final settlement. The target columns are retained only for supervised labels.

## Identifiers and fields not used as predictors
Invoice IDs/document IDs, `customer_id`, customer name and posting IDs are retained for audit/history grouping but not passed to the model. Posting/document-create dates and year fields are not used because invoice date is the declared prediction anchor and their availability/redundancy is not independently verified. Country is unavailable in the source.

## Historical aggregation rules
- Previous invoice count: same-customer invoices with issue date strictly earlier than the current invoice date. Same-day records are excluded.
- Historical invoice value: earlier invoices only, grouped by customer and currency to avoid averaging USD with CAD.
- Previous average delay and late rate: only earlier invoices whose actual payment date is strictly before the current invoice date are eligible. This prevents a not-yet-known settlement from appearing in past behaviour.
- Customers with no eligible history receive missing historical averages/rates and a zero previous-invoice count. Missing historical means are imputed from the training partition only when producing model matrices.

## Target definitions and unpaid invoices
`paid_late` is `yes` when payment date is later than due date; otherwise `no` for early/on-time payment. `delay_days = (payment_date - due_date).days`, so early is negative, on-time is zero, and late is positive. Open/unpaid invoices retain missing targets and are saved separately for later scoring; they are not used for supervised training or evaluation.

## Data-quality records
The two records with payment date earlier than invoice date are retained in `excluded_data_quality.csv` and excluded from supervised train/validation/test. Records missing invoice or due date are separately excluded.

## Encoders and scalers
Numeric median imputation and standard scaling, categorical most-frequent imputation and one-hot encoding are fitted using train only. The same fitted transformer is applied to validation, test and open scoring rows. Amount bucket boundaries are per-currency training-only 33rd/66th percentiles.

## Time split
Chronological split by unique invoice dates: train through 2019-10-26, validation after that through 2019-12-31, and test after 2019-12-31. No random shuffle is used.
