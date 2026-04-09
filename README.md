```
# Agent 智能体多工具封装项目
## 项目简介
本项目是**课堂Agent智能体作业**，基于LangChain框架实现了多工具封装与大模型自动调用，完全满足作业要求：
1.  ✅ 复现课堂案例3：**心知天气**工具
2.  ✅ 封装3个稳定免费的第三方API工具
3.  ✅ 大模型自动判断并调用工具，完成用户问答

## 项目结构
```

agent/

├── langchain_agent_pearapi.py  # 主程序代码

└── README.md                   # 项目说明文档

plaintext











```
## 工具说明
| 工具名 | 功能 | 接口来源 |
|--------|------|----------|
| `get_weather` | 查询指定城市的实时天气（复现案例3） | 心知天气 |
| `get_love_words` | 随机生成土味情话 | 免费公共API |
| `get_english_sentence` | 生成带翻译的每日英语句子 | 免费公共API |
| `get_moyu_content` | 生成随机趣味文案 | 免费公共API |

## 环境依赖
- Python 3.10+
- LangChain & LangChain-OpenAI
- Ollama（本地部署大模型，使用`qwen2.5-rag:latest`）
- requests

### 安装命令
```bash
pip install langchain langchain-openai requests
```

## 运行方式

### 1. 启动 Ollama 服务

确保本地 Ollama 已启动，且已拉取`qwen2.5-rag:latest`模型：

bash



运行









```
ollama pull qwen2.5-rag:latest
ollama serve
```

### 2. 运行主程序

bash



运行









```
python langchain_agent_pearapi.py
```

### 3. 示例提问

- `成都，当前天气`
- `给我说一句土味情话`
- `来一句每日英语`
- `给我一句摸鱼文案`

## 项目亮点

1. **完全符合课堂要求**：1:1 复现案例 3 的天气工具，满足作业核心要求
2. **稳定可靠**：所有工具均使用免费、高可用的公共 API，避免接口失效
3. **容错完善**：添加了完整的异常处理与 JSON 解析容错，避免程序崩溃
4. **代码规范**：结构清晰、注释完整，符合课堂代码规范
5. **可扩展性强**：可轻松新增更多工具，只需添加对应函数并更新提示词