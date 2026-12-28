import logging
import re
import sys

SECRETS = re.compile(r"(Bearer\s+|password=|api_key=)[^\s&]+", re.IGNORECASE)


class HideSecrets(logging.Filter):
    """Replace anything that looks like a secret before the line is written."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = SECRETS.sub(r"\1[hidden]", record.getMessage())
        record.args = ()
        return True


if __name__ == "__main__":
    handler = logging.StreamHandler(sys.stdout)
    handler.addFilter(HideSecrets())
    logging.basicConfig(level=logging.INFO, format="%(message)s", handlers=[handler])

    logging.info("order_status 1042 took 12 ms")
    logging.info("calling delivery API with Authorization: Bearer %s", "abc123.secret")
    logging.info("GET /track?id=77&api_key=s3cr3t&lang=en")
