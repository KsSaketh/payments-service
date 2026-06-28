"""Payments service configuration."""


class PaymentsConfig:
    TIMEOUT_SECONDS = 30
    MAX_RETRIES = 3
    CURRENCY = "USD"

    def __init__(self, env):
        self.env = env

    def is_production(self):
        return self.env == "prod"
