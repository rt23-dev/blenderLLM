"""
Claude API Client using httpx for async requests
"""
import json
import asyncio
from typing import Optional, Dict, List, AsyncGenerator

try:
    import httpx
    HTTPX_AVAILABLE = True
except ImportError:
    httpx = None
    HTTPX_AVAILABLE = False

# Check if h2 is available for HTTP/2 support
# httpx requires h2 to be installed when http2=True
try:
    import h2
    H2_AVAILABLE = True
except ImportError:
    h2 = None
    H2_AVAILABLE = False

class ClaudeClient:
    def __init__(self, api_key: str, model: str = "claude-3-5-sonnet-20241022"):
        if not HTTPX_AVAILABLE:
            raise ImportError(
                "httpx is required but not installed. "
                "Install it in Blender's Python environment. "
                "See README.md for instructions."
            )
        self.api_key = api_key
        self.model = model
        self.base_url = "https://api.anthropic.com/v1"
        # Reduced timeout: 60s connect, 120s read (was 300s total)
        self.timeout = httpx.Timeout(60.0, read=120.0)
        # Persistent client with connection pooling for better performance
        self._client: Optional[httpx.AsyncClient] = None
        self._cancelled = False
    
    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create persistent HTTP client with connection pooling"""
        if self._client is None:
            # Create client with connection pooling
            # Use HTTP/2 if h2 is available, otherwise fall back to HTTP/1.1
            limits = httpx.Limits(max_keepalive_connections=10, max_connections=20)
            try:
                # Try with HTTP/2 if available
                self._client = httpx.AsyncClient(
                    timeout=self.timeout,
                    limits=limits,
                    http2=H2_AVAILABLE,  # Use HTTP/2 only if h2 is available
                )
            except ImportError as e:
                # If h2 error occurs (shouldn't happen with our check, but just in case)
                if "h2" in str(e).lower():
                    # Fall back to HTTP/1.1
                    self._client = httpx.AsyncClient(
                        timeout=self.timeout,
                        limits=limits,
                        http2=False,  # Force HTTP/1.1
                    )
                else:
                    raise
        elif hasattr(self._client, 'is_closed') and self._client.is_closed:
            # Recreate if closed
            limits = httpx.Limits(max_keepalive_connections=10, max_connections=20)
            try:
                # Try with HTTP/2 if available
                self._client = httpx.AsyncClient(
                    timeout=self.timeout,
                    limits=limits,
                    http2=H2_AVAILABLE,  # Use HTTP/2 only if h2 is available
                )
            except ImportError as e:
                # If h2 error occurs, fall back to HTTP/1.1
                if "h2" in str(e).lower():
                    self._client = httpx.AsyncClient(
                        timeout=self.timeout,
                        limits=limits,
                        http2=False,  # Force HTTP/1.1
                    )
                else:
                    raise
        return self._client
    
    def cancel(self):
        """Cancel ongoing requests"""
        self._cancelled = True
        # Note: Client will be closed on next async operation or when close() is called
    
    async def _close_client(self):
        """Close the HTTP client"""
        if self._client:
            try:
                if not (hasattr(self._client, 'is_closed') and self._client.is_closed):
                    await self._client.aclose()
            except Exception:
                pass  # Ignore errors when closing
            finally:
                self._client = None
    
    async def close(self):
        """Close the client (call when done)"""
        await self._close_client()
        
    async def _make_request(self, messages: List[Dict], system: Optional[str] = None, max_tokens: int = 4096) -> Dict:
        """Make an async request to Claude API using persistent client"""
        if self._cancelled:
            raise asyncio.CancelledError("Request cancelled")
        
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
        }
        
        if system:
            payload["system"] = system
        
        # Use persistent client with connection pooling
        client = await self._get_client()
        
        try:
            response = await client.post(
                f"{self.base_url}/messages",
                headers=headers,
                json=payload
            )
            
            if self._cancelled:
                raise asyncio.CancelledError("Request cancelled")
            
            # Better error handling
            if response.status_code == 404:
                error_text = response.text
                raise httpx.HTTPStatusError(
                    f"404 Not Found - API endpoint not found. "
                    f"URL: {self.base_url}/messages\n"
                    f"Response: {error_text}\n"
                    f"Please check your API key and model name.",
                    request=response.request,
                    response=response
                )
            
            response.raise_for_status()
            return response.json()
        except asyncio.CancelledError:
            raise
        except httpx.HTTPStatusError as e:
            # Provide more detailed error information
            if e.response is not None:
                try:
                    error_data = e.response.json()
                    error_msg = error_data.get("error", {}).get("message", str(e))
                except:
                    error_msg = e.response.text or str(e)
                raise Exception(f"API Error ({e.response.status_code}): {error_msg}")
            raise
    
    async def chat(self, messages: List[Dict], system: Optional[str] = None, max_tokens: int = 4096) -> str:
        """Send a chat request and return the text response"""
        response = await self._make_request(messages, system, max_tokens)
        return response["content"][0]["text"]
    
    async def stream_chat(self, messages: List[Dict], system: Optional[str] = None, max_tokens: int = 4096) -> AsyncGenerator[str, None]:
        """Stream chat responses using persistent client"""
        if self._cancelled:
            raise asyncio.CancelledError("Request cancelled")
        
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "stream": True,
        }
        
        if system:
            payload["system"] = system
        
        # Use persistent client with connection pooling
        client = await self._get_client()
        
        try:
            async with client.stream(
                "POST",
                f"{self.base_url}/messages",
                headers=headers,
                json=payload
            ) as response:
                if self._cancelled:
                    raise asyncio.CancelledError("Request cancelled")
                
                if response.status_code == 404:
                    error_text = await response.aread()
                    raise httpx.HTTPStatusError(
                        f"404 Not Found - API endpoint not found. "
                        f"URL: {self.base_url}/messages\n"
                        f"Response: {error_text.decode()}\n"
                        f"Please check your API key and model name.",
                        request=response.request,
                        response=response
                    )
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if self._cancelled:
                        raise asyncio.CancelledError("Request cancelled")
                    if line.startswith("data: "):
                        data_str = line[6:]  # Remove "data: " prefix
                        if data_str == "[DONE]":
                            break
                        try:
                            data = json.loads(data_str)
                            if "delta" in data and "text" in data["delta"]:
                                yield data["delta"]["text"]
                        except json.JSONDecodeError:
                            continue
        except asyncio.CancelledError:
            raise
        except httpx.HTTPStatusError as e:
            if e.response is not None:
                try:
                    error_data = await e.response.aread()
                    error_json = json.loads(error_data.decode())
                    error_msg = error_json.get("error", {}).get("message", str(e))
                except:
                    error_msg = str(e)
                raise Exception(f"API Error ({e.response.status_code}): {error_msg}")
            raise

