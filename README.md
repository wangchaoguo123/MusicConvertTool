# 音乐格式转换器

一个基于 Python 和 tkinter 的音乐格式转换程序，支持批量音频文件格式转换。

## 功能特性

- **多格式支持**：支持 MP3、WAV、FLAC、M4A 格式相互转换
- **批量转换**：支持同时选择和转换多个音频文件
- **参数配置**：可自定义目标格式、比特率、采样率、声道数
- **实时进度**：显示文件级和批量级转换进度
- **错误处理**：友好的 GUI 错误提示和日志记录
- **依赖检测**：自动检测 pydub 和 ffmpeg 依赖
- **安全验证**：文件路径验证和输出目录权限检查

## 项目架构

```
MusicConvertTool/
├── src/                          # 源代码目录
│   ├── main.py                   # 应用程序入口
│   ├── controllers/              # 控制器层
│   │   ├── main_controller.py    # 主控制器
│   │   ├── file_controller.py    # 文件控制器
│   │   ├── conversion_controller.py  # 转换控制器
│   │   └── error_controller.py   # 错误控制器
│   ├── models/                   # 数据模型层
│   │   ├── audio_file.py         # 音频文件模型
│   │   ├── conversion_params.py  # 转换参数模型
│   │   ├── conversion_result.py  # 转换结果模型
│   │   └── conversion_task.py    # 转换任务模型
│   ├── views/                    # 视图层
│   │   ├── main_view.py          # 主视图
│   │   ├── file_list_view.py     # 文件列表视图
│   │   ├── parameter_view.py     # 参数设置视图
│   │   └── progress_view.py      # 进度显示视图
│   └── utils/                    # 工具模块
│       ├── conversion_engine.py  # 转换引擎
│       ├── dependency_checker.py # 依赖检查器
│       └── progress_manager.py   # 进度管理器
├── tests/                        # 测试目录
├── requirements.txt              # 依赖清单
├── setup.py                      # 安装配置
└── README.md                     # 项目说明
```

## 安装

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 安装 ffmpeg

ffmpeg 是音频格式转换的核心依赖：

- **Windows**: 从 https://ffmpeg.org/download.html 下载并添加到 PATH
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

## 使用方法

### 启动应用程序

```bash
python src/main.py
```

### 使用步骤

1. 点击「选择音频文件」按钮选择要转换的音频文件
2. 在参数设置区域配置转换参数：
   - **目标格式**：mp3、wav、flac、m4a
   - **比特率**：128k、192k、256k、320k
   - **采样率**：22050、44100、48000
   - **声道数**：1（单声道）、2（立体声）
3. 点击「转换」按钮开始转换
4. 等待转换完成，查看结果提示

## 开发

### 安装开发依赖

```bash
pip install -e .
```

### 运行测试

```bash
# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_models.py

# 运行测试并显示详细输出
pytest tests/ -v
```

### 测试覆盖

- `test_controllers.py`：控制器层单元测试
- `test_models.py`：数据模型层单元测试
- `test_conversion_engine.py`：转换单元测试
- `test_integration.py`：集成测试
- `test_utils.py`：工具模块测试
- `test_views.py`：视图层测试

## 技术栈

- **Python 3.10+**
- **tkinter**：GUI 框架
- **pydub**：音频处理库
- **ffmpeg**：音频格式转换后端
- **dataclasses**：数据模型
- **pathlib**：文件路径处理
- **logging**：日志记录

## 许可证

MIT License