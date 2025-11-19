# Troubleshooting Guide

## 404 Error

If you're getting a 404 error, here are the most common causes and solutions:

### 1. Check Your API Key
- Make sure your API key is correct and active
- Get a new key from: https://console.anthropic.com/
- Ensure the key has access to the Messages API

### 2. Check Model Name
The model name must be exact. Common valid model names:
- `claude-3-5-sonnet-20241022` (default)
- `claude-3-5-haiku-20241022`
- `claude-3-opus-20240229`
- `claude-3-sonnet-20240229`
- `claude-3-haiku-20240307`

**To check/fix:**
1. Go to Preferences → Add-ons → LLM Blender Assistant
2. Check the "Claude Model" field
3. Make sure it matches one of the valid model names above

### 3. Check API Endpoint
The addon uses: `https://api.anthropic.com/v1/messages`

If you're behind a proxy or firewall, make sure this endpoint is accessible.

### 4. Test Your API Key
You can test your API key using curl:

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: YOUR_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

If this works, the issue is with the addon configuration. If it doesn't, the issue is with your API key or account.

### 5. Check API Version
The addon uses API version `2023-06-01`. If Anthropic has updated their API, you may need to update the addon.

### 6. Common Issues

**"404 Not Found" with correct API key:**
- Your API key might not have access to the Messages API
- Try creating a new API key
- Check your Anthropic account status

**"404 Not Found" immediately:**
- Check the model name in preferences
- Make sure there are no extra spaces in the model name
- Try a different model (e.g., `claude-3-5-haiku-20241022`)

**Error shows URL but still 404:**
- The endpoint URL might have changed
- Check Anthropic's API documentation for updates

## Other Common Errors

### "API error: overloaded"

This error means Anthropic's API is currently overloaded or you've hit a rate limit. This can happen for two main reasons:

**1. Rate Limiting (429 status code):**
- You're making too many requests too quickly
- Your API key has hit its rate limit
- Anthropic limits requests per minute/hour based on your account tier

**2. Service Overload (503 status code):**
- Anthropic's servers are temporarily overloaded
- High demand is causing temporary service unavailability
- This is usually temporary and resolves automatically

**Solutions:**

1. **Wait and retry:**
   - Wait 30-60 seconds before trying again
   - The overload is usually temporary
   - Service typically recovers within a few minutes

2. **Reduce request frequency:**
   - Don't send multiple requests in quick succession
   - Wait a few seconds between requests
   - If using the addon frequently, space out your requests

3. **Check your API usage:**
   - Visit https://console.anthropic.com/ to check your usage limits
   - Free tier accounts have lower rate limits
   - Paid accounts have higher limits

4. **Try a different model:**
   - If one model is overloaded, try a different one
   - For example, switch from `claude-3-5-sonnet-20241022` to `claude-3-5-haiku-20241022`
   - Haiku is faster and may have better availability

5. **Check Anthropic's status:**
   - Visit https://status.anthropic.com/ to see if there's a known outage
   - Check their status page for service updates

6. **Upgrade your account (if rate limited):**
   - If you consistently hit rate limits, consider upgrading to a paid tier
   - Paid tiers have significantly higher rate limits

**Best practices to avoid overload errors:**
- Don't spam requests - wait a few seconds between requests
- Use shorter prompts when possible to reduce processing time
- Consider using the "Skip Planning" option for faster, simpler requests
- If you need to make many requests, implement a delay between them

**Note:** The addon doesn't automatically retry on overload errors. If you get this error, wait a moment and try your request again manually.

### "API Error (529): Service Overloaded"

Error 529 is an unofficial HTTP status code that means the service is temporarily overloaded and cannot process your request. This is similar to error 503 but specifically indicates server overload.

**What causes it:**
- **Server overload** - Anthropic's servers (or their CDN/Cloudflare) are experiencing high traffic
- **Temporary capacity issues** - The service is temporarily unable to handle all requests
- **Maintenance periods** - Servers may be undergoing maintenance
- **Sudden traffic spikes** - A surge in API usage has overwhelmed the system

**Solutions:**

1. **Wait and retry (most common fix):**
   - Wait 1-2 minutes before trying again
   - Error 529 is almost always temporary
   - The service typically recovers quickly once load decreases

2. **Exponential backoff:**
   - If you get 529, wait 30 seconds and retry
   - If it fails again, wait 60 seconds
   - If it fails again, wait 2 minutes
   - Continue increasing wait time if needed

3. **Check service status:**
   - Visit https://status.anthropic.com/ to see if there's a known issue
   - Check Anthropic's status page for service updates
   - Look for announcements about maintenance or outages

4. **Reduce request load:**
   - Don't send multiple requests simultaneously
   - Space out your requests by at least 5-10 seconds
   - If you have multiple Blender instances running, close some

5. **Try a different model:**
   - Switch to a lighter model like `claude-3-5-haiku-20241022`
   - Haiku processes faster and may have better availability
   - Heavier models (like Opus) may be more affected by overload

6. **Use shorter prompts:**
   - Reduce the complexity of your requests
   - Shorter prompts process faster and reduce server load
   - Consider using "Skip Planning" for simpler requests

7. **Check your network:**
   - Sometimes network issues can appear as 529 errors
   - Try refreshing your internet connection
   - If on a corporate network, check if there are any restrictions

**Difference from other errors:**
- **429 (Rate Limit):** You're sending too many requests - slow down
- **503 (Service Unavailable):** General service unavailability
- **529 (Service Overloaded):** Server is overloaded - wait and retry

**Important:** Error 529 is a temporary condition. The service should recover automatically. There's nothing wrong with your API key or configuration - you just need to wait for the service to handle the current load.

### "httpx not installed"
Install httpx in Blender's Python environment (see README.md)

### "h2 packet not installed"
The addon now automatically falls back to HTTP/1.1 if h2 is not installed, so this error should no longer occur. If you want HTTP/2 support for better performance, install h2 in Blender's Python environment.

### "API key required"
Set your API key in Preferences → Add-ons → LLM Blender Assistant

### "Code execution failed"
- Check the error message for details
- The generated code might have issues
- Try a simpler prompt

## Getting Help

If you're still having issues:
1. Check the error message in the status panel - it should show more details now
2. Check Blender's console for full error traceback
3. Verify your API key works with the curl command above
4. Make sure you're using a valid model name

