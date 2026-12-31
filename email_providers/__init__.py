"""
Email providers package for ChatGPT registration tool.
"""

from .common import EmailProvider, EmailProviderError, EmailTimeoutError
from .duckmail import DuckMailProvider
from .yyds import YYDSProvider
from .cloudflare import CloudflareProvider
from .outlook import OutlookProvider
from .cloudflare_temp import CloudflareTempProvider

__all__ = [
    "EmailProvider",
    "EmailProviderError",
    "EmailTimeoutError",
    "DuckMailProvider",
    "YYDSProvider",
    "CloudflareProvider",
    "OutlookProvider",
    "CloudflareTempProvider",
]

# Provider registry -- the single source of truth (chatgpt_register_ttk no
# longer keeps its own if/elif factory).
#
# Not registered on purpose:
# - "cloudflare": legacy Worker implementation (cloudflare.py), superseded by
#   "cloudflare_temp"; kept only for reference and old deployments.
# - "yyds": no inbox API implemented (get_inbox hits api.yyds.com, which does
#   not exist); YYDSProvider now raises NotImplementedError on construction.
PROVIDERS = {
    "duckmail": DuckMailProvider,
    "mail_tm": DuckMailProvider,  # Same implementation
    "outlook": OutlookProvider,
    "cloudflare_temp": CloudflareTempProvider,
}

def get_provider(name: str, config: dict = None):
    """Get email provider by name; unknown names raise instead of falling back."""
    key = str(name or "").strip().lower()
    provider_class = PROVIDERS.get(key)
    if not provider_class:
        known = ", ".join(sorted(PROVIDERS))
        raise ValueError(f"Unknown or unsupported email provider: {name!r} (available: {known})")
    return provider_class(config)
