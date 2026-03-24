import os

class Config:
    PROJECT_NAME: str = "BackendAPI"
    API_V1_STR: str = "/api/v1"
    # Add other configurations here

    # Cloudflare Tunnel configuration
    CLOUDFLARE_TUNNEL_DOMAIN: str = os.getenv("CLOUDFLARE_TUNNEL_DOMAIN", "xiiixii.com")
    CLOUDFLARE_TUNNEL_PORT: int = int(os.getenv("CLOUDFLARE_TUNNEL_PORT", "1312"))
