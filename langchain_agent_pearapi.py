# ==============================================
# 课堂任务：Agent 智能体 + 多工具封装
# 项目仓库：https://github.com/cbby123/agent
# ==============================================
import requests
import re
from langchain_openai import ChatOpenAI
import json

# ----------------------
# 1. 大模型配置（Ollama本地部署）
# ----------------------
llm = ChatOpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
    model="qwen2.5-rag:latest",
    temperature=0.1
)

# =============================================================================
# 工具1：心知天气（复现课堂案例3，原版可用）
# 功能：查询指定城市的实时天气
# =============================================================================
def get_weather(city: str) -> str:
    """查询城市当前天气，输入格式：城市名（如：成都、北京）"""
    api_key = "SBJVysU9a4KvOtgHs"
    url = f"https://api.seniverse.com/v3/weather/now.json?key={api_key}&location={city}&language=zh-Hans&unit=c"
    try:
        res = requests.get(url, timeout=10)
        data = res.json()
        weather = data["results"][0]["now"]["text"]
        temp = data["results"][0]["now"]["temperature"]
        return f"✅ {city} 当前天气：{weather}，温度：{temp}℃"
    except Exception as e:
        return f"❌ 无法获取天气：{str(e)}"

# =============================================================================
# 工具2：土味情话生成（稳定免费API）
# 功能：随机返回一句土味情话
# =============================================================================
def get_love_words() -> str:
    """随机获取一句土味情话，无需参数"""
    try:
        url = "https://api.vvhan.com/api/love"
        res = requests.get(url, timeout=8)
        return f"💘 土味情话：{res.text.strip()}"
    except Exception as e:
        return f"❌ 获取失败：{str(e)}"

# =============================================================================
# 工具3：每日英语句子（稳定免费API）
# 功能：返回一句带中文翻译的每日英语
# =============================================================================
def get_english_sentence() -> str:
    """获取一句每日英语（含翻译），无需参数"""
    try:
        url = "https://api.vvhan.com/api/dailyEnglish"
        res = requests.get(url, timeout=8)
        data = res.json()
        en = data["data"]["en"]
        zh = data["data"]["zh"]
        return f"📖 每日一句：\n{en}\n{zh}"
    except Exception as e:
        return f"❌ 获取失败：{str(e)}"

# =============================================================================
# 工具4：摸鱼文案生成（稳定免费API）
# 功能：随机返回一句趣味文案
# =============================================================================
def get_moyu_content() -> str:
    """获取随机趣味文案，无需参数"""
    try:
        url = "https://api.vvhan.com/api/moyu?type=json"
        res = requests.get(url, timeout=8)
        data = res.json()
        return f"🌷 随机文案：{data['content']}"
    except Exception as e:
        return f"❌ 获取失败：{str(e)}"

# ----------------------
# 核心Agent逻辑（课堂标准实现，无强制规则）
# ----------------------
def run_agent(user_query: str) -> str:
    """
    Agent核心调度函数：
    1. 接收用户问题
    2. 调用大模型选择对应工具
    3. 执行工具并返回结果
    """
    try:
        # 工具选择提示词（严格JSON格式要求）
        prompt = f"""
你是专业的AI助手，必须根据用户问题选择对应的工具。
可用工具列表：
1. get_weather: 查询城市天气，参数为城市名
2. get_love_words: 获取土味情话，无参数
3. get_english_sentence: 获取每日英语句子，无参数
4. get_moyu_content: 获取随机趣味文案，无参数

用户问题：{user_query}

请严格只输出一个JSON，不要任何其他内容，格式如下：
{{
    "tool_name": "工具名",
    "tool_input": "参数（无参数则为空字符串）"
}}
"""
        # 调用大模型
        response = llm.invoke(prompt)
        content = response.content.strip()

        # 安全提取JSON（处理模型多余输出）
        if "{" in content and "}" in content:
            start = content.find("{")
            end = content.rfind("}") + 1
            json_str = content[start:end]
            tool_info = json.loads(json_str)
            tool_name = tool_info.get("tool_name", "")
            tool_input = tool_info.get("tool_input", "")

            # 执行对应工具
            if tool_name == "get_weather":
                return get_weather(tool_input or "北京")
            elif tool_name == "get_love_words":
                return get_love_words()
            elif tool_name == "get_english_sentence":
                return get_english_sentence()
            elif tool_name == "get_moyu_content":
                return get_moyu_content()
            else:
                return f"❌ 错误：未知工具 {tool_name}"
        else:
            return f"❌ 错误：无法解析模型响应"
    except Exception as e:
        return f"❌ 处理失败：{str(e)}"

# ----------------------
# 主程序入口
# ----------------------
if __name__ == "__main__":
    print("🤖 Agent 智能体已启动")
    print("可用工具：天气查询、土味情话、每日英语、随机文案\n")
    print("示例提问：")
    print("1. 成都，当前天气")
    print("2. 给我说一句土味情话")
    print("3. 来一句每日英语")
    print("4. 给我一句摸鱼文案\n")
    while True:
        query = input("请输入问题（输入exit退出）：")
        if query.lower() == "exit":
            print("👋 退出成功")
            break
        result = run_agent(query)
        print(f"\n✅ 最终回答：\n{result}\n")