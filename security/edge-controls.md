# Edge security guidance

Cloudflare is not deployed in the local Compose stack. For an authorized demo deployment, place the app behind Cloudflare or an equivalent WAF/reverse proxy; rate-limit login and job creation; enable suitable managed WAF rules and bot challenges; restrict admin routes; and log request IDs and rule actions.

Limitations: WAFs do not fix broken authorization, exposed secrets, or insecure business logic. Rate limits require tuning and cannot stop all distributed scraping.
