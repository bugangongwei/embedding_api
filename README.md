# embedding_api
用FastAPI暴露HTTP接口的一个用来做embedding的微服务

## 功能
- 使用BGE-small-zh模型计算文本嵌入向量
- 输入：文本列表
- 输出：对应的向量列表

## 本地运行
1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 运行服务：
   ```bash
   python main.py
   ```

服务将在 http://localhost:8000 启动。

## Docker部署
1. 构建镜像：
   ```bash
   docker build -t embedding-api .
   ```

2. 运行容器：
   ```bash
   docker run -p 8000:8000 embedding-api
   ```

## API使用
### POST /embed
计算文本列表的嵌入向量。

**请求体：**
```json
{
  "texts": ["文本1", "文本2"]
}
```

**响应：**
```json
[
  [0.1, 0.2, ...],
  [0.3, 0.4, ...]
]
```

使用curl示例：
```bash
curl -X POST "http://localhost:8000/embed" \
     -H "Content-Type: application/json" \
     -d '{"texts": ["Hello world", "你好世界"]}'
```
