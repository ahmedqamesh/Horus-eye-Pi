from alchemyapi import AlchemyAPI

demo_html = "<h1>Welcome to the IoT Web Server</h1><p>This is a simple web server running on Raspberry Pi!</p>"
response = AlchemyAPI().html("text/html", demo_html)
print(response)

if "score" in response["docSentiment"]:
    print("Sentiment: %s" % response["docSentiment"]["type"])
    print("Score: %s" % response["docSentiment"]["score"])
    