import requests  # Import the requests library to handle HTTP requests
from randomuser import RandomUser
## Dynamic routes are used in web frameworks and APIs to create RESTful endpoints
def user_agent():
    #=========================================
    r_user = RandomUser()
    #we get a list of random 10 users.
    some_list = r_user.generate_users(10)
    for user in some_list:
        print (user.get_full_name()," ",user.get_email())           

def send_http_request(url=None,params=None, set_or_get='GET',json_obj=None):
    #=========================================
    # Send a GET request to the URL   
    print(f"----------------------------------------------\n")
    if set_or_get=='GET':
        r= requests.get(url, params=params)
    elif set_or_get=='POST':
        r= requests.post(url, json = json_obj, data=params)
    else:
        print("Only GET and POST methods are supported")
        return None

    print(f"Sending a {set_or_get} request to the URL: {r.url}\n") 
    print(f"status_code:{r.status_code}\n")
    # View the request headers
    print(f"REQUEST headers:{r.request.headers}\n")
    # View the request Body
    print(f"REQUEST body: {r.request.body}\n")
    # View the response headers
    print(f"RESPONSE headers:{r.headers}\n")
    # View the response Body
    print(f"RESPONSE body:{r.text}\n")
    # Accessing Response Headers
    #print(r.headers["date"])
    # Content-Type indicates the type of data:
    print(r.headers["Content-Type"])
    # Content-Length indicates the size of the response body in bytes:
    #print(r.headers["Content-Length"])
    #print(f"header_encoding: {r.encoding}\n")
    return r

def main_http():
    
    #send_request=send_http_request(url="https://www.ibm.com/")
    # load other types of data for non-text requests
    #send_img_request=send_http_request(url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/IDSNlogo.png')
    # Define a path to save the image locally
    # img_path=os.path.join(os.getcwd(),'image.png')
    # print(f"Image will be saved in the path: {img_path}\n")
    # # Access the body of the response we use the attribute 
    # with open(img_path,'wb') as f:
    #     f.write(send_img_request.content)
    #Image.open(path).show()
    # send a GET request to the server.
    # send_text_request= send_http_request(url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0101EN-SkillsNetwork/labs/Module%205/data/Example1.txt')
    # txt_path=os.path.join(os.getcwd(),'text.txt')
    # print(f"Text will be saved in the path: {txt_path}\n")
    # with open(txt_path,'wb') as f:
    #     f.write(send_text_request.content)
    
    # Get Request with URL Parameters
    url_get='http://httpbin.org/get'
    payload_get={"name":"Joseph","ID":"123"}
    #send_get_response=send_http_request(url=url_get, params=payload_get)
    #print(send_get_response.json()['args'])

    # Post Request with URL Parameters
    # a POST is used to send data to a server in a REQUEST BODY
    url_post='http://httpbin.org/post'
    send_post_response= send_post_response=send_http_request(url=url_post,
                                                            params=None,
                                                            set_or_get='POST')
    try:
        send_post_response.json()['form']
    except Exception as e:
        print("Error:", e)

    print(f"----------------------------------------------\n")

def sentiment_analyzer(text_to_analyse):  # Define a function named sentiment_analyzer that takes a string input (text_to_analyse)
    url = 'https://sn-watson-sentiment-bert.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/SentimentPredict'  # URL of the sentiment analysis service
    json_obj = { "raw_document": { "text": text_to_analyse } }  # Create a dictionary with the text to be analyzed
    header = {"grpc-metadata-mm-model-id": "sentiment_aggregated-bert-workflow_lang_multi_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = json_obj, headers=header)  # Send a POST request to the API with the text and headers
    response=send_http_request(url=url_post,
                    json_obj=json_obj,
                    params=None,
                    set_or_get='POST')
    return response.text  # Return the response text from the API
def main():
    pass

if __name__ == "__main__":
    #main_http()
    #user_agent()
    sample_text = "I am so happy to have a new job! I am looking forward to learning new skills and meeting new people."
    sentiment_result = sentiment_analyzer(sample_text)
    print(f"Sentiment analysis result: {sentiment_result}\n")