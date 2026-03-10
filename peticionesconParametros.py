import requests
url_get='http://httpbin.org/get'

payload={"name":"Joseph","ID":"123"}

r=requests.get(url_get,params=payload)
print(r.text)
print(r.url)
print(r.headers)
print(r.status_code)
print(r.content)
print(r.request.body)
print(r.json())
print(r.headers['Content-Type'])
print(r.headers['Content-Length'])
print(r.headers['Date'])
print(r.headers['Server'])
print(r.headers['Connection'])

#Post request

url_post='http://httpbin.org/post'
payload={"name":"Joseph","ID":"123"}
r_post=requests.post(url_post,data=payload)
print("Post request URL", r_post.url)
print("Get request URL", r.url)

#print("POST request body:",r_post.request.body)
#print("GET request body:",r.request.body)
print("POST request URL:", r_post.url)  # Use r_post instead of response

r_post.json()['form']['name']