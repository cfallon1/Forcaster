"""
Performance monitoring utilities
"""
import logging
import time
from functools import wraps
from typing import Dict, Any, Callable
import json

logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """Monitor API and model performance"""
    
    def __init__(self):
        self.metrics = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_prediction_time': 0,
            'endpoint_metrics': {}
        }
        logger.info("Performance monitor initialized")
    
    def record_request(self, endpoint: str, success: bool, duration: float) -> None:
        """Record a request metric"""
        self.metrics['total_requests'] += 1
        
        if success:
            self.metrics['successful_requests'] += 1
        else:
            self.metrics['failed_requests'] += 1
        
        self.metrics['total_prediction_time'] += duration
        
        if endpoint not in self.metrics['endpoint_metrics']:
            self.metrics['endpoint_metrics'][endpoint] = {
                'count': 0,
                'total_time': 0,
                'successes': 0,
                'failures': 0
            }
        
        endpoint_data = self.metrics['endpoint_metrics'][endpoint]
        endpoint_data['count'] += 1
        endpoint_data['total_time'] += duration
        
        if success:
            endpoint_data['successes'] += 1
        else:
            endpoint_data['failures'] += 1
        
        logger.debug(f"Recorded request to {endpoint}: success={success}, duration={duration:.4f}s")
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get all metrics"""
        metrics_copy = self.metrics.copy()
        
        # Calculate average times
        if metrics_copy['total_requests'] > 0:
            metrics_copy['avg_prediction_time'] = (
                metrics_copy['total_prediction_time'] / metrics_copy['total_requests']
            )
        else:
            metrics_copy['avg_prediction_time'] = 0
        
        # Calculate endpoint averages
        for endpoint, data in metrics_copy['endpoint_metrics'].items():
            if data['count'] > 0:
                data['avg_time'] = data['total_time'] / data['count']
                data['success_rate'] = data['successes'] / data['count']
            else:
                data['avg_time'] = 0
                data['success_rate'] = 0
        
        return metrics_copy
    
    def reset_metrics(self) -> None:
        """Reset all metrics"""
        self.metrics = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_prediction_time': 0,
            'endpoint_metrics': {}
        }
        logger.info("Performance metrics reset")


# Global monitor instance
performance_monitor = PerformanceMonitor()


def monitor_performance(endpoint_name: str) -> Callable:
    """Decorator to monitor endpoint performance"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            success = False
            
            try:
                result = func(*args, **kwargs)
                success = True
                return result
            except Exception as e:
                logger.error(f"Error in {endpoint_name}: {str(e)}")
                raise
            finally:
                duration = time.time() - start_time
                performance_monitor.record_request(endpoint_name, success, duration)
        
        return wrapper
    return decorator
