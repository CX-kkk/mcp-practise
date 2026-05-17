# MCP Practice Server

一个简单的 MCP（Model Context Protocol）服务器演示，集成了 Autodesk Maya。

## 功能

- `get_current_scene()` - 获取当前打开的 Maya 场景路径
- `list_references()` - 列出 Maya 场景中的所有引用文件

## 需求

- Python 3.8+
- Autodesk Maya
- FastMCP

## 安装

```bash
pip install mcp
```

## 使用

```bash
python server.py
```

## 许可证

MIT
