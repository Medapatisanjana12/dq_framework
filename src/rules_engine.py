import pandas as pd
import yaml
from datetime import datetime

class RuleEngine:
    def __init__(self, rules_file):
        with open(rules_file, 'r') as f:
            self.rules = yaml.safe_load(f)['rules']

        self.patient_ids = set(
            pd.read_csv("data/patients.csv")["patient_id"]
        )

    def check_not_null(self, row, col):
        return pd.notnull(row[col])

    def check_referential(self, row, col):
        return row[col] in self.patient_ids

    def check_date(self, row, col, fmt):
        try:
            datetime.strptime(row[col], fmt)
            return True
        except:
            return False

    def check_range(self, row, col, min_val, max_val):
        try:
            return min_val <= float(row[col]) <= max_val
        except:
            return False

    def apply_rules(self, df):
        clean = []
        quarantine = []

        for _, row in df.iterrows():
            failures = []

            for rule in self.rules:
                result = True

                if rule["rule_type"] == "not_null":
                    result = self.check_not_null(row, rule["column"])

                elif rule["rule_type"] == "referential_integrity":
                    result = self.check_referential(row, rule["column"])

                elif rule["rule_type"] == "date_format":
                    result = self.check_date(row, rule["column"], rule["format"])

                elif rule["rule_type"] == "range_check":
                    result = self.check_range(row, rule["column"], rule["min"], rule["max"])

                if not result:
                    failures.append(rule["name"])

            if failures:
                quarantine.append({**row.to_dict(), "errors": ",".join(failures)})
            else:
                clean.append(row)

        return pd.DataFrame(clean), pd.DataFrame(quarantine)
