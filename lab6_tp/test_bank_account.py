import unittest
from decimal import Decimal
from unittest.mock import Mock

from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):
    def test_create_account(self) -> None:
        acc = BankAccount('4081781000001')
        self.assertEqual(acc.account_number, '4081781000001')
        self.assertEqual(acc.get_balance(), Decimal('0'))

        acc2 = BankAccount('4081781000002', 250.5)
        self.assertEqual(acc2.get_balance(), Decimal('250.5'))

    def test_create_account_invalid(self) -> None:
        with self.assertRaises(ValueError):
            BankAccount('4081781000003', -10.0)
        with self.assertRaises(ValueError):
            BankAccount('   ', 100.0)

    def test_deposit_and_withdraw(self) -> None:
        acc = BankAccount('4081781000001', 100.0)
        acc.deposit(50.25)
        self.assertEqual(acc.get_balance(), Decimal('150.25'))

        acc.withdraw(75.25)
        self.assertEqual(acc.get_balance(), Decimal('75.00'))

        acc.withdraw(75.0)
        self.assertEqual(acc.get_balance(), Decimal('0.00'))

    def test_decimal_precision(self) -> None:
        acc = BankAccount('4081781000001', '0.1')
        acc.deposit('0.2')
        self.assertEqual(acc.get_balance(), Decimal('0.3'))
        acc.withdraw('0.3')
        self.assertEqual(acc.get_balance(), Decimal('0.0'))

    def test_invalid_amounts(self) -> None:
        acc = BankAccount('4081781000001', 100.0)
        for bad_amount in (0, -25, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                acc.deposit(bad_amount)
            with self.assertRaises(ValueError):
                acc.withdraw(bad_amount)
        self.assertEqual(acc.get_balance(), Decimal('100.0'))

    def test_withdraw_insufficient_funds(self) -> None:
        acc = BankAccount('4081781000001', 50.0)
        with self.assertRaises(ValueError):
            acc.withdraw(50.01)
        self.assertEqual(acc.get_balance(), Decimal('50.0'))

    def test_notifier_calls(self) -> None:
        notifier = Mock()
        acc = BankAccount('4081781000099', 100.0, notifier=notifier)

        acc.deposit(40.0)
        acc.withdraw(15.0)

        self.assertEqual(notifier.send.call_count, 2)
        notifier.send.assert_any_call('4081781000099', 'Пополнение: +40.0')
        notifier.send.assert_any_call('4081781000099', 'Снятие: -15.0')

    def test_notifier_skipped_on_error(self) -> None:
        notifier = Mock()
        acc = BankAccount('4081781000099', 50.0, notifier=notifier)

        with self.assertRaises(ValueError):
            acc.deposit(-10.0)
        with self.assertRaises(ValueError):
            acc.withdraw(500.0)

        notifier.send.assert_not_called()

    def test_transfer(self) -> None:
        source = BankAccount('4081781000001', 300.0)
        target = Mock(spec=BankAccount)

        source.transfer(target, 120.0)
        self.assertEqual(source.get_balance(), Decimal('180.0'))
        target.deposit.assert_called_once_with(120.0)

    def test_transfer_to_self_rejected(self) -> None:
        acc = BankAccount('4081781000001', 100.0)
        with self.assertRaises(ValueError):
            acc.transfer(acc, 50.0)
        self.assertEqual(acc.get_balance(), Decimal('100.0'))

    def test_transfer_insufficient_funds(self) -> None:
        source = BankAccount('4081781000001', 50.0)
        target = Mock(spec=BankAccount)

        with self.assertRaises(ValueError):
            source.transfer(target, 100.0)
        self.assertEqual(source.get_balance(), Decimal('50.0'))
        target.deposit.assert_not_called()


if __name__ == '__main__':
    unittest.main()
