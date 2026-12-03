from dotenv import load_dotenv
load_dotenv()  # 从.env文件加载环境变量，例如API_KEY和base_url
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage
from langchain_deepseek import ChatDeepSeek
@tool
def weather_tool(city: str) -> str:
    """
    获取指定查询城市的天气情况。
    args：
        city: 城市名称，如杭州、北京、上海等。
    未收录的城市回答不知道
    """
    weather_data = {
        "杭州": "杭州的天气是晴天，气温25摄氏度。",
        "北京": "北京的天气是多云，气温20摄氏度。",
        "上海": "上海的天气是小雨，气温22摄氏度。"
    }
    return weather_data.get(city, "抱歉，我不知道该城市的天气情况。")
@tool
def get_result(expression:str)->int:
    """执行简单的数学运算，得出计算结果"""
    try:
        result = eval(expression,{"__builtins__": {}}, {})
        return result
    except Exception as e:
        return f"计算错误: {str(e)}"
model = ChatDeepSeek(
    model="deepseek-flash",
    temperature=0.2
)
agent = create_agent(
    model=model,
    tools=[weather_tool, get_result],
    system_prompt="你是一个有帮助的AI助手，请礼貌、准确的回答用户的问题。"
)
def ask_agent(question: str) -> str:
    """
    向Agent提问并获取回答。
    """
    """inputs={"messages": [HumanMessage(content=question)]}
    response = agent.stream(inputs)
    print(f"问题: {question}")
    for chunk,metadata in agent.stream({"messages":[HumanMessage(content=question)]},stream_mode="messages",):
        final_state = chunk
        print(final_state.content,end="",flush=True)
        """
    for chunk in agent.stream({"messages":[HumanMessage(content=question)]},stream_mode="updates"):
        for node_name , updata in chunk.items():
            print(f'[{node_name}]',end="")
            

ask_agent("请问杭州的天气怎么样？")
ask_agent("请问北京的天气怎么样？")
ask_agent("请问上海的天气怎么样？")
ask_agent("请问广州的天气怎么样？")
ask_agent("请问杭州和北京的温差是多少？")
