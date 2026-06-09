import pytest
from src.utils.conversion_engine import ConversionEngine


def test_conversion_engine_creation():
    """
    测试ConversionEngine能否正常创建实例
    """
    engine = ConversionEngine()
    assert engine is not None