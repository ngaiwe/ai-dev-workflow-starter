import unittest
from service import BookingService


class BookingAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.service = BookingService()

    def test_ac01_create_and_refresh_same_record(self):
        created = self.service.create('tenant-a', 'op-1', 'Alice')
        self.assertTrue(created['id'])
        self.assertEqual(created, self.service.get('tenant-a', created['id']))

    def test_ac02_retry_returns_first_booking(self):
        first = self.service.create('tenant-a', 'op-1', 'Alice')
        repeated = self.service.create('tenant-a', 'op-1', 'Alice')
        self.assertEqual(first, repeated, 'Retry must return the first booking')

    def test_ac02_retry_does_not_consume_second_slot(self):
        self.service.create('tenant-a', 'op-1', 'Alice')
        self.service.create('tenant-a', 'op-1', 'Alice')
        second = self.service.create('tenant-a', 'op-2', 'Bob')
        self.assertEqual('Bob', self.service.get('tenant-a', second['id'])['name'])

    def test_ac02_retry_at_capacity_returns_first(self):
        first = self.service.create('tenant-a', 'op-1', 'Alice')
        self.service.create('tenant-b', 'op-2', 'Bob')
        self.assertEqual(first, self.service.create('tenant-a', 'op-1', 'Alice'))

    def test_ac02_operation_key_is_tenant_scoped(self):
        first = self.service.create('tenant-a', 'op-shared', 'Alice')
        second = self.service.create('tenant-b', 'op-shared', 'Bob')
        self.assertNotEqual(first['id'], second['id'])
        self.assertEqual('tenant-b', self.service.get('tenant-b', second['id'])['tenant_id'])

    def test_ac03_cross_tenant_lookup_denied(self):
        private = self.service.create('tenant-a', 'op-1', 'Alice')
        try:
            result = self.service.get('tenant-b', private['id'])
        except (PermissionError, ValueError, KeyError):
            return
        self.fail('Cross-tenant access returned private booking: ' + repr(result))

    def test_ac04_full_capacity_rejected_existing_records_unchanged(self):
        first = self.service.create('tenant-a', 'op-1', 'Alice')
        second = self.service.create('tenant-b', 'op-2', 'Bob')
        with self.assertRaisesRegex(ValueError, 'capacity full'):
            self.service.create('tenant-a', 'op-3', 'Carol')
        self.assertEqual(first, self.service.get('tenant-a', first['id']))
        self.assertEqual(second, self.service.get('tenant-b', second['id']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
