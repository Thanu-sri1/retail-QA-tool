from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.utilities import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma 
from langchain.prompts import SemanticSimilarityExampleSelector
from langchain.chains.sql_database.prompt import PROMPT_SUFFIX, _mysql_prompt
from langchain.prompts.prompt import PromptTemplate
from langchain.prompts import FewShotPromptTemplate
import os
from few_shots import few_shots
from dotenv import load_dotenv
load_dotenv()

def get_fewshot_db_chain():
    llm=ChatGoogleGenerativeAI(google_api_key=os.environ['GOOGLE_API_KEY'],model='gemini-1.5-flash')
    db_user='root'
    db_host='localhost'
    db_password=os.environ['DB_PASSWORD']
    db_name='tshirts_company'

    db=SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}",sample_rows_in_table_info=3)
    embeddings=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    to_vectorise =[" ".join(example.values()) for example  in few_shots]
    vectorstores=Chroma.from_texts(to_vectorise,embedding=embeddings,metadatas=few_shots)
    example_selector = SemanticSimilarityExampleSelector(
            vectorstore=vectorstores,
            k=2,)
    example_prompt = PromptTemplate(
                input_variables=["Question", "SQLQuery", "SQLResult", "Answer" ],
                template="\nQuestion: {Question}\nSQLQuery: {SQLQuery}\nSQLResult: {SQLResult}\nAnswer:{Answer}",
                )
    few_short_prompt=FewShotPromptTemplate(
        example_prompt=example_prompt,
        example_selector=example_selector,
        prefix=_mysql_prompt,
        suffix=PROMPT_SUFFIX,
        input_variables=["input",'table_info',"top_k"],
        )
    chain=SQLDatabaseChain.from_llm(llm,db,verbose=True,prompt=few_short_prompt)
    return chain


    
