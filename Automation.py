import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from AppOpener import close, open as appopen  # import the function which help to open app or close app 
from webbrowser import open as webopen  # import the web browser which help to browse the internet
from pywhatkit import search, playonyt  # import the function which help google play and youtube playback
from dotenv import dotenv_values 
from bs4 import BeautifulSoup  # for parsing HTML content in code 
from rich import print  # styled console output 
from groq import Groq  # AI chat function
import webbrowser  # for opening url
import subprocess  # interacting with the system 
import requests  # for http making request 
import keyboard  # keyboard related action 
import asyncio  # it help to making our ai fast and asynchronous programming 
import psutil
from Backend.TextToSpeech import TextToSpeech



# load the variableenvironmewnt by .env file 
env_vars = dotenv_values(".env")
GroqAPIKey = env_vars.get("GroqAPIKey") # retrive the API key 


# define the classes for parsing  specific HTML content 
classes =["zCubwf","hgKElc", "LTKOO sY7ric", "Z0LcW", "gsrt vk_bk  FzvWSb YwPhnf", "pclqee", "tw-Data-text tw-text-small tw-ta",
          "IZ6rdc", "05uR6d LTKOO","vlzY6d", "webanswers-webanswers_table__webanswers-table", "dDoNo ikb4Bb gsrt","sXLaOe",
          "LWkfke", "VQF4g","qv3Wpe","kno-rdesc","SPZz6b"]
#define a user-agent for making web request
useragent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebkit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.75 Safari/537.36'


#Initialize the groq client with the API key.
client = Groq(api_key=GroqAPIKey)

# SOME PREDEFINED USER INTERACTION RESPONSES 

professional_responses = [
    "Your happiness is what matters most to me! Let me know how I can help you.",
    "I'm always here for you, day or night. Just reach out whenever you need me!",
    "You're never alone—I'm right here to make things easier for you.",
    "Need a hand? Just ask! I'm always happy to help in any way I can.",
    "Your comfort and ease are my priority. Let me know how I can support you!",
    "I'm just a message away, ready to help with whatever you need!",
    "Whenever you need me, I'll be here, ready to assist with a smile!"
]




# list  to store chatbot messages.
messages = []

# system message to provide content to the chatbot.
SystemChatBot = [{"role": "system", "content": f"Hello, I am {env_vars.get('Username', 'User')}, You're a content writer, You have to write content like letters, codes, applications, essays, notes, songs, poems, storytelling etc."}]


# function to perform google task 
def GoogleSearch(Topic): 
    search(Topic)  # use pywhatkit's search function to perform google search.
    return True  # indicate the success


  
# functions to generate content using AI and save it top files.

def Content(Topic):


    # nested def function to open a file in Notepad.
    def OpenNotepad(File):
        default_text_editor = 'notepad.exe' # default text editor.
        subprocess.Popen([default_text_editor, File ]) # open the file in NotePad.

    # nested def function to generate content using AI using cahtbot.
    def ContentWriterAI(prompt):
        messages.append({"role": "user", "content": f"{prompt}"}) # add the user's prompt to messages.
        
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant", # specify the AI model.
            messages=SystemChatBot + messages, # Include system instructions and chat history.
            max_tokens=2048, # LIMIT THE MAXIMUM TOKENS IN THE RESPONSE.
            temperature=0.7, # Adjust responses randomness.
            top_p=1, # use nucleus smapling for  response diversity.
            stream=True, # enable streaming response.
            stop=None  # alllow  the model to  determine stopping conditons.
        )
        
        Answer = "" # Initialize an empty string for the response.

        # process streamed  response chunk.

        for chunk in completion:
            if chunk.choices[0].delta.content: # check  for content in the current chunk.
                Answer += chunk.choices[0].delta.content  #Append the content to the answer.

        Answer = Answer.replace("</s>", "")  # remove the unwanted tokens.
        messages.append({"role": "assistant", "content": Answer}) # add the AI response.
        return Answer
   
    Topic: str = Topic.replace ("Content ","") # remove "content" from the topic.
    ContentByAI = ContentWriterAI(Topic) # generate the content using AI.



    # save the generated content in the txt file.
    filename = f"Data/{Topic.lower().replace(' ','')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(ContentByAI)  # write the generated content by AI in the file.

    OpenNotepad(filename)  # open the file in NotePad.
    TextToSpeech("Sir, Meine Aapka kaam kar diya hai.")
    return True # indicate success.




# function to search for topic on YT.
def YouTubeSearch(Topic):
    Url4Search = f"https://www.youtube.com/results?search_query={Topic}"  # Construction of YT URL.
    webbrowser.open(Url4Search)  # open the search url in web browser.
    return True  # indicate success.

# function to play video on yt.
def PlayYoutube(query):
    playonyt(query)  # use pywhatkit's playonyt to play the video on yt.
    return True  # indicate success.


# function to open an application or a relevant webpage.
def OpenApp(app, sess=requests.session()):
    try:
        appopen(app, match_closest=True, output=True, throw_error=True)
        return True
    except:
        def extract_links(html):
            if html is None:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            links = soup.find_all('a', {'jsname': 'UWckNb'})
            return [link.get('href') for link in links if link.get('href')]

        def search_google(query):
            url = f"https://www.google.com/search?q={query}"
            headers = {"User-Agent": useragent}
            response = sess.get(url, headers=headers)
            if response.status_code == 200:
                return response.text
            else:
                print("[red]Failed to retrieve search results.[/red]")
                return None

        html = search_google(app)

        if html:
            links = extract_links(html)
            if links:
                link = links[0]
                if not link.startswith("http"):
                    link = "https://www.google.com" + link
                webopen(link)
            else:
                print("[yellow]Koi valid link nahi mila Google se.[/yellow]")
        else:
            print("[red]Google search se HTML load nahi hua.[/red]")

        return True


# function to close an application.

def CloseApp(app):

    if "chrome" in app:
        pass # skipping the app is chrome,becoz in speech to text function we have use selenium module.
    else:
        try:
            close(app, match_closest=True, output=True, throw_error=True) # attempt to close the app.
            return True
        except:
            return False # indicate failure.
        
# function to excute system-level commands.
def System(command):

    # nested def to operate the system volume.
    
    def mute():
        keyboard.press_and_release("volume mute") # mute key press.

    def unmute():
        keyboard.press_and_release("volume unmute") # unmute key press.
        
    def volume_up():
        keyboard.press_and_release("volume up") # volume up key press.
                
    def volume_down():
        keyboard.press_and_release("volume down") # volume up key press.
 

    # excute tyhe appropriate command.
    if command == "mute":
        mute()
    elif command == "unmute":
        unmute()
    elif command == "volume up":
        volume_up()
    elif command == "volume down":
        volume_down()

    elif command == "battery":
        battery = psutil.sensors_battery()
        percent = battery.percent
        charging = battery.power_plugged

        status = f"Sir, Battery is at {percent}% and {'charging' if charging else 'not charging'}."
        TextToSpeech(status)
        return status
    
    return True # indicate the success.



# Asynchronous function to translate and execute user commands.
async def TranslateAndExecute(commands: list[str]):

    funcs = [] # list to store asynchronous tasks.

    for command in commands:

        if command.startswith("open "):  # handle "open" commands.

            if "open it" in command:  # ignore "open it" commands.
                pass
            elif "open file" == command:  # ignore "open file" commands.
                pass
            else:
                fun = asyncio.to_thread(OpenApp, command.removeprefix("open "))  # app opening schedule.
                funcs.append(fun)
        elif command.startswith("general "):# placeholder for general commands.
            pass
        elif command.startswith("realtime "): #placeholder for realtime commands.
            pass

        elif command.startswith("close "): # handle "close" commands.
            fun = asyncio.to_thread(CloseApp, command.removeprefix("close ")) # schedule app closing.
            funcs.append(fun)

        elif command.startswith("play "): # handle "play" command.
            fun = asyncio.to_thread(PlayYoutube, command.removeprefix("play ")) # schedule Youtube playback.
            funcs.append(fun)
      
        elif command.startswith("content "): # handle "content" command.
            fun = asyncio.to_thread(Content, command.removeprefix("content ")) # schedule content creation.
            funcs.append(fun)
    
        elif command.startswith("google search "): # handle "google search" command.
            fun = asyncio.to_thread(GoogleSearch, command.removeprefix("google search ")) # schedule Google Search.
            funcs.append(fun)

        elif command.startswith("youtube search "): # handle "youtube search" command.
            fun = asyncio.to_thread(YouTubeSearch, command.removeprefix("youtube search ")) # schedule YouTube search.
            funcs.append(fun)
       
        elif command.startswith("system "): # handle "content" command.
            fun = asyncio.to_thread(System, command.removeprefix("system ")) # schedule system command.
            funcs.append(fun)

        else:
            print(f"No Function Found. For {command}")  # print an error for unrecognized commands.

    if funcs:  # only execute if there are functions to run
        results = await asyncio.gather(*funcs)  # execute the tasks concurrently, proper and fast.
    else:
        results = []

    for result in results: # process the the results.
        if isinstance(result, str):
            yield result
        else:
            yield result
# Asynchronous function to automate command exe.
async def Automation(commands: list[str]):
    
    async for result in TranslateAndExecute(commands): # translate and excute commands.
        pass

    return True # indicate success.
# if __name__ == "__main__":
#   asyncio.run(Automation(["open facebook", "open instagram", "close telegram", "close setting", "play chalo na nano se bandri "]))

#   asyncio.run(Automation(["system battery"]))
