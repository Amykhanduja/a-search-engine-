
#  import the libraries json and exa 
import json
from exa_py import Exa

#  load the json file where i have stored the api key i used to make this project 
with open('api.json') as f:
    # loading the json file into a python dictionary
    api = json.load(f)

#  create an instance of the Exa class
exa = Exa(api["EXA_API_KEY"])
#  call the function to get the data from the api and have a user input to get the data from the api
query =input ('search here :')

#  we will use try and except to handle any errors that may occur during the execution of the code
try:
    response =exa.search(
        query ,                                              # the query to search for
        num_results = 10,                                    # the number of results to return
        type = "keyword",                                    # the type of search to perform
        include_domains=['tiktok.com','google.com'],         # the domains to include in the search results
        use_autoprompt=True,                                 # whether to use the autoprompt feature
    ) 

    #  a for loop to print the results of the search
    for result in response.results:
        print(f'Title: {result.title}') # print the title of the result
        print(f'URL: {result.url}')     # print the url of the result
  
#  if an error occurs during the execution of the code, we will catch the error and print it

except Exception as e:
    print("Error occurred:", e)