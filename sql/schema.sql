CREATE TABLE disputes (
 case_id TEXT PRIMARY KEY, dispute_date TEXT, merchant_category TEXT, channel TEXT,
 dispute_reason TEXT, transaction_amount REAL, transaction_count_proxy INTEGER,
 repeat_dispute_flag INTEGER, unauthorized_flag INTEGER, chargeback_flag INTEGER,
 case_outcome TEXT, handling_time_minutes REAL
);
