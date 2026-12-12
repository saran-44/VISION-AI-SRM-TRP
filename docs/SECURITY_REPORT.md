# VISION AI Security Report

Passwords use scrypt. Sessions use hashed server-side tokens and HttpOnly SameSite=Strict cookies.
State-changing APIs require the X-VisionAI CSRF header. Role checks cover security, operator and admin actions.
Camera addresses are validated and credentials are redacted. Evidence is served by event IDs, not user paths.
The API binds to localhost by default and requires explicit LAN/public-host opt-in rules.
