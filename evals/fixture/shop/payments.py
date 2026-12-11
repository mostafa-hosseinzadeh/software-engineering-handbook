"""Charging customers through the payment gateway."""
import logging

logger = logging.getLogger(__name__)


class GatewayError(Exception):
    pass


def charge(gateway, card_number, amount, order_id):
    """Charge the card and return the gateway's transaction ID."""
    logger.info("charging order %s amount %.2f", order_id, amount)
    try:
        transaction_id = gateway.charge(card_number, amount)
    except GatewayError:
        logger.warning("charge failed for order %s", order_id)
        raise
    logger.info("charged order %s transaction %s", order_id, transaction_id)
    return transaction_id
