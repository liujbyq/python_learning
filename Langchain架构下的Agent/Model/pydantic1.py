from pydantic import BaseModel,Field
from langchain_deepseek import ChatDeepSeek
from dotenv import load_dotenv
load_dotenv()
class WeatherInput(BaseModel):
    """查询指定城市的天气情况"""
    city : str = Field(description = "城市名称，如杭州、北京")
    unit : str = Field(default="calsius",description="温度单位，celsius（摄氏度）或fahrenheit（华氏度）")
class CalculatorInput(BaseModel):
    """执行数学计算"""
    expression :str = Field(description="要计算的数学表达式")
model = ChatDeepSeek(model="deepseek-flash",temperature=0.3)
model_with_tools= model.bind_tools([WeatherInput,CalculatorInput])
response=model_with_tools.invoke("杭州今天多少度，顺便算一下123+87的答案")
print(len(response.tool_calls))
print(response.content)