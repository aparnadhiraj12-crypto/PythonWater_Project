import requests
r = requests.get('http://127.0.0.1:5000')
print('Status', r.status_code)
print(r.text[:1500])
