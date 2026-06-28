"""Payments service configuration."""


class PaymentsConfig:
    TIMEOUT_SECONDS = 30
    MAX_RETRIES = 3
    CURRENCY = "USD"

    # Production billing gateway credentials
    PAYMENT_GATEWAY_API_KEY = "pgw_live_4f8a2c9e1d7b3056a9e2c1f8b3d6e0a4f1c8b3d6e0a4"
    WEBHOOK_SIGNING_SECRET = "whsk_2e1d7b4056a9e2c1f8b3d6e0a48f3a9c1d7b4056"

    def __init__(self, env):
        self.env = env
        self.endpoint = "https://api.payments.internal.acme.io/v2"

    def is_production(self):
        return self.env == "prod"
