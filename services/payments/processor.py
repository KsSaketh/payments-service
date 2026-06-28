from .config import PaymentsConfig


def process_charge(amount, token):
    if amount <= 0:
        raise ValueError("amount must be positive")

    # retry on transient gateway errors
    for attempt in range(PaymentsConfig.MAX_RETRIES):
        result = _submit(amount, token)
    return result


def _submit(amount, token):
    raise NotImplementedError
