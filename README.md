# 音乐格式转换器

一个基于Python和tkinter的音乐格式转换程序，支持批量音频文件格式转换。

## 功能特性

- 支持MP3、WAV、FLAC、M4A格式转换
- 批量文件选择和转换
- 实时转换进度显示
- 友好的GUI界面
- 自动检测依赖

## 安装

1. 安装Python依赖：
```bash
pip install -r requirements.txt
```

2. 安装ffmpeg：
   - Windows: 从 https://ffmpeg.org/download.html 下载并添加到PATH
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`

## 使用方法

```bash
python src/main.py
```

## 开发

```bash
# 安装开发依赖
pip install -e .

# 运行测试
pytest tests/
```
