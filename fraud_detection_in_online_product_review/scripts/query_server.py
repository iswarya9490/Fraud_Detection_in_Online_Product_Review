import http.cookiejar, urllib.request, urllib.parse

base = 'http://127.0.0.1:8000'

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

# login
login_data = urllib.parse.urlencode({'username': 'admin', 'password': 'admin'}).encode('utf-8')
resp = opener.open(urllib.request.Request(base + '/', data=login_data))
print('login status', resp.getcode())

# submit review
review_text = "This product is terrible, it broke immediately and the seller refused a refund. It is a scam."
detect_data = urllib.parse.urlencode({'keyword': review_text}).encode('utf-8')
resp = opener.open(urllib.request.Request(base + '/Detect_Product_Review_Type/', data=detect_data))
body = resp.read().decode('utf-8')

# Find prediction
if 'Prediction Result' in body:
    start = body.find('Prediction Result')
    snippet = body[start:start+200]
    print(snippet)
else:
    print('No prediction found in response')
