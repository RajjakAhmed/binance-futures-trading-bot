class BinanceAPIException(Exception):
    def __init__(self, error_response):
        self.error_response = error_response
        message = error_response.get("msg", "Binance API Error")
        super().__init__(message)