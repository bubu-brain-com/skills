# Select service

Use only the configured, authorized service. Direct Microstack requests use the local loopback profile and X-UMEM-Internal-Token. Keep the internal token on that host. Never forward it to a gateway, proxy, redirect or log. A remote gateway uses trusted HTTPS and its own scoped credentials. X-Tenant-ID selects the tenant and does not grant access. Do not assume a default tenant, port or session. For MCP, the connection determines core access. Inspect the tools actually offered.

Check permissions and service identity first. A failed authentication, missing scope or incompatible schema requires a stop. Do not switch tenants or fall back to another store. Keep credentials outside examples and prompts.
