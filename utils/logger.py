'''
Author: jamefrank 13121950875@163.com
Date: 2025-09-18 17:59:53
LastEditors: jamefrank 13121950875@163.com
LastEditTime: 2025-09-18 17:59:59
FilePath: /calib_fcgf/utils/logger.py
Description: 

自定义日志记录工具:
1. 可以按照模块自动进行日志记录
2. 使用方式: logger = logging.getLogger(__name__)

Copyright (c) 2025 by Frank, All Rights Reserved. 
'''

import os
import logging
from utils import LOG_DIR
from logging.handlers import RotatingFileHandler

def setup_logger(name, level=logging.INFO, use_console=True):
    """创建并返回一个配置好的 logger 实例"""
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    log_file = os.path.join(LOG_DIR, f'{name}.log')

    logger = logging.getLogger()
    logger.setLevel(level)

    # 避免重复添加 handler
    if logger.hasHandlers():
        logger.handlers.clear()

    # 文件输出（支持轮转）
    file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=3)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # 控制台输出（可选）
    if use_console:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logging.getLogger(name)