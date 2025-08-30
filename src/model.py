import getpass
import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI

def get_model() -> AzureChatOpenAI:
    load_dotenv()
    
    if not os.environ.get("AZURE_OPENAI_API_KEY"):
        os.environ["AZURE_OPENAI_API_KEY"] = getpass.getpass("Enter API key for Azure: ")

    from langchain_openai import AzureChatOpenAI

    model = AzureChatOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_DEPLOYMENT_NAME"],
        azure_deployment=os.environ["AZURE_OPENAI_DEPLOYMENT_MODEL"],
        openai_api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    )

    return model
