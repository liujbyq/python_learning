from dotenv import load_dotenv
load_dotenv()  # 从.env文件加载环境变量，例如API_KEY和base_url
from langchain.chat_models import init_chat_model
from langchain_deepseek import ChatDeepSeek
from pydantic import BaseModel,Field
model = ChatDeepSeek(
    model="deepseek-flash",
    temperature=0.2
)
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description":"查询指定城市的天气",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"the name of city,like hangzhou,Beijing"
                    }
                },
                "required":["city"]
            }
        }
    }
]
model_with_tools=model.bind_tools(tools)
response=model_with_tools.invoke("杭州天气怎么样")
if response.tool_calls:
    print("the model want to use the following tools")
    for tl in response.tool_calls:
        print(f"the name of tool :{tl['name']}")
        print(f"the peremeters:{tl['args']}")
        print(f"ID:{tl['id']}")
else:
    print(f"模型回复:{response.content}")