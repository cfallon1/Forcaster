"""
Unit tests for performance monitoring
"""
import pytest
import time
from src.monitoring.performance import PerformanceMonitor, monitor_performance


class TestPerformanceMonitor:
    """Test suite for PerformanceMonitor"""
    
    def test_initialization(self):
        """Test monitor initialization"""
        monitor = PerformanceMonitor()
        
        assert monitor.metrics['total_requests'] == 0
        assert monitor.metrics['successful_requests'] == 0
        assert monitor.metrics['failed_requests'] == 0
    
    def test_record_successful_request(self):
        """Test recording a successful request"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('test_endpoint', success=True, duration=0.5)
        
        assert monitor.metrics['total_requests'] == 1
        assert monitor.metrics['successful_requests'] == 1
        assert monitor.metrics['failed_requests'] == 0
        assert 'test_endpoint' in monitor.metrics['endpoint_metrics']
    
    def test_record_failed_request(self):
        """Test recording a failed request"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('test_endpoint', success=False, duration=0.3)
        
        assert monitor.metrics['total_requests'] == 1
        assert monitor.metrics['successful_requests'] == 0
        assert monitor.metrics['failed_requests'] == 1
    
    def test_multiple_requests(self):
        """Test recording multiple requests"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('endpoint1', success=True, duration=0.1)
        monitor.record_request('endpoint1', success=True, duration=0.2)
        monitor.record_request('endpoint2', success=True, duration=0.3)
        
        assert monitor.metrics['total_requests'] == 3
        assert monitor.metrics['successful_requests'] == 3
        assert len(monitor.metrics['endpoint_metrics']) == 2
    
    def test_get_metrics(self):
        """Test getting metrics"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('test', success=True, duration=0.5)
        monitor.record_request('test', success=True, duration=1.5)
        
        metrics = monitor.get_metrics()
        
        assert metrics['total_requests'] == 2
        assert 'avg_prediction_time' in metrics
        assert metrics['avg_prediction_time'] == 1.0
    
    def test_endpoint_metrics(self):
        """Test endpoint-specific metrics"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('endpoint1', success=True, duration=0.2)
        monitor.record_request('endpoint1', success=False, duration=0.3)
        monitor.record_request('endpoint1', success=True, duration=0.4)
        
        metrics = monitor.get_metrics()
        endpoint_data = metrics['endpoint_metrics']['endpoint1']
        
        assert endpoint_data['count'] == 3
        assert endpoint_data['successes'] == 2
        assert endpoint_data['failures'] == 1
        assert endpoint_data['success_rate'] == 2/3
    
    def test_reset_metrics(self):
        """Test resetting metrics"""
        monitor = PerformanceMonitor()
        
        monitor.record_request('test', success=True, duration=0.5)
        monitor.reset_metrics()
        
        assert monitor.metrics['total_requests'] == 0
        assert monitor.metrics['successful_requests'] == 0
        assert len(monitor.metrics['endpoint_metrics']) == 0
    
    def test_monitor_performance_decorator(self):
        """Test performance monitoring decorator"""
        monitor = PerformanceMonitor()
        
        @monitor_performance('test_function')
        def test_function():
            time.sleep(0.01)
            return 'success'
        
        result = test_function()
        
        assert result == 'success'
    
    def test_monitor_performance_decorator_with_exception(self):
        """Test decorator with exception"""
        @monitor_performance('test_function')
        def test_function():
            raise ValueError('Test error')
        
        with pytest.raises(ValueError, match='Test error'):
            test_function()
