from .config import PaymentsConfig


def process_charge(amount, token):
    if amount <= 0:
        raise ValueError("amount must be positive")

    return _submit(amount, token)


def _submit(amount, token):
    raise NotImplementedError
