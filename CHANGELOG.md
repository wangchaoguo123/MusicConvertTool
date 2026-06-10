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

### 修复
- 修复文件路径验证缺失问题（audio_file.py）
- 修复输出路径写入权限检查（conversion_engine.py）
- 统一错误信息为中文
- 优化分块处理参数重复应用
- 修复进度回调接口不一致
- 优化变量命名和日志路径配置
- 修复 progress_manager.py 中变量未定义问题
- 优化文件扩展名提取方式
- 错误信息改为 GUI 显示
- 优化日志配置避免重复
- 清理未使用的变量
- 补充类型提示

### 依赖
- pydub>=0.25.1
- ffmpeg（系统依赖）
