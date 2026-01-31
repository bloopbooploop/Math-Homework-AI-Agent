# Math Homework AI Agent using OpenAI API
Done by : Hui Qin

This project is an AI Math Homework Assistant built using LangChain and LangGraph. The agent is designed to understand natural language math questions and solve them using predefined arithmetic tools such as addition, subtraction, multiplication, and division. Instead of only relying on the language model to compute answers, the agent interprets the user’s intent, selects the appropriate tool, and executes the corresponding Python function. This project explores how AI agents can combine language understanding with structured logic to produce accurate and controlled results.

**Why use this AI agent when I can use Chatgpt?**<br>
This project is made to target primary school students, hence why I only have tolls to handle basic operations.
Compared to ChatGPT, which can answer a wide range of questions using its internal reasoning, this AI agent is intentionally constrained to handle only mathematical queries. While ChatGPT is more powerful and flexible, the agent’s limited scope reduces student distractions. 

## Installing uv
Instead of using the traditional tool 'pip', Im going to use 'uv'. I've heard it's faster for installations, handles virtual environments automatically, and has built-in dependency resolution. Definitely time to give it a try!

You may refer to this link to install uv:<br>
https://docs.astral.sh/uv/getting-started/installation/#standalone-installer 

## Project dependency set up
In the terminal,
1) Change directory <br>
    ``` cd aiagent ```
2) Initialise a new uv project inside the directory<br>
    ``` uv init .```
3) Downloading packages <br>
    ``` uv add langcahin langgraph python-dotenv langchain-openai```

## Getting OpenAI API key
1) Create .env file in the project's root directory.
2) Create OpenAI account and API key here:<br>https://platform.openai.com/settings/organization/api-keys
3) Paste the API key into .env file<br>
    ```OPENAI_API_KEY = # paste key here   ```

## Running the project
In the terminal, type:<br>
    ``` uv run main.py ```

The image below shows the sample result of this project. 

![If you can't see the image, you can open the .png file in my project directory](sample_result.png)



This project is inspired by Tech with Tim on Youtube:<br>
3 Python AI Projects for Beginners - Full Tutorial: https://youtu.be/XZdY15sHUa8?si=ki3hSHJE2s6qmibg (08:52)
