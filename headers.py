import json
from base64 import b64encode


USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 '
    'Electron/33.0.0 Safari/537.36'
)
BROWSER_VERSION = '131.0.0.0'
BUILD_NUMBER = 360320
SUPER_PROPERTIES_LOCALE = 'vi-VN'

_cached_headers = None


def _get_super_properties():
    properties = {
        'os': 'Windows',
        'browser': 'Chrome',
        'device': '',
        'system_locale': SUPER_PROPERTIES_LOCALE,
        'browser_user_agent': USER_AGENT,
        'browser_version': BROWSER_VERSION,
        'os_version': '10',
        'referrer': '',
        'referring_domain': '',
        'referrer_current': '',
        'referring_domain_current': '',
        'release_channel': 'stable',
        'client_build_number': BUILD_NUMBER,
        'client_event_source': None,
    }
    encoded = b64encode(
        json.dumps(properties, separators=(',', ':')).encode('utf-8')
    ).decode('ascii')
    return properties, encoded


async def get_headers(session=None, proxy=None, proxy_auth=None, token=None, refresh=False):
    global _cached_headers

    if _cached_headers is None or refresh:
        _, encoded = _get_super_properties()
        _cached_headers = {
            'Accept': '*/*',
            'Accept-Language': 'en-US',
            'Cache-Control': 'no-cache',
            'Origin': 'https://discord.com',
            'Pragma': 'no-cache',
            'Referer': 'https://discord.com/channels/@me',
            'User-Agent': USER_AGENT,
            'X-Discord-Locale': 'en-US',
            'X-Super-Properties': encoded,
            'sec-ch-ua': '"Chromium";v="131", "Not_A Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'x-debug-options': 'bugReporterEnabled',
            'priority': 'u=1, i',
        }

    headers = _cached_headers.copy()
    if token is not None:
        headers['Authorization'] = token
    return headers
