import pytest
from steamctl.commands.apps.enums import EPaymentMethod, EPackageStatus


class TestEPaymentMethod:
    def test_none(self):
        assert EPaymentMethod.NONE == 0

    def test_known_values(self):
        assert EPaymentMethod.CreditCard == 2
        assert EPaymentMethod.PayPal == 4
        assert EPaymentMethod.BitCoin == 79
        assert EPaymentMethod.Wallet == 128

    def test_renamed_values(self):
        assert EPaymentMethod.PayEasy == 38
        assert EPaymentMethod.MaestroBoaCompra == 47
        assert EPaymentMethod.MasterComp == 130

    def test_flag_values(self):
        assert EPaymentMethod.Split == 512
        assert EPaymentMethod.Complimentary == 1024

    def test_value_lookup(self):
        assert EPaymentMethod(4).name == 'PayPal'

    def test_invalid_value(self):
        with pytest.raises(ValueError):
            EPaymentMethod(63)


class TestEPackageStatus:
    def test_values(self):
        assert EPackageStatus.Available == 0
        assert EPackageStatus.Preorder == 1
        assert EPackageStatus.Unavailable == 2
        assert EPackageStatus.Invalid == 3

    def test_value_lookup(self):
        assert EPackageStatus(1).name == 'Preorder'
