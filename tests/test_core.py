import unittest
from core.engine import disaster_monitoring, resource_allocation, communication_networks

class TestCoreEngine(unittest.TestCase):
    def test_disaster_monitoring(self):
        # Mock data for testing
        alerts = []
        
        with unittest.mock.patch('core.services.fetch_data', return_value=alerts):
            result = disaster_monitoring()
            self.assertEqual(result, None)

    def test_resource_allocation(self):
        # Mock data for testing
        resources_needed = {'water': 100, 'food': 50}
        available_resources = {'water': 200, 'food': 30}
        
        with unittest.mock.patch('core.services.get_available_resources', return_value=available_resources):
            result = resource_allocation(resources_needed)
            expected_result = {
                'allocated_resources': resources_needed,
                'remaining_resources': {
                    'water': available_resources['water'] - resources_needed['water'],
                    'food': available_resources['food'] - resources_needed['food']
                }
            }
            self.assertEqual(result, expected_result)

    def test_communication_networks(self):
        # Mock data for testing
        messages = []
        
        with unittest.mock.patch('core.services.send_message', return_value=True):
            result = communication_networks(messages)
            self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()