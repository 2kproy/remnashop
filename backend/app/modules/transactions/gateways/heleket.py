from typing import cast

from app.modules.gateways import HeleketSettings
from app.modules.transactions.gateways.cryptomus import CryptomusGateway


# Docs: https://doc.heleket.com/
class HeleketGateway(CryptomusGateway):
    settings_model = HeleketSettings
    API_BASE = "https://api.heleket.com"

    @property
    def api_base(self) -> str:
        # the dashboard's address, saved as a base URL (no query or fragment)
        api_url = cast(HeleketSettings, self.settings).api_url
        return api_url.rstrip("/") if api_url else self.API_BASE
