import requests

## http get implementation

url="https://jsonplaceholder.typicode.com/posts/1"

response=requests.get(url)

print("http response object:",response)
print("http response code:",response.status_code)
print("http response headers:",response.headers)
print("http response text:",response.text)
print("http response type:",type(response))

json_response=response.json()

print("type of json_response:",type(json_response))
print("user id from json object:", json_response["userId"])
print("id from json object:", json_response["id"])
print("title from json object:", json_response["title"])
print("body from json object:", json_response["body"])

## http get with query param
print("\n---------------------------------------------------------------------------------------------------------------------------\n")

url="https://jsonplaceholder.typicode.com/posts"
params={
    "userId":1
}

response=requests.get(url,params=params)

print("Status code | http response for get with params:",response.status_code)
print("URL | http response for get with params:",response.url)
print("http response for get with params:",response.json())
print("http response for get with params:",len(response.json()))

## http post implementation
print("\n---------------------------------------------------------------------------------------------------------------------------\n")
post_url="https://jsonplaceholder.typicode.com/posts"

json_input={
    "title":"Learning HTTP APIs",
    "body":"My first POST request using Python",
    "userId":1
}

post_response=requests.post(post_url,json=json_input)

print("http post response status:",post_response.status_code)
print("http post response header:",post_response.headers)
print("http post response text:",post_response.text)
print("http post response object:",post_response.json())
print("http post response object type:",type(post_response.json()))

## put and patch syntaxes | similar implementation as post
#requests.put(url, json=data)
#requests.patch(url, json=data)

## delete implementation

delete_url = "https://jsonplaceholder.typicode.com/posts/1"

delete_response = requests.delete(delete_url)

print("DELETE status code:", delete_response.status_code)
print("DELETE response headers:", delete_response.headers)
print("DELETE response body:", delete_response.text)
print("DELETE response type:", type(delete_response))

## http status code error handling

def http_error_handling():
    try:
        invalid_url="https://jsonplaceholder.typicode.com/invalid"

        response=requests.get(invalid_url,timeout=5)
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print("http error with error",error)
    except requests.exceptions.Timeout as timeoutError:
            print("http error with timeoutError",timeoutError)
    except requests.exceptions.ConnectTimeout as contimeoutError:
        print("http error with contimeoutError",contimeoutError)
    except requests.exceptions.RequestException as reqError:
        print("http error with reqError",reqError)
    else:
        print("successful response received:",response.text)

http_error_handling()