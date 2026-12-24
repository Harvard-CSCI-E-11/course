"""
lab2 tester
"""

import re
import os
import tempfile
import urllib
import urllib.request
import crossplane               # type: ignore // parser for nginx files

# pylint: disable=unused-import
from e11.e11core.decorators import timeout
from e11.e11core.testrunner import TestRunner
from e11.e11core.assertions import TestFail
from e11.e11core.constants import COURSE_DOMAIN
from e11.e11core.utils import get_logger
from e11.lab_tests.lab_common import test_autograder_key_present, DEFAULT_TEST_TIMEOUT

# Imported test functions are used by test discovery system (see grader.collect_tests_in_definition_order)
imported_tests = [
    test_autograder_key_present,
]
LOGGER = get_logger("testrunner")
STUDENT_USER = 'student'
STUDENT_AUTH = 'secret'

def get_nginx_servers(tr):
    servers = set()
    try:
        text = tr.read_file("/etc/nginx/sites-available/default")
    except Exception as e:  # pragma: no cover - surfaced to student clearly
        raise TestFail("Cannot read /etc/nginx/sites-available/default") from e

    # Handle any includes if we are running on a remote system
    if tr.ctx.get('grade_with_ssh'):
        include_count = 0
        pat = re.compile(r"^\s+include (.*);", re.I|re.M)
        while m := pat.search(text):
            fname = m.group(1)
            LOGGER.debug("reading include file %s",fname)
            text = text[:m.span()[0]] + tr.read_file(fname) + text[m.span()[1]:]
            include_count += 1
            if include_count > 100:
                raise TestFail("too many levels of include")

    if os.getenv("LOG_LEVEL","INFO")=="DEBUG":
        print("text:")
        for _ in enumerate(text.split("\n"),1):
            print(_)

    wrapped = f"http {{\n{text}\n}}\n"
    with tempfile.NamedTemporaryFile(mode='w+') as tf:
        tf.write(wrapped)
        tf.seek(0)
        data =  crossplane.parse(tf.name)
    LOGGER.debug("crossplane returned %s",data)
    if data['status'] != 'ok':
        raise TestFail(f"Crossplane cannot parse /etc/nginx/sites-available/default: {data['errors']}")
    for config in data['config']: # pylint: disable=too-many-nested-blocks
        if config['status'] != 'ok':
            raise TestFail("nginx sites file config status is not okay")
        for parsed in config['parsed']:
            if parsed['directive']=='http':
                for http_block in parsed['block']:
                    if http_block['directive']=='server':
                        for server_block in http_block['block']:
                            if server_block['directive']=='server_name':
                                for arg in server_block['args']:
                                    servers.add(arg)
    return servers

def get_cert_organization(cert):
    for tpl in cert['issuer']:
        for (k,v) in tpl:
            if k=='organizationName':
                return v
    return None

def domain(tr):
    return f"{tr.ctx.smashedemail}.{COURSE_DOMAIN}"

@timeout(DEFAULT_TEST_TIMEOUT)
def test_hostname( tr:TestRunner ):
    """
    See if the hostname program works
    """
    r = tr.run_command("hostname")
    if r.exit_code !=0:
        raise TestFail("hostname command does not work")
    return f"hostname: {r.stdout.strip()}"

@timeout(DEFAULT_TEST_TIMEOUT)
def test_nginx( tr:TestRunner ):
    """
    See if the nginx program is installed
    """
    servers = get_nginx_servers(tr)
    d = domain(tr)
    if d not in servers:
        raise TestFail(f"{d} not in nginx config file")
    return f"{d} in nginx config file"

@timeout(DEFAULT_TEST_TIMEOUT)
def test_home( tr:TestRunner ):
    """
    See if the home certificate is installed.
    """
    d = domain(tr)
    url = f"https://{d}/"
    r = tr.http_get(url, tls_info=True)
    if r.status != 200:
        raise TestFail(f"could not read {url}. certificate: {r.cert}")
    org = get_cert_organization(r.cert)
    if org!="Let's Encrypt":
        raise TestFail(f"TLS certificate issued by {org} and not Let's Encrypt")
    return f"Successfully read {url}. Certificate is valid from Let's Encrypt"

@timeout(DEFAULT_TEST_TIMEOUT)
def test_public( tr:TestRunner ):
    """
    See if the hostname program works
    """
    d = domain(tr)
    url = f"https://{d}/public.html"
    r = tr.http_get(url, tls_info=False)
    if r.status != 200:
        raise TestFail(f"could not read {url}")
    return f"Successfully read {url}."

def confidential_url(tr: TestRunner) -> str:
    return f"https://{domain(tr)}/confidential/confidential.html"

class _Lab2AuthHandler(urllib.request.HTTPBasicAuthHandler):
    """A public page can return 200 before urllib ever sends credentials."""
    sent_credentials = False

    def http_request(self, req):
        self.sent_credentials = req.has_header("Authorization")
        return req

    https_request = http_request

@timeout(DEFAULT_TEST_TIMEOUT)
def test_confidential_no_password( tr:TestRunner ):
    """Require an authentication challenge on the assigned page."""
    url = confidential_url(tr)
    r = tr.http_get(url, tls_info=False)
    if r.status == 200:
        raise TestFail(f"No password protection on {url}: received HTTP 200 without a password")
    if r.status != 401:
        raise TestFail(f"Expected HTTP 401 for {url} without a password, got {r.status}")
    return f"Received HTTP 401 for {url} without a password"

@timeout(DEFAULT_TEST_TIMEOUT)
def test_confidential_password( tr:TestRunner ):
    """Check that the assigned credentials allow access to the same page."""
    url = confidential_url(tr)
    password_mgr = urllib.request.HTTPPasswordMgrWithDefaultRealm()
    password_mgr.add_password(None, url, STUDENT_USER, STUDENT_AUTH)
    handler = _Lab2AuthHandler(password_mgr)

    r = tr.http_get(url, handler=handler, tls_info=False)
    if r.status != 200:
        raise TestFail(f"Could not access {url} with username '{STUDENT_USER}' password '{STUDENT_AUTH}'")
    if not handler.sent_credentials:
        raise TestFail(f"{url} returned HTTP 200 without requesting credentials")
    return f"Correctly accessed {url} with {STUDENT_USER}/{STUDENT_AUTH}"
