"""
Unit tests for logging configuration
"""
import pytest
import logging
import os
import tempfile
import json
from src.utils.logging_config import setup_logging, get_logger


class TestLogging:
    """Test suite for logging configuration"""
    
    def test_setup_logging(self, tmp_path):
        """Test logging setup"""
        log_file = tmp_path / "test.log"
        
        setup_logging(log_level='DEBUG', log_file=str(log_file))
        
        logger = logging.getLogger()
        assert logger.level == logging.DEBUG
        assert len(logger.handlers) >= 2  # Console + File
    
    def test_get_logger(self):
        """Test getting a logger"""
        logger = get_logger('test_module')
        
        assert isinstance(logger, logging.Logger)
        assert logger.name == 'test_module'
    
    def test_logging_to_file(self, tmp_path):
        """Test that logs are written to file"""
        log_file = tmp_path / "test.log"
        
        setup_logging(log_level='INFO', log_file=str(log_file))
        
        logger = get_logger('test')
        logger.info('Test message')
        
        # Force flush
        for handler in logging.getLogger().handlers:
            handler.flush()
        
        assert log_file.exists()
        
        # Read log file
        with open(log_file, 'r') as f:
            content = f.read()
            # The log should be in JSON format
            assert 'Test message' in content
    
    def test_logging_json_format(self, tmp_path):
        """Test that logs are in JSON format"""
        log_file = tmp_path / "test.log"
        
        setup_logging(log_level='INFO', log_file=str(log_file))
        
        logger = get_logger('test')
        logger.info('JSON test message')
        
        # Force flush
        for handler in logging.getLogger().handlers:
            handler.flush()
        
        # Read and parse log
        with open(log_file, 'r') as f:
            lines = f.readlines()
            if lines:
                # Should be valid JSON
                log_entry = json.loads(lines[-1])
                assert 'message' in log_entry
                assert 'levelname' in log_entry
    
    def test_different_log_levels(self, tmp_path):
        """Test different log levels"""
        log_file = tmp_path / "test.log"
        
        setup_logging(log_level='WARNING', log_file=str(log_file))
        
        logger = get_logger('test')
        logger.debug('Debug message')  # Should not appear
        logger.info('Info message')    # Should not appear
        logger.warning('Warning message')  # Should appear
        logger.error('Error message')      # Should appear
        
        # Force flush
        for handler in logging.getLogger().handlers:
            handler.flush()
        
        with open(log_file, 'r') as f:
            content = f.read()
            assert 'Debug message' not in content
            assert 'Info message' not in content
            assert 'Warning message' in content
            assert 'Error message' in content
    
    def test_multiple_loggers(self):
        """Test multiple loggers"""
        logger1 = get_logger('module1')
        logger2 = get_logger('module2')
        
        assert logger1.name == 'module1'
        assert logger2.name == 'module2'
        assert logger1 is not logger2
