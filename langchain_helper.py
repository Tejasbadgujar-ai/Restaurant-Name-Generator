import os
from secret_key import google_api_key
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from operator import itemgetter

os.environ["GOOGLE_API_KEY"] = google_api_key

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.6)

# Chain 1 : Retaurant Name
prompt_template_name = PromptTemplate(
    input_variables=["cuisine"],
    template="I want to open a restaurant for {cuisine} food. Suggest one fancy name for this. Only give the name, nothing else."
)
name_chain = prompt_template_name | llm

# chain 2 : Menu Items
prompt_template_items = PromptTemplate(
    input_variables=["restaurant_name"],
    template="Suggest some menu items for {restaurant_name}. Return it as a comma separated list."
)
food_items_chain = prompt_template_items | llm

chain = (
    RunnablePassthrough.assign(restaurant_name=name_chain | StrOutputParser())
    | RunnablePassthrough.assign(menu_items={"restaurant_name": itemgetter("restaurant_name")} | food_items_chain | StrOutputParser())
)

def generate_restaurant_name_and_items(cuisine):
    return chain.invoke({"cuisine": cuisine})

if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Indian"))