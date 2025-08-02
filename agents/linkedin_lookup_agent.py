import os
from dotenv import load_dotenv
from tools.tools import get_profile_url_tavily

"""
hub --> is for us to use pre-made prompts 
AgentExecutor -> to check the runtime?
create_react_Agent -> this is a like an algorithm to integrate tools?
Tool -> this allows llm to interact with other api to receive data from outside the world of llm 
"""
load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub


def lookup(name: str) -> str:
    llm = ChatOpenAI(
        temperature=0,
        model_name="gpt-4o-mini",
    )
    template = """given the full name {name_of_person} i want you to get me a link to their linkedin profile page. Your answer should contain only a URL as a single string"""
    prompt_template = PromptTemplate(
        template=template, input_variables=["name_of_person"]
    )
    tools_for_agent = [
        Tool(
            name="Crawl Google 4 linkedin profile page",
            func=get_profile_url_tavily,
            description="useful for when you need to get the linkedin Page URL as a single string ",
        )
    ]
    # this is a prompt created by the founder of langchain
    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools_for_agent, verbose=True)
    result = agent_executor.invoke(
        input={"input": prompt_template.format_prompt(name_of_person=name)}
    )
    linkedin_profile_url = result["output"]
    return linkedin_profile_url


if __name__ == "__main__":
    load_dotenv()
    linkedin_url = lookup(name=" Presidency University")
