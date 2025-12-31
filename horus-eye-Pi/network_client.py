import http.client
## There is no need to create a socket object manually
## you can interacrt with HTTP servers using the http.client module 
## e.g. Google Maps, Wikipedia, your own web server, etc.
conn=http.client.HTTPSConnection("www.google.com")
conn.request("GET","/")
r1=conn.getresponse()
print(r1.status,r1.reason)
data1=r1.read()
print(data1[:1000])