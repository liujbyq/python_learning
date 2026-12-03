from src.simple_agent import simpleQAAgent
def test_simple_agent():
    print("===测试基础问答Agent===")
    agent = simpleQAAgent()

    questions=[
        "你好，请介绍一下你自己",
        "Python中的装饰器该怎么理解",
        "机器学习和人工智能有什么区别"
    ]
    for question in questions:
        answer = agent.ask(question)
        print(f"Q: {question}\nA: {answer}\n")
    print("===测试连续问答===")
    agent.clean_conversation_history()
    #第一轮
    q1="I like blue"
    a1=agent.ask(q1)
    print(f"Q: {q1}\nA: {a1}\n")
    #第二轮
    q2="What color do I like?"
    a2=agent.ask(q2)
    print(f"Q: {q2}\nA: {a2}\n")
if __name__ == "__main__":
    test_simple_agent()