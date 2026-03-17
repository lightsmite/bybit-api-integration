import aiohttp
import hmac
import hashlib
import time

class BybitClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = "https://api.bybit.com"
    
    def _generate_signature(self, params):
        query_string = '&'.join([f"{k}={v}" for k, v in sorted(params.items())])
        return hmac.new(self.api_secret.encode(), query_string.encode(), hashlib.sha256).hexdigest()
    
    async def get_balance(self):
        """Fetch account balance"""
        timestamp = int(time.time() * 1000)
        params = {"api_key": self.api_key, "timestamp": timestamp}
        params["sign"] = self._generate_signature(params)
        
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{self.base_url}/v2/private/wallet/balance", params=params) as resp:
                return await resp.json()
