import os
import sys
import django

# Ensure the project root is on sys.path so the settings module can be imported
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fraud_detection_in_online_product_review.settings')
django.setup()

from django.test import Client

client = Client()

# login (root path)
resp = client.post('/', {'username': 'admin', 'password': 'admin'})
print('login status', resp.status_code)

review_text = "This product is terrible, it broke immediately and the seller refused a refund. It is a scam."
resp = client.post('/Detect_Product_Review_Type/', {'keyword': review_text})
print('detect status', resp.status_code)

content = resp.content.decode('utf-8')

# Extract prediction from the rendered HTML
import re
match = re.search(r'Prediction Result\s*:\s*(.*?)\s*<', content, flags=re.DOTALL)
if match:
    prediction = match.group(1).strip()
    print('prediction:', prediction)
else:
    print('could not find prediction in response')

# Optionally show a short snippet around where prediction appears
if match:
    start = max(0, match.start(1) - 80)
    end = min(len(content), match.end(1) + 80)
    print('--- snippet ---')
    print(content[start:end])
