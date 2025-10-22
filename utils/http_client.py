## utils/http_client.py

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry




def make_retrying_session(
    total=3,
    backoff_factor=1.0,
    status_forcelist=(429, 500, 502, 503, 504),
    allowed_methods=("HEAD", "GET", "OPTIONS"),
    connect=3,
    read=3,
):
    """
    Build a requests.Session that retries on transient HTTP/network errors.
    Only idempotent methods are retried by default.
    """
    sess = requests.Session()


    retry = Retry(
        total=total,
        connect=connect,
        read=read,
        status=total,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
        allowed_methods=set(m.upper() for m in allowed_methods),
        raise_on_status=False,
        respect_retry_after_header=True,
    )


    adapter = HTTPAdapter(max_retries=retry)
    sess.mount("https://", adapter)
    sess.mount("http://", adapter)
    return sess