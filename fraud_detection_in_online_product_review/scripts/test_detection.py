import http.cookiejar
import urllib.request
import urllib.parse

# Use the running local server
base = 'http://127.0.0.1:8000'

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# Login as admin (login page is at the root path)
login_data = urllib.parse.urlencode({'username': 'admin', 'password': 'admin'}).encode('utf-8')
resp = opener.open(urllib.request.Request(base + '/', data=login_data))
print('login status:', resp.getcode())

# Submit a suspicious/fraud-like review
review_text = "This product is terrible, it broke immediately and the seller refused a refund. It is a scam."
detect_data = urllib.parse.urlencode({'keyword': review_text}).encode('utf-8')
resp = opener.open(urllib.request.Request(base + '/Detect_Product_Review_Type/', data=detect_data))
body = resp.read().decode('utf-8')

print('Contains "Fraud Review"?', 'Fraud Review' in body)
print('Contains "No Fraud Review"?', 'No Fraud Review' in body)
print('--- snippet around prediction ---')
idx = body.find('Fraud Review')
if idx == -1:
    idx = body.find('No Fraud Review')
if idx != -1:
    start = max(0, idx - 150)
    end = min(len(body), idx + 150)
    print(body[start:end])
else:
    print('No prediction string found in response.')
