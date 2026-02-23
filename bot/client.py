import time
import hmac
import hashlib
import requests
import os
from urllib.parse import urlencode
from dotenv import load_dotenv

from .logging_config import setup_logger
from .exceptions import BinanceAPIException

load_dotenv()

logger = setup_logger()


class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.secret_key = os.getenv("BINANCE_SECRET_KEY")
        self.base_url = os.getenv("BASE_URL")

        if not self.api_key or not self.secret_key:
            raise ValueError("API keys not found in environment variables.")

    def _sign(self, params: dict) -> str:
        """Generate HMAC SHA256 signature."""
        query_string = urlencode(params)
        signature = hmac.new(
            self.secret_key.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _headers(self):
        return {
            "X-MBX-APIKEY": self.api_key
        }

    def send_signed_request(self, http_method: str, endpoint: str, params: dict):
        """Send signed request to Binance Futures Testnet."""

        params["timestamp"] = int(time.time() * 1000)
        params["recvWindow"] = 5000

        signature = self._sign(params)
        params["signature"] = signature

        url = f"{self.base_url}{endpoint}"

        try:
            logger.info(f"Sending {http_method} request to {url}")
            logger.info(f"Request Params: {params}")

            if http_method == "POST":
                response = requests.post(url, headers=self._headers(), params=params)
            elif http_method == "GET":
                response = requests.get(url, headers=self._headers(), params=params)
            else:
                raise ValueError("Unsupported HTTP method")

            logger.info(f"Response Status: {response.status_code}")
            logger.info(f"Response Body: {response.text}")

            if response.status_code != 200:
                raise BinanceAPIException(response.json())

            return response.json()

        except requests.exceptions.RequestException as e:
            logger.error(f"Network error: {str(e)}")
            raise