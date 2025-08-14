import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import asyncio
from random import randint
from PIL import  Image
import requests
from dotenv import get_key
import os 
from time  import sleep 
from Backend.TextToSpeech import TextToSpeech


# functions to open and display image based on prompt. 
def open_images(prompt):
    folder_path = "Data"  # folder where image is stored.
    prompt = prompt.replace(" ", "_")  # replace the spaces in prompt with underscores.
 
    # generates the filenames for the images.
    Files = [f"{prompt}{i}.jpg" for i in range(1,5)]

    for jpg_file in Files:
        image_path = os.path.join(folder_path, jpg_file)

        try:
            # try to open and display the image.
            img = Image.open(image_path)
            print(f"Opening image: {image_path}")
            img.show()
            sleep(1) # pause for 1 second before showing the next image.

        except IOError:
            print(f"Unable to  open {image_path}")

        
# API  details for the hugging face styable diffusion model.
API_URL =  "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
headers = {"Authorization": f"Bearer {get_key('.env', 'HuggingFaceAPIKey')}"}

# Async function to send a qu8ery to the Hugging Face API.
async def query(payload):
    response = await asyncio.to_thread(requests.post, API_URL, headers = headers, json=payload)
    return response.content


# Async Function to generate image based on the given prompt
async def generate_images(prompt: str):
    tasks = []

    #create 4 image  generation tasks
    for _ in range(2):
        payload ={
            "inputs": f"{prompt}, quality=4K, sharpness=maximum, Ultra High details, high resolution, seed  = {randint(0,1000000)}",
        }
        task = asyncio.create_task(query(payload))
        tasks.append(task)

    # wait for all taks to complete
    image_bytes_list = await asyncio.gather(*tasks)

    # save the generated image to files.
    for i, image_bytes in enumerate(image_bytes_list):
        with open(f"Data/{prompt.replace(' ', '_')}{i + 1}.jpg", "wb") as f:
            f.write(image_bytes)

# wrapper function to  generate and open images
def GenerateImages(prompt: str):
    asyncio.run(generate_images(prompt)) # run the async  image generation.
    open_images(prompt) # open the genertaed image.

# Main loop to monitor for image generation requests.
while True:

    try:
        # read the status and prompt from the data file.
        with open("Frontend/Files/ImageGeneration.data", "r") as f:
            Data: str = f.read()

        Prompt , Status = Data.split(",")
        
        # if the status indicates anm image generation request.
        if Status == "True":
            print("Generating Iamge.....")
            ImageStatus = GenerateImages(prompt=Prompt)
            TextToSpeech("Sir, your image has been generated successfully. Please check the screen.")


            # Reset the status in the file after generating images.
            with open("Frontend/Files/ImageGeneration.data", "w") as f:
                f.write("False,False")
                break # exit the loop after processing the request.


        else:
            sleep(1) # WAIT for 1 second befor checking again.

    except:
        pass

