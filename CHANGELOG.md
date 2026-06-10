# 更新日志

本项目的所有重要更改都将记录在此文件。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
并且本项目遵循 [语义化版本控制](https://semver.org/lang/zh-CN/)。

## [未发布]

### 新增
- 初始化项目结构
- 实现数据模型（AudioFile, ConversionParams, ConversionTask, ConversionResult）
- 实现GUI视图（MainView, FileListView, ParameterView, ProgressView）
- 实现控制器（MainController, FileController, ConversionController, ErrorController）
- 实现工具类（ProgressManager, DependencyChecker）
- 实现音频转换引擎
- 添加单元测试和集成测试
- 添加README文档

### 依赖
- pydub>=0.25.1
- ffmpeg（系统依赖）
