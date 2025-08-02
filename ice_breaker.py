from typing import Tuple

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from agents.linkedin_lookup_agent import lookup as linkedin_lookup
from output_parser import summary_parser, Summary
from third_parties.linkdein import scrape_linkedin_profile

def ice_break_with(name: str)-> Tuple[Summary,str]:
    linkedin_url = linkedin_lookup(name=name)
    linkedin_data = scrape_linkedin_profile(linkedin_profile_url=linkedin_url)
    summary_template = """ give the linkedin information {information} about a person from i want you to create 
        1. a shot summary 
        2. two interesting facts about them 
        \n{format_instructions}
        """
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template,
        partial_variables={"format_instructions":summary_parser.get_format_instructions()}
    )
    llm = ChatOpenAI(temperature=0, model_name="gpt-4o-mini")
    chain = summary_prompt_template | llm | summary_parser
    res:Summary = chain.invoke(input={"information": linkedin_data})
    return res,linkedin_data.get("photoUrl")

if __name__ == "__main__":

    load_dotenv()
    print("Ice breaker Enter")
    ice_break_with("Satyam Sidana ShadowFax")
